"""Generate /en/ from the Chinese source and the reviewed English dictionary."""
from pathlib import Path
import json, re, subprocess
ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
translations = json.loads((ROOT / 'locales/en.json').read_text())
pattern = re.compile('|'.join(re.escape(k) for k in sorted(translations, key=len, reverse=True)))
def translate(text):
    return pattern.sub(lambda m: translations[m.group()], text)
(DIST / 'en').mkdir(exist_ok=True)
for name in ['index.html', 'data.js', 'app.js']:
    text = translate((DIST / name).read_text())
    if name == 'index.html':
        text = text.replace('<html lang="zh-CN">', '<html lang="en">').replace('<head>', '<head><base href="/">')
        text = text.replace('id="language" href="/en/" lang="en"', 'id="language" href="/" lang="zh-CN"').replace('>English</a>', '>中文</a>')
        text = text.replace('class="brand" href="./"', 'class="brand" href="/en/"')
        text = text.replace('src="data.js"', 'src="en/data.js"').replace('src="app.js"', 'src="en/app.js"')
        text = text.replace('hreflang="zh-CN" href="https://asian-americans-stand-together.vercel.app/"', 'hreflang="zh-CN" href="https://asian-americans-stand-together.vercel.app/"')
        text = text.replace('rel="canonical" href="https://asian-americans-stand-together.vercel.app/"', 'rel="canonical" href="https://asian-americans-stand-together.vercel.app/en/"')
    if name == 'app.js':
        text = text.replace("zipLocation.zip+'  nearby'", "'Near '+zipLocation.zip")
    (DIST / 'en' / name).write_text(text)
# Search both languages regardless of the current interface language.
code = "const fs=require('fs'),vm=require('vm'); const s={};vm.runInNewContext(fs.readFileSync('dist/data.js','utf8')+';globalThis.rows=RESOURCES.map(r=>({...r,aliases:[STATES[r.state],...(METROS[r.metro]||[])].join(" ")}));',s);process.stdout.write(JSON.stringify(s.rows));"
rows = json.loads(subprocess.check_output(['node', '-e', code], cwd=ROOT))
aliases = {r['id']: ' '.join(str(r.get(k,'')) for k in ['name','en','city','desc','aliases']) for r in rows}
aliases = {k:v+' '+translate(v) for k,v in aliases.items()}
(DIST / 'search-aliases.js').write_text('const SEARCH_ALIASES='+json.dumps(aliases,ensure_ascii=False)+';\n')
# Catch untranslated interface text. Search aliases deliberately retain both languages.
for name in ['index.html', 'app.js', 'data.js']:
    text = (DIST / 'en' / name).read_text().replace('>中文</a>', '></a>')
    remaining = re.findall(r'[^\n<>]*[\u3400-\u9fff][^\n<>]*', text)
    if remaining:
        raise SystemExit(f'Untranslated strings in {name}: '+repr(remaining))
print('Generated English pages and bilingual search aliases; no untranslated UI strings.')
