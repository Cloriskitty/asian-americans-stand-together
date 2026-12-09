# 屋顶上的中国人 · Asian Americans Stand Together

[English](README.md) · [简体中文](README.zh-CN.md)

**保护自己。学习枪支安全。找到身边的社群。**

一个支持中英文、适合手机使用的全美华人社群、射击安全教育、靶场与官方许可资源地图。

**[打开中文地图](https://asian-americans-stand-together.vercel.app/)** · [English version](https://asian-americans-stand-together.vercel.app/en/) · [补充资源](https://github.com/Cloriskitty/asian-americans-stand-together/issues)

## 怎么用

- 输入美国 ZIP Code、城市或机构名称，中英文都能搜索。
- 选择 **25、50、100、150 英里**范围，默认 **50 英里**。
- 按州、都会区、资源类型、中文服务或资料筛选。
- 切换资源列表、地图和官方许可信息。
- 切换语言时保留搜索与筛选，也可以直接分享当前网址。
- 点开资源，查看机构链接、地点说明和来源。

目前包含 **17 条可访问资源、12 个官方入口，以及 7 条待补线索**。距离为邮编区域与资源城市之间的直线估算，不是驾车距离。

## 为梁杰财讨公道，支持他的家人

首页纪念梁杰财（Jacky Jie Cai Liang），并直接链接到 [Jiming Wu 为家属发起的 GoFundMe](https://www.gofundme.com/f/help-liang-jiecais-family-after-the-brutal-brooklyn-subway)。网站本身不收取捐款。

**#JusticeForJacky #StopAsianHate**

事件简介附有[布鲁克林检察官声明](https://www.brooklynda.org/2026/12/04/statement-by-brooklyn-da-eric-gonzalez-following-todays-death-of-jacky-jie-cai-liang/)作为来源。

## 本地运行

需要 Python 3。仓库包含生成好的静态页面，无需安装依赖或构建。

```sh
git clone https://github.com/Cloriskitty/asian-americans-stand-together.git
cd asian-americans-stand-together
python3 -m http.server 8766 --directory dist
```

中文：`http://localhost:8766/`；英文：`http://localhost:8766/en/`。

## 修改与翻译

| 文件 | 用途 |
| --- | --- |
| `dist/index.html` | 中文页面与共享结构 |
| `dist/data.js` | 资源目录、坐标、资料来源 |
| `dist/app.js` | 搜索、筛选、地图及详情弹窗 |
| `dist/style.css` | 共享响应式样式 |
| `locales/en.json` | 中英文翻译词典 |
| `scripts/build-locales.py` | 生成英文页面与双语搜索索引 |
| `dist/en/` | 自动生成的英文站，请勿直接修改 |

修改中文文案或数据后，在 `locales/en.json` 补齐翻译，再用 **Python 3 和 Node.js** 生成：

```sh
python3 scripts/build-locales.py
node --check dist/app.js
node --check dist/en/app.js
```

请同时提交源文件与生成文件。生成脚本会检查英文界面是否遗漏中文。中文路由为 `/`，英文为 `/en/`；邮编及筛选条件保存在网址的 hash 中。

## 部署到 Vercel

导入仓库，选择 **Framework Preset: Other**、**Root Directory: `./`**、**Output Directory: `dist`**，无需构建命令。`vercel.json` 已声明输出目录。正式项目已关联 `main` 分支，推送后自动部署。

## 一起完善

见[双语贡献指南](CONTRIBUTING.md)。欢迎通过 Issue 或 Pull Request 补充机构官网、城市与州、信息来源及已确认的语言服务，也欢迎修正翻译、改善手机体验。

## 开源许可与致谢

项目原创代码及文档采用 [MIT 许可证](LICENSE)。随项目附带的 Leaflet 使用 BSD-2-Clause；纪念照片和第三方品牌不属于本项目 MIT 授权范围。详见[第三方说明](THIRD_PARTY_NOTICES.md)。

地图使用 [Leaflet](https://leafletjs.com/) 与 [OpenStreetMap](https://www.openstreetmap.org/copyright)，邮编查询使用 [Zippopotam.us](https://www.zippopotam.us/)。初版资料核对日期：2026 年 12 月 8 日。

## 规则、身份与信息更正

各州、地方及身份要求不同。购买、持有、携带和靶场使用的条件请分别核实；目录收录或课程报名不代表具备资格。

本网站是资源目录，不提供个人法律或资格判断。联邦、州和地方规则可能同时适用，公民／移民或签证身份、州内居住情况、年龄等条件可能影响资格。购买、持有、携带、运输及靶场使用的要求并不相同；上课、通过考试或取得某一种证件，不代表可以在所有地点或其他州持枪。

行动前请核对 ATF 与所在州、地方主管部门的最新规定，并向机构确认课程和场地要求；身份或适用规则不明确时，请咨询有资质的律师。资料可能更新或有误，欢迎报告更正。

[ATF 身份相关问答](https://www.atf.gov/firearms/questions-and-answers?textsearch=aliens) · [报告错误](https://github.com/Cloriskitty/asian-americans-stand-together/issues/new)
