# 附近有同好 · Community Resource Map

按地区、邮编和语言查找华人社群、安全教育与官方许可信息的静态网站。

## 本地预览

```sh
python3 -m http.server 8766 --directory dist
```

## 部署

Vercel：Framework Preset 选择 Other，输出目录 dist，无构建步骤。

## 文件

- dist/data.js：资源目录与来源
- dist/app.js：邮编、范围筛选及地图交互
- dist/style.css：响应式布局
- dist/index.html：主页与家属支持链接

邮编查询使用 Zippopotam.us，地图使用 Leaflet / OpenStreetMap。默认范围50英里，可选25、50、100、150英里，距离为城市级直线估算。
