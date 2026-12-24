# 研发知识门户

一个适合通过 GitHub Pages 浏览的静态知识站点，汇集研发实践规范与知识工程交互演示。页面以 HTML 为入口，尽可能自包含，便于直接阅读、分享和长期维护。

## 立即访问

- **[打开 GitHub Pages 首页门户](https://oabao.github.io/knowledge/)**：浏览全部专题，或按标题、简介、分类和关键词搜索。
- [AI 时代研发流程与语义用例规范](https://oabao.github.io/knowledge/develop/)：默认进入 V3，可在页首切换 V1 / V2 / V3；查看阶段产出、文档拆解、分阶段编码和质量验收。
- [知识底座交互实验室](https://oabao.github.io/knowledge/knowledge-interaction-lab/)：交互观察文档如何形成向量、图谱事实和本体定义，并参与查询匹配。

站点从 `main` 分支根目录发布。各专题页顶部提供返回门户首页的链接。README 的在线访问入口使用完整的 Pages 地址；仓库内的相对 HTML 链接会进入 GitHub 源码页面。若调整站点域名或仓库名称，请同步更新上面的三个在线入口。

## 目录结构

```text
.
├── index.html                    # GitHub Pages 门户与专题搜索
├── develop/
│   ├── index.html                # V3 分阶段研发流程默认入口
│   ├── v1.html                   # 保留的 V1，可在页面切换
│   ├── v1/                       # V1 全部阅读章节，保留本版流程含义
│   ├── v2.html                   # 保留的 V2 开发生成用例流程
│   ├── v2/                       # V2 文档
│   ├── v3/                       # V3 阶段产出、工作包、编码与质量验收
│   ├── build_html.py             # 构建 V1 / V2 / V3 页面并同步 Skill 下载包
│   ├── build_diagram_v3.py       # V3 圆形节点与循环箭头流程图
│   ├── build_reading_standard.py # 从共享规则生成先示例、后标准的阅读版
│   ├── semantic-standard-guide.md # 三版共享的标准阅读版
│   ├── build_skills.py           # 单独构建三个 Skill 及合集 ZIP
│   ├── skills/                   # 三个可独立安装的 Skill 源码
│   ├── downloads/                # GitHub Pages 静态 ZIP 下载包
│   ├── README.md                 # 研发规范的 Markdown 版本
│   ├── 01-process.md             # 研发流程
│   ├── 02-semantic-standard.md   # 语义用例标准
│   ├── 03-traceability.md        # 分层与追踪映射
│   ├── 04-ai-workflows.md        # AI 执行规程
│   ├── 05-upload-example.md      # 文件上传贯穿示例
│   ├── 06-templates.md           # 模板与评审清单
│   └── assets/                   # 配套图示
└── knowledge-interaction-lab/
    └── index.html                # 自包含的交互实验室
```

## 浏览方式

网页无需安装依赖或启动服务。可以直接打开各目录的 `index.html`；通过 Pages 发布后，也可以从门户卡片进入专题。门户搜索支持即时筛选，按 `/` 聚焦搜索框，按 `Esc` 清空并退出搜索。

研发规范页支持章节页签、全文搜索和打印；知识底座实验室可按页面提示体验文档接入与问题查询流程。具体内容边界和演示假设见各专题页面及 [研发规范说明](./develop/README.md)。

## 下载用例生成 Skills

研发流程 V1、V2、V3 的工具栏均提供 **下载 Skills**，可分别下载或一次下载合集。三个 Skill 接受工具可读取的原始文档格式，交付统一为 Markdown；无法读取的材料会明确请求补充。

| Skill | 必需输入 | 可选输入与确认 | 下载 |
| --- | --- | --- | --- |
| [generate-atdd](develop/skills/generate-atdd/SKILL.md) | 用户需求文档 | 无必需的额外上游材料 | [ATDD ZIP](https://oabao.github.io/knowledge/develop/downloads/generate-atdd.zip) |
| [generate-bdd](develop/skills/generate-bdd/SKILL.md) | 系统需求文档 | 用户需求、ATDD；任一缺失先确认是否补充 | [BDD ZIP](https://oabao.github.io/knowledge/develop/downloads/generate-bdd.zip) |
| [generate-tdd](develop/skills/generate-tdd/SKILL.md) | 方案设计文档 | BDD、系统需求；任一缺失先确认是否补充 | [TDD ZIP](https://oabao.github.io/knowledge/develop/downloads/generate-tdd.zip) |

[下载全部 Skills](https://oabao.github.io/knowledge/develop/downloads/semantic-case-skills.zip)。解压后每个目录都含 `SKILL.md`、界面元数据、38 项语义规则、Markdown 输出模板和本层完整写法示例，无需依赖另一个 Skill。Codex 可安装到 `~/.codex/skills/`，重新加载后用 `$generate-atdd`、`$generate-bdd`、`$generate-tdd` 调用。

材料不足时先确认，不把未回复当作同意。用户选择不补可选材料后，输出会注明溯源限制；不会伪造上层用例或把草稿标成正式基线。TDD Skill 生成语义用例，测试代码留给后续编码任务。

修改 `develop/skills/` 后运行 `python3 develop/build_skills.py` 重新打包；`python3 develop/build_html.py` 也会同步生成下载包。发布时一并提交源码和 `develop/downloads/` 中的 ZIP；仅构建本地文件不会自动更新线上站点。

## 新增或维护专题

每个专题放在自己的目录中，并以 `index.html` 作为网页入口。需要的脚本、样式和资源应一并放入专题目录，且通过相对路径引用，保证 Pages 项目子路径下也能正常加载。

然后在根目录 `index.html` 的 `pages` 数组中新增一项：

```js
{
  title: '页面标题',
  description: '一句话说明页面内容。',
  category: '分类名称',
  href: 'topic/index.html',
  keywords: ['搜索词一', '搜索词二']
}
```

`href` 使用相对于站点根目录的仓库内路径，例如 `develop/index.html`；不要使用本机绝对路径，也不要以 `/` 开头。标题、简介、分类和关键词都会参与门户搜索。专题页应提供返回 `../index.html` 的链接。

研发流程默认展示 V3 总览。三个版本的总览均解释“要解决的问题 → 设计响应 → 核心流程与责任 → 原则与边界 → 后续演进或验证”。V1 建立确定的验收契约，V2 明确正式代码用例由开发维护，V3 将契约、实现和验证的逐步成熟纳入分阶段流程。

模板按场景选择写法：ATDD 业务场景、BDD 行为描述、TDD 输入输出表或复杂步骤与断言。页面提供完整示例，复杂 TDD 与工程记录按需展开；六问用于可选评审，38 项规则继续用于检查。阶段产出物名称可直接跳到对应模板。

三版统一采用“总览、流程与产出、文档与用例、编码、质量与验收、贯穿示例、模板与工具、用例标准”八页结构；V1/V2 编码页称“切片与编码”，V3 称“工作包与编码”。V3 草稿从需求分析开始，ATDD、BDD 确认且设计确定后正式编码，以有效 TDD 输入划分基线与质量提升；两个阶段均保留开发与测试 AI LOOP。

顶部下拉可切回 [V2](https://oabao.github.io/knowledge/develop/v2.html) 或 [V1](https://oabao.github.io/knowledge/develop/v1.html)。三个版本首次打开均显示总览，指定章节链接仍直达正文。八个章节在三版之间一一对应，版本切换保留当前章节并停留在页首。

修改 `develop/v1/`、`develop/v2/` 或 `develop/v3/` 的 Markdown 后执行 `python3 develop/build_html.py`。构建脚本使用 `develop/v1.html` 的公共外壳，更新三版全部章节、流程 SVG 和下载包。共享规则源为 `develop/02-semantic-standard.md`，`build_reading_standard.py` 生成先示例、后规则的 `semantic-standard-guide.md`，并检查 38 项规则行完全一致。V3 图形源为 `develop/build_diagram_v3.py`。提交时一并包含源文件和生成结果，页面无需在线构建依赖。

三版均按“先全流程，再阶段协作，后产出细节”的顺序阅读。V3 总览补充前期准备挤占后续编码时间的背景：草稿探索参与需求和设计澄清，基础实现与 TDD 细化并行，效果需要连同等待与返工一起验证。
