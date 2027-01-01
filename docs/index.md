# SciFig Scientific Figure Skill

[English](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.md) · [中文](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.zh.md) · [Français](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.fr.md) · [Español](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.es.md) · [Italiano](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.it.md) · [Deutsch](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.de.md) · [日本語](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ja.md) · [한국어](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ko.md)

A lightweight scientific-figure workflow for agents that support SKILL.md, including Codex and Claude Code. Understand the research goal, structure the figure, prepare a prompt and generate a draft with an available image tool.

Structure a figure and prepare prompts in an agent. Generation uses the agent’s available image tool or your configured image API; this Skill does not call a SciFig API.

## Install in your agent

Ask your agent to install this repository, or use the command below. Restart the agent after installation. Check your agent’s supported installation method if this command is unavailable.

```bash
npx -y skills@latest add lilingm963/scifig-ai-scientific-figure-skill --skill scifig-scientific-figure --agent codex --global
```

## Use the Skill

Ask explicitly for scifig-scientific-figure. Provide the purpose, aspect ratio, labels, source constraints and visual style. Review one figure at a time; preserve source values and units. Without an image tool or configured API, prepare the prompt and continue on SciFig.

[Try three examples](https://github.com/lilingm963/SciFig-AI/blob/main/examples/https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.md)

![SciFig](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/raw/main/assets/examples/sketch-to-figure-workflow.webp)

## Generation and export boundaries

This Skill prepares prompts and raster drafts; it does not itself produce editable SVG or PPTX, authenticate a SciFig account or invoke a SciFig API. Platform editing and export are separate workflows. Scientific review remains your responsibility.

## Three workspaces

### Illustration

Turn descriptions and reference material into scientific illustrations, then refine the result with the available editing tools.

### DataChart

Build charts and graphs from tabular inputs and refine their presentation. Check values, units, axes and legends against your source data.

### FlowChart

Visualize research processes and structured workflows, then adjust nodes and relationships in the editor.

```bash
python3 scripts/build_figure_prompt.py --topic "Synthetic teaching workflow" --flow "input -> check -> review" --ratio 16:9 --keep "Synthetic"
```

[SKILL.md](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/skills/scifig-scientific-figure/SKILL.md)

Review scientific meaning, labels and sources before sharing. Editing and export options depend on the workspace and workflow; the tutorials show specific examples.

## Public resources

- [SciFig](https://scifig.ai/?ref=github-skill)
- [Poster and presentation templates](https://github.com/scifig-ai/scientific-poster-and-presentation-templates)
- [Official media library](https://github.com/lilingm963/SciFig-AI/blob/main/docs/media-library.md)
- [GitHub](https://github.com/lilingm963/SciFig-AI)

## Licenses and usage

The Skill code and documentation are MIT licensed. SciFig media and templates retain their own usage terms; the Skill’s MIT license does not extend to those resources.

[MIT](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/LICENSE)

## Use SciFig with code and AI assistants

Bring Illustration, DataChart and FlowChart into your research workflow through the public API and remote MCP server. Generate, edit and export with the same SciFig account and credit balance. The official plugin includes seven workflows. Connect without spending credits, create an illustration, edit a selected version, plot data, draw a flowchart, export files or retrieve an existing result. You can also start with a sketch, photo or PDF, enhance an existing illustration or plot a selected Excel sheet. Set a daily credit limit per connection. For eligible illustrations, open the editor link and confirm which version to add to your projects.

- [Explore the official plugin](https://github.com/lilingm963/scifig-plugins)
- [API & MCP overview](https://scifig.ai/developers)
- [MCP installation guide](https://scifig.ai/developers/mcp/install.md)
- [API reference](https://scifig.ai/docs/api)
