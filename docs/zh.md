# SciFig Scientific Figure Skill

[English](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.md) · [中文](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.zh.md) · [Français](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.fr.md) · [Español](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.es.md) · [Italiano](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.it.md) · [Deutsch](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.de.md) · [日本語](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ja.md) · [한국어](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ko.md)

适用于 Codex、Claude Code 等支持 SKILL.md 的 Agent 的轻量科研绘图流程。先理解研究目标，梳理图示结构，准备提示词，再通过可用的图像工具生成草稿。

在 Agent 中梳理图示结构与提示词。生成使用 Agent 可用的图像工具或已配置的图像 API；此 Skill 不调用 SciFig API。

## 在 Agent 中安装

请 Agent 安装本仓库，或使用以下命令。安装后重启 Agent。若命令不可用，请查看所用 Agent 支持的安装方式。

```bash
npx -y skills@latest add lilingm963/scifig-ai-scientific-figure-skill --skill scifig-scientific-figure --agent codex --global
```

## 使用 Skill

明确指定使用 scifig-scientific-figure，并提供用途、画幅、标注、来源约束和视觉风格。每次审查一张图，保留原始数值和单位。没有图像工具或已配置 API 时，先准备提示词，再到 SciFig 继续。

[三个跟做示例](https://github.com/lilingm963/SciFig-AI/blob/main/examples/https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.zh.md)

![SciFig](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/raw/main/assets/examples/sketch-to-figure-workflow.webp)

## 生成与导出边界

本 Skill 准备提示词与位图草稿，本身不生成可编辑 SVG 或 PPTX，不登录 SciFig 账户，也不调用 SciFig API。平台编辑与导出属于独立流程，科学内容仍需自行审查。

## 三个工作区

### Illustration

将描述和参考资料转为科研插图，再使用相应编辑工具完善结果。

### DataChart

使用表格数据制作图表并调整呈现方式。请对照原始数据核对数值、单位、坐标轴与图例。

### FlowChart

将研究过程与结构化流程可视化，再在编辑器中调整节点和关系。

```bash
python3 scripts/build_figure_prompt.py --topic "Synthetic teaching workflow" --flow "input -> check -> review" --ratio 16:9 --keep "Synthetic"
```

[SKILL.md](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/skills/scifig-scientific-figure/SKILL.md)

分享前请核对科学含义、标注与来源。编辑和导出选项因工作区与流程而异，教程展示了具体示例。

## 公开资源

- [SciFig](https://scifig.ai/zh/?ref=github-skill)
- [海报与演示模板](https://github.com/scifig-ai/scientific-poster-and-presentation-templates)
- [官方素材库](https://github.com/lilingm963/SciFig-AI/blob/main/docs/media-library.zh.md)
- [GitHub](https://github.com/lilingm963/SciFig-AI)

## 许可与使用

Skill 代码和文档采用 MIT 许可。SciFig 素材和模板保留各自的使用条款，Skill 的 MIT 许可不延伸至这些资源。

[MIT](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/LICENSE)

## 通过代码和 AI 助手使用 SciFig

通过公开 API 和远程 MCP 服务器，将科研插图、数据图表和流程图三个工作台接入研究流程。使用同一个 SciFig 账号和积分余额完成生成、编辑和导出。官方插件提供七种工作流，涵盖免费检查连接、生成插图、修改指定版本、绘制数据图、制作流程图、导出文件和找回已有结果。你还可以从草图、照片或 PDF 生成插图，增强已有图片，或指定 Excel 工作表绘图。每个连接都能单独设置每日积分上限。插图结果附有编辑链接时，打开链接并确认版本，即可将该图加入项目。

- [探索官方插件](https://github.com/lilingm963/scifig-plugins)
- [API 与 MCP 概览](https://scifig.ai/zh/developers)
- [MCP 安装指南](https://scifig.ai/zh/developers/mcp/install.md)
- [API 参考文档](https://scifig.ai/zh/docs/api)
