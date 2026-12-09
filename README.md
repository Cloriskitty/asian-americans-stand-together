# Asian Americans Stand Together · 屋顶上的中国人

[English](README.md) · [简体中文](README.zh-CN.md)

**Protect Yourself. Learn Firearm Safety. Find Your Community.**

A bilingual, mobile-friendly map of Chinese American shooting communities, safety education, ranges and official licensing resources across the US.

**[Open the map](https://asian-americans-stand-together.vercel.app/en/)** · [中文版](https://asian-americans-stand-together.vercel.app/) · [Suggest a resource](https://github.com/Cloriskitty/asian-americans-stand-together/issues)

## What you can do

- Search by US ZIP Code, city or organization name in either language.
- Find resources within **25, 50, 100 or 150 miles**, with **50 miles** as the default.
- Filter by state, metro area, resource type and Chinese-language services or materials.
- Switch between a resource list, map and official licensing information.
- Switch languages while keeping your search and filters, or share the current URL.
- Read source links and location details for each entry.

The directory currently includes **17 accessible resources, 12 official portals and 7 leads** awaiting more information. Distances are approximate straight-line distances to city-level locations, not driving routes.

## Justice for Jacky. Support his family.

The homepage remembers Jacky Jie Cai Liang and links directly to the [family fundraiser organized by Jiming Wu](https://www.gofundme.com/f/help-liang-jiecais-family-after-the-brutal-brooklyn-subway). The site does not collect donations itself.

**#JusticeForJacky #StopAsianHate**
 The event summary links to the [Brooklyn District Attorney’s statement](https://www.brooklynda.org/2026/12/04/statement-by-brooklyn-da-eric-gonzalez-following-todays-death-of-jacky-jie-cai-liang/).

## Run locally

Requires Python 3. No package installation or build step is needed to serve the checked-in site.

```sh
git clone https://github.com/Cloriskitty/asian-americans-stand-together.git
cd asian-americans-stand-together
python3 -m http.server 8766 --directory dist
```

Open `http://localhost:8766/` for Chinese or `http://localhost:8766/en/` for English.

## Edit and translate

| File | Purpose |
| --- | --- |
| `dist/index.html` | Chinese page and shared structure |
| `dist/data.js` | Resource directory, coordinates and sources |
| `dist/app.js` | Search, filters, map and dialogs |
| `dist/style.css` | Shared responsive styles |
| `locales/en.json` | Reviewed Chinese-to-English translations |
| `scripts/build-locales.py` | Generates English pages and bilingual search aliases |
| `dist/en/` | Generated English site; do not edit directly |

After editing Chinese source text or resource data, update `locales/en.json` and regenerate with **Python 3 and Node.js**:

```sh
python3 scripts/build-locales.py
node --check dist/app.js
node --check dist/en/app.js
```

Commit both the sources and generated files. The generator checks for untranslated Chinese text in the English UI. Language routes are `/` and `/en/`; ZIP Codes and filters are preserved in the URL hash.

## Deploy on Vercel

Import this repository with **Framework Preset: Other**, **Root Directory: `./`**, **Output Directory: `dist`** and no build command. `vercel.json` already specifies the output directory. The live project is connected to `main`, so pushes trigger deployment.

## Contribute

See the [bilingual contribution guide](CONTRIBUTING.md). Open an issue or pull request with an organization’s public website, city/state, source and any confirmed language support. Translation fixes and mobile usability improvements are welcome.

## License and credits

Original project code and documentation are released under the [MIT License](LICENSE). Bundled Leaflet uses BSD-2-Clause; the memorial portrait and third-party brands are not covered by the project’s MIT grant. See [third-party notices](THIRD_PARTY_NOTICES.md).

Map: [Leaflet](https://leafletjs.com/) and [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). ZIP lookup: [Zippopotam.us](https://www.zippopotam.us/). Initial directory reviewed December 8, 2026.

## Rules, eligibility and corrections

State, local and status-based requirements vary. Check purchase, possession, carry and range-use rules separately. A listing or course enrollment does not establish eligibility.

This is a resource directory, not an individual legal or eligibility assessment. Federal, state and local rules may apply together. Citizenship, immigration or visa status, state residency, age and other factors may affect eligibility. Rules for purchase, possession, carry, transport and range use differ. Taking a course, passing an exam or holding one type of permit does not authorize firearm possession or carry everywhere or in every state.

Before acting, check current ATF, state and local requirements and confirm course and venue policies with the provider. Consult a qualified attorney if your status or the applicable rules are unclear. Information may change or contain errors; corrections are welcome.

[ATF FAQs](https://www.atf.gov/firearms/questions-and-answers?textsearch=aliens) · [Report an error](https://github.com/Cloriskitty/asian-americans-stand-together/issues/new)
