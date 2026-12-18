# Report Design System

中文桌面报告的版式、场景和设计研究。保留精密数据、主题编辑、均衡对齐三种方向。版式与配色独立维护，历史原稿保留当时的显示效果。

## 从这里继续

[行动路线图与当前进度](ROADMAP.md) · [试验卡和每轮记录模板](docs/research-protocol.md) · [研究依据、GitHub 源码与设计案例](docs/roadmap-sources.md)

只在路线图维护状态、依赖和下一步。三个配色主题平级共存。版式依据阅读任务选，排印、密度、组件和图形需要放回各主题验证。

## 两个工程

- [独立配色归档](https://github.com/Hudson7777/report-color-system) 固定了三套配色、状态语义、图表色阶、CSS 和设计令牌。当前使用 [e126bd1021f3](https://github.com/Hudson7777/report-color-system/commit/e126bd1021f333b7767e6fb1fb5538eb17eafbf4)。本仓库不追踪远端 main 的自动变化。
- 本仓库维护视觉结构、研究、可复用场景和下游样式。共享配色副本在 vendor/，按 [colors.lock.json](colors.lock.json) 的版本和 SHA-256 校验。例外只进入本仓库的 [覆盖层](styles/overrides.css)。初始覆盖层没有生效规则。
- [设计规范](DESIGN.md) · [整合与构建](docs/architecture.md) · [研究总结](docs/research.md) · [设计审查与限制](https://github.com/Hudson7777/report-color-system/blob/e126bd1021f333b7767e6fb1fb5538eb17eafbf4/docs/audit.html)

## 使用方法

下载后直接打开 examples/index.html。示例不要求联网。GitHub 文件页仅展示源码，需下载后在浏览器打开。

| 入口 | 使用方式 |
|---|---|
| [归档验收日报](examples/daily.html) | 异常定位、密集表格、热力表和双折线 |
| [技术选型](examples/choice.html) | 比较条件、约束和推荐原因 |
| [中文长读](examples/essay.html) | 连续阅读与低干扰标记 |
| [W49 分章周报](examples/weekly-w49.html) | 字段对齐、练习和四章分色 |
| W50 三套 | [精密数据](examples/weekly-precision.html) · [主题编辑](examples/weekly-editorial.html) · [均衡对齐](examples/weekly-aligned.html) |
| 工程选型三套 | [精密数据](examples/decision-precision.html) · [主题编辑](examples/decision-editorial.html) · [均衡对齐](examples/decision-aligned.html) |

源码与原件见 [visual](visual)、[局部样稿](studies) 和 [历史包](archive)。历史定量结果只适用于各自的报告条件，不代表通用排名。

## 本地复核

    python3 -B tools/build.py --check
    python3 -B tools/check.py
    shasum -a 256 -c CHECKSUMS.sha256

重建使用 Python 3.9+ 标准库，运行 python3 -B tools/build.py。初始发布按两个桌面宽度对照十份文档，三份新版各切三套主题。默认态与可用的展开态合计 58 对整页截图在同一浏览器中逐像素一致。哈希只用于本次固定环境下的相等性验证。改动后再运行检查并重算清单。

## 边界

已完成配色基线、本地接入及一次中文长读九稿交叉试读。个人试读只能说明该材料的取舍，跨任务规则仍需验证。正式业务报告的专用证据、输入、数据结构与交互不随这个项目变动。原始个人回执、本机提交入口和第三方截图没有随工程发布。
