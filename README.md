# 研发知识门户

一个适合通过 GitHub Pages 浏览的静态知识站点，汇集研发实践规范与知识工程交互演示。页面以 HTML 为入口，尽可能自包含，便于直接阅读、分享和长期维护。

## 立即访问

- **[打开 GitHub Pages 首页门户](https://oabao.github.io/knowledge/)**：浏览全部专题，或按标题、简介、分类和关键词搜索。
- [AI 时代研发流程与语义用例规范](https://oabao.github.io/knowledge/develop/)：默认进入 V2，可在页首切换 V1 / V2；查看研发流程、语义标准、执行规程与示例。
- [知识底座交互实验室](https://oabao.github.io/knowledge/knowledge-interaction-lab/)：交互观察文档如何形成向量、图谱事实和本体定义，并参与查询匹配。

站点从 `main` 分支根目录发布。各专题页顶部提供返回门户首页的链接。README 的在线访问入口使用完整的 Pages 地址；仓库内的相对 HTML 链接会进入 GitHub 源码页面。若调整站点域名或仓库名称，请同步更新上面的三个在线入口。

## 目录结构

```text
.
├── index.html                    # GitHub Pages 门户与专题搜索
├── develop/
│   ├── index.html                # V2 研发规范默认入口
│   ├── v1.html                   # 保留的 V1，可在页面切换
│   ├── v2/                       # V2 流程、AI 规范、补漏与审查模板
│   ├── build_html.py             # 从 V2 Markdown 构建默认入口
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

研发流程默认展示 V2（开发生成正式代码用例，测试独立审查与补漏），顶部可切回 V1（测试生成正式用例）。V2 正文来自 `develop/v2/`，语义标准共享 `develop/02-semantic-standard.md`。修改后执行 `python3 develop/build_html.py`，提交 Markdown、构建脚本和生成结果。构建会使用保留的 `develop/v1.html` 页面外壳，不修改 V1 正文。
