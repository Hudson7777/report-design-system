# 研究依据与开源范例

[行动路线图](../ROADMAP.md) · [试验与验收方法](research-protocol.md) · [项目证据](research.md)

查阅于 2026-12-18。先从手头的问题找证据。标准提供要求和边界，研究提供可检验的解释，作品与开源代码提供可比较的做法。哪个方案适合日常阅读，仍要回到中文任务上验证。下列链接用于定位原作者资料，不复制第三方素材或新增项目依赖。

## 为什么这样安排研究

| 研究问题 | 可以借鉴的依据 | 在本项目怎么用 |
|---|---|---|
| 一页报告“好用”指什么 | [ISO 9241-11 可用性概念](https://www.iso.org/standard/63500.html) 与 [ISO 9241-210 以人为中心的设计](https://www.iso.org/standard/9241-210) 的公开摘要，结合 [GOV.UK 可用性基准](https://www.gov.uk/service-manual/measuring-success/usability-benchmarking-a-website-or-whole-service) | 按谁、在哪种环境、做什么任务来验收。分开看完成、用时和感受。ISO 仅参考公开说明，未据此做认证。 |
| 为何好看与好用要分开问 | [Tractinsky、Katz、Ikar，2000](https://www.sciencedirect.com/science/article/pii/S095354380000031X) 发现外观会影响使用后的可用性感知 | 保留第一眼喜欢的判断，再用查错、复述和定位验证。原实验情境与中文报告不同，不能把主观好感换算成效率。 |
| 为什么同文版面和新题都需要 | [NIST 分组设计](https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm)、[全因子设计](https://www.itl.nist.gov/div898/handbook/pri/section3/pri333.htm) 与 [顺序和练习效应](https://opentextbc.ca/researchmethods/chapter/experimental-design/) | 同文固定内容，按主题和任务分组。比较表现时另用新题并平衡顺序。九格覆盖全部组合不代表已有足够重复来估计因果效应。 |
| 如何控制持续评阅的负担 | [GOV.UK 主持式可用性测试](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) | 从真实工作提取目标，题干避免暗示操作路径。把同一个问题的局部对照交给读者，样本查找和机械检查由研究者承担。 |

## 08.2 至 08.3　中文排印和信息密度

**中文研究存在条件差异。** [巫金根、闫国利、刘志方，2014](https://jps.ecnu.edu.cn/CN/Y2014/V37/I1/10) 报告两档字号下眼动表现有变化，知觉广度在该实验中相同。[Yan 等，2015](https://pubmed.ncbi.nlm.nih.gov/25329081/) 在另一组实验中观察到中文知觉广度随字号变化。知觉广度描述一次注视可利用的信息范围，不能直接当成整行最佳字数。这里把字号、行长和任务分开测，不从两篇摘要推导通用像素值。

- [W3C 中文排版需求](https://www.w3.org/TR/clreq/) 第 5、6 章及 [CLReq 源文档](https://github.com/w3c/clreq/blob/4f1f5764d78af65ac69d6121e89e76875a14687b/index.html) 用于检查标点、行首行尾禁则、连续符号和中西混排。它是持续修订的排版资料。以中文实例检查实际换行。
- [USWDS 排印](https://designsystem.digital.gov/components/typography/) 将字号、行宽、行距放到文本块中考虑。英语示例的字符数不能直接照搬到中文。比较时同时记录像素宽度和每行实际汉字数。
- [思源黑体](https://github.com/adobe-fonts/source-han-sans/blob/0b993716f6910f0c8e00f957c767ab3cf5cb7602/README.md)、[思源宋体](https://github.com/adobe-fonts/source-han-serif/blob/4356704ff7c68e9a84bf2bd489c9ebe186a9e2ef/README.md) 提供字形、地区版本和字体打包方式的参考。进入试验前先核查安装、字重、覆盖、许可与离线体积，不在未加载字体的设备上把回退字形当成候选。
- [MDN 数字字形](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-numeric) 解释等宽数字。核对同一字体是否支持对应特性，再与整段等宽字体对照。批号、时间和比例小数分别试。
- [Carbon 数据表](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines) 与 [USWDS 表格](https://designsystem.digital.gov/components/table/) 提供行密度和操作示例。测试窄窗长字段与相邻行误读，不把首屏多出几行直接当成进步。

## 08.4 至 08.7　从组件到组合

| 参考 | 借用方法 | 检查边界 |
|---|---|---|
| [WAI 表格](https://www.w3.org/WAI/ARIA/apg/patterns/table/) 与 [展开控件](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/) | 普通数据沿用原生表格。用真实按钮表达展开和收起，状态能读出 | 表格里有操作不等于整张表都要变成可编辑网格。保留原行和焦点。 |
| [Heer 与 Bostock，CHI 2010](https://idl.uw.edu/papers/crowdsourcing-graphical-perception) 与 [Observable Plot 柱条](https://observablehq.com/plot/marks/bar) | 把视觉估计、精确读数、差值计算拆开。比较标尺、图形尺寸和辅助线 | 图形帮助判断，数值与单位保留。复杂图附[文字或数据替代](https://www.w3.org/WAI/tutorials/images/complex/)。 |
| [GOV.UK 单选](https://design-system.service.gov.uk/components/radios/) 与 [Primer 数据表](https://primer.style/product/components/data-table/) | 一次只能选一个结果时明确选项关系。逐行操作保持对象、当前状态和动作相邻 | “并列”“都不选”和留空须能区分。检查选错行、撤销与恢复。 |
| [GOV.UK 组件收录条件](https://design-system.service.gov.uk/community/contribution-criteria/) 与 [Storybook 状态示例](https://storybook.js.org/docs/writing-stories) | 每个组件展示任务、不同状态、已知缺陷与适用条件 | 在实际报告里验证后再提炼。单人测试只支持限定范围内的采用。 |

### 可访问性和回归

以 [WCAG 2.2](https://www.w3.org/TR/WCAG22/) 的相应成功准则为目标。[文本对比](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)、[非文本对比](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) 与 [颜色使用](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) 适用对象不同。检查数据条和相邻底面时，也要核对数值、标签和状态文字。

[文字缩放](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)、[文字间距](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) 与 [重排](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) 分开检查。间距准则关心使用者覆盖后有无损失，所列数值不是页面默认排版处方。中文中不适用的属性按准则说明处理。

输入和导航检查 [焦点不被遮挡](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)、[目标尺寸与例外](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)。参考 [MDN 强制颜色](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors) 的阴影消失示例，复查原报告的选中和错误提示。[WAI 初步检查](https://www.w3.org/WAI/test-evaluate/preliminary/) 与 [Playwright 图像比较](https://playwright.dev/docs/test-snapshots) 只能覆盖部分风险。

## 优秀作品怎么拆

| 作品 | 重点观察 | 本项目的复现问题 |
|---|---|---|
| [费城问询报改版](https://www.pentagram.com/work/the-philadelphia-inquirer) | 刊头、标题字和正文如何承担不同任务 | 只换中文标题字，保持字数、正文和信息顺序，标题是否仍能带出主题？ |
| [MIT Media Lab 身份设计](https://www.pentagram.com/work/mit-media-lab) | 不同分支共享底层几何结构 | 三套主题都换色，保留编号、字段起点和结论短线，遮住署名还能配成一家吗？ |
| [Distill 的 t-SNE 解释](https://distill.pub/2016/misread-tsne/) 与 [原文仓库](https://github.com/distillpub/post--misread-tsne) | 紧邻论点的小实验，展示直觉会失效的情况 | 把一个关键假设做成可调整数值，旁边放回原值的动作。改变假设后能否说出结论何时反转？ |
| [Our World in Data 寿命图表](https://ourworldindata.org/grapher/life-expectancy) | 定义、数据源、时期和限制离图表有多远 | 能否从一个数字返回分母、样本范围和原始证据？ |
| [Gears](https://ciechanow.ski/gears/) | 图形随解释变化，读者可控制演示 | 对静态图和可操作图问同一道机制问题，装饰与解释价值分开判断。 |
| [Google SRE 复盘实践](https://sre.google/workbook/postmortem-culture/) | 案例如何连到原因、行动和验证 | 在审阅报告里，能否从结论追到对应证据、责任对象和下一步？ |

## GitHub 实现索引

以下位置优先链接到核对过的文件版本。读一个实现时同时记录解决的任务、成立条件、可迁移做法和反例。示例仓库提供思路，避免把不同技术栈整套搬入离线 HTML。

| 项目与入口 | 看到的具体做法 | 如何使用 |
|---|---|---|
| [Impeccable · 技能目录](https://github.com/pbakaus/impeccable/blob/e27f603ee6259fd7a7bc1429b9006a1bb3f16bca/.agent/skills/impeccable/SKILL.md) | 区分设计评议、技术审查、排印、布局等操作 | 一轮先查哪里难读，再检查可访问性，最后修视觉细节。不要用工具分数覆盖读者判断。 |
| [UI UX Pro Max · typography.csv](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/b8120d26abb98dd435d8fdc47f780e44475b357b/src/ui-ux-pro-max/data/typography.csv) | 字体组合按标题、正文、应用语境与风格排列，含简繁中文条目 | 补全采样空白。额外核对中文覆盖、数字和缺字回退，不能只看西文展示图。 |
| [Awesome DESIGN.md · 案例目录](https://github.com/VoltAgent/awesome-design-md/blob/f263c872e7ca1d41581cfee762df0017ce9018cc/README.md) | 把不同产品风格整理为可回查的设计描述 | 对照不同风格如何描述排印、密度和组件。第三方拆解只能作线索，优先回到原作品核实。 |
| [GOV.UK Frontend · table 模板](https://github.com/alphagov/govuk-frontend/blob/a773f71a11a943dc92c8dd9b0b09ec377239e49c/packages/govuk-frontend/src/govuk/components/table/template.njk) | 表题、表头作用域、正文单元格 | 从可读的语义结构开始，再加样式。关掉视觉强调仍能理解列与行。 |
| [USWDS · 排序逻辑](https://github.com/uswds/uswds/blob/5775d507a62a81bfa28015746bcdce17bd083f8a/packages/usa-table/src/index.js) | 区分显示值与排序值，并记录排序方向和播报区域 | 为百分数、时间和单位准备原始排序键，复查键盘操作后排序状态。 |
| [Carbon · TableExpandRow](https://github.com/carbon-design-system/carbon/blob/f60c2c020b469edc7f4010469ba50ac21439203d/packages/react/src/components/DataTable/TableExpandRow.tsx) | 行展开控件有标签、关联对象与展开状态 | 逐行证据按需展开。摘要和异常始终可查。 |
| [Primer React · DataTable](https://github.com/primer/react/blob/812664d2de7be7423523f15c5a1cfa4e13ee56a7/packages/react/src/DataTable/DataTable.tsx) | 把表名、唯一标识与排序状态放进组件参数 | 切换筛选和排序，确认选择仍指向原对象。 |
| [Observable Plot · bar.js](https://github.com/observablehq/plot/blob/fddb8ce10b4a7dc459038321178d02ffa53dc2e8/src/marks/bar.js) | 横条和竖条明确数据方向、起点和终点 | 区分绝对量和区间量，标明共同刻度，给精读留下数字。 |
| [Storybook](https://github.com/storybookjs/storybook) · [Playwright](https://github.com/microsoft/playwright) · [axe-core API](https://github.com/dequelabs/axe-core/blob/a2d21d2becd4d3c6fe391b5b54f48b71119e744d/doc/API.md) | 组件状态、浏览器行为、自动检查分工 | 小型静态样张也可覆盖长文本、空值、焦点、错误与展开。自动工具无法判定的项转人工。 |
| [DTCG](https://github.com/design-tokens/community-group) · [格式说明](https://www.designtokens.org/tr/2025.10/format/) · [Style Dictionary](https://github.com/style-dictionary/style-dictionary) | 用命名角色、引用和转换隔离原值与消费端 | 维持上游色值和本仓库场景分工。格式资料用于参考，不宣称本项目已通过跨工具兼容验证。 |

每轮更新本页时优先保留永久链接。资料失效先找同一作者的新版本，注明差异。不能复核的观点降为假设，避免把流行度、仓库星数或案例数量当作有效性证明。
