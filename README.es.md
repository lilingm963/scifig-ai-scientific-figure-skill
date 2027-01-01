# SciFig Scientific Figure Skill

[English](README.md) · [中文](README.zh.md) · [Français](README.fr.md) · [Español](README.es.md) · [Italiano](README.it.md) · [Deutsch](README.de.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

Un flujo ligero para figuras científicas en agentes compatibles con SKILL.md, como Codex y Claude Code. Comprende el objetivo, organiza la figura, prepara un prompt y genera un borrador con una herramienta de imagen disponible.

Organiza una figura y prepara prompts en un agente. La generación usa su herramienta de imagen o tu API configurada; este Skill no llama a una API de SciFig.

## Instalar en tu agente

Pide a tu agente que instale este repositorio o usa el comando siguiente. Reinícialo tras la instalación. Si el comando no está disponible, consulta el método admitido por tu agente.

```bash
npx -y skills@latest add lilingm963/scifig-ai-scientific-figure-skill --skill scifig-scientific-figure --agent codex --global
```

## Usar el Skill

Solicita explícitamente scifig-scientific-figure. Indica el propósito, formato, etiquetas, restricciones de las fuentes y estilo. Revisa una figura cada vez y conserva valores y unidades. Sin herramienta de imagen ni API configurada, prepara el prompt y continúa en SciFig.

[Prueba tres ejemplos](https://github.com/lilingm963/SciFig-AI/blob/main/examples/README.es.md)

![SciFig](assets/examples/sketch-to-figure-workflow.webp)

## Límites de generación y exportación

Este Skill prepara prompts y borradores de imagen; no produce por sí mismo SVG o PPTX editables, no inicia sesión en SciFig ni llama a una API de SciFig. La edición y exportación en la plataforma son procesos separados. La revisión científica sigue siendo tu responsabilidad.

## Tres espacios de trabajo

### Illustration

Convierte descripciones y referencias en ilustraciones científicas y afina el resultado con las herramientas de edición disponibles.

### DataChart

Crea gráficos a partir de tablas y ajusta su presentación. Contrasta valores, unidades, ejes y leyendas con los datos originales.

### FlowChart

Visualiza procesos de investigación y flujos estructurados, y ajusta los nodos y sus relaciones en el editor.

```bash
python3 scripts/build_figure_prompt.py --topic "Synthetic teaching workflow" --flow "input -> check -> review" --ratio 16:9 --keep "Synthetic"
```

[SKILL.md](skills/scifig-scientific-figure/SKILL.md)

Revisa el significado científico, las etiquetas y las fuentes antes de compartir. Las opciones de edición y exportación dependen del espacio y del proceso; los tutoriales muestran ejemplos concretos.

## Recursos públicos

- [SciFig](https://scifig.ai/es/?ref=github-skill)
- [Plantillas de pósteres y presentaciones](https://github.com/scifig-ai/scientific-poster-and-presentation-templates)
- [Biblioteca multimedia oficial](https://github.com/lilingm963/SciFig-AI/blob/main/docs/media-library.es.md)
- [GitHub](https://github.com/lilingm963/SciFig-AI)

## Licencias y uso

El código y la documentación del Skill tienen licencia MIT. Los materiales y las plantillas de SciFig conservan sus propios términos; la licencia MIT del Skill no se aplica a ellos.

[MIT](LICENSE)

## Usa SciFig con código y asistentes de IA

Integra los espacios Ilustraciones, Gráficos y Diagramas de flujo en tu trabajo de investigación mediante la API pública y el servidor MCP remoto. Genera, edita y exporta con la misma cuenta de SciFig y el mismo saldo de créditos. El complemento oficial permite comprobar la conexión sin gastar créditos, crear ilustraciones, editar una versión concreta, representar datos, trazar diagramas de flujo, exportar archivos y recuperar resultados. También puedes crear ilustraciones a partir de bocetos, fotos o archivos PDF, mejorar una imagen o elegir una hoja de Excel para generar un gráfico. Puedes fijar un límite diario de créditos por conexión. Si la ilustración incluye un enlace al editor, ábrelo y confirma la versión que quieres añadir a tus proyectos.

- [Explorar el plugin oficial](https://github.com/lilingm963/scifig-plugins)
- [Introducción a la API y MCP](https://scifig.ai/es/developers)
- [Guía de instalación de MCP](https://scifig.ai/es/developers/mcp/install.md)
- [Referencia de la API](https://scifig.ai/es/docs/api)
