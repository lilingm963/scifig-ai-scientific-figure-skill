# SciFig Scientific Figure Skill

[English](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.md) · [中文](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.zh.md) · [Français](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.fr.md) · [Español](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.es.md) · [Italiano](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.it.md) · [Deutsch](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.de.md) · [日本語](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ja.md) · [한국어](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ko.md)

Ein schlanker Arbeitsablauf für wissenschaftliche Abbildungen in Agenten mit SKILL.md-Unterstützung, darunter Codex und Claude Code. Forschungsziel klären, Abbildung strukturieren, Prompt formulieren und mit einem verfügbaren Bildwerkzeug einen Entwurf erstellen.

Strukturieren Sie Abbildungen und formulieren Sie Prompts in einem Agenten. Die Generierung nutzt dessen Bildwerkzeug oder Ihre konfigurierte Bild-API; dieser Skill ruft keine SciFig-API auf.

## Im Agenten installieren

Bitten Sie Ihren Agenten, dieses Repository zu installieren, oder verwenden Sie den folgenden Befehl. Starten Sie den Agenten danach neu. Ist der Befehl nicht verfügbar, prüfen Sie die unterstützte Installationsmethode.

```bash
npx -y skills@latest add lilingm963/scifig-ai-scientific-figure-skill --skill scifig-scientific-figure --agent codex --global
```

## Skill verwenden

Fordern Sie scifig-scientific-figure ausdrücklich an. Geben Sie Zweck, Seitenverhältnis, Beschriftungen, Quellvorgaben und Stil an. Prüfen Sie eine Abbildung nach der anderen und bewahren Sie Werte und Einheiten. Ohne Bildwerkzeug oder konfigurierte API bereiten Sie den Prompt vor und arbeiten auf SciFig weiter.

[Drei Beispiele ausprobieren](https://github.com/lilingm963/SciFig-AI/blob/main/examples/https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.de.md)

![SciFig](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/raw/main/assets/examples/sketch-to-figure-workflow.webp)

## Grenzen von Generierung und Export

Dieser Skill erstellt Prompts und Rasterentwürfe. Er erzeugt selbst keine bearbeitbaren SVG- oder PPTX-Dateien, meldet sich nicht bei SciFig an und ruft keine SciFig-API auf. Bearbeitung und Export auf der Plattform sind separate Abläufe. Die wissenschaftliche Prüfung liegt bei Ihnen.

## Drei Arbeitsbereiche

### Illustration

Erstellen Sie wissenschaftliche Illustrationen aus Beschreibungen und Referenzen und verfeinern Sie das Ergebnis mit den verfügbaren Werkzeugen.

### DataChart

Erstellen Sie Diagramme aus Tabellendaten und passen Sie die Darstellung an. Prüfen Sie Werte, Einheiten, Achsen und Legenden anhand der Quelldaten.

### FlowChart

Visualisieren Sie Forschungsprozesse und strukturierte Abläufe und bearbeiten Sie anschließend Knoten und Beziehungen im Editor.

```bash
python3 scripts/build_figure_prompt.py --topic "Synthetic teaching workflow" --flow "input -> check -> review" --ratio 16:9 --keep "Synthetic"
```

[SKILL.md](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/skills/scifig-scientific-figure/SKILL.md)

Prüfen Sie vor dem Teilen die wissenschaftliche Bedeutung, Beschriftungen und Quellen. Bearbeitung und Export hängen vom Arbeitsbereich und Ablauf ab; die Tutorials zeigen konkrete Beispiele.

## Öffentliche Ressourcen

- [SciFig](https://scifig.ai/de/?ref=github-skill)
- [Poster- und Präsentationsvorlagen](https://github.com/scifig-ai/scientific-poster-and-presentation-templates)
- [Offizielle Medienbibliothek](https://github.com/lilingm963/SciFig-AI/blob/main/docs/media-library.de.md)
- [GitHub](https://github.com/lilingm963/SciFig-AI)

## Lizenzen und Nutzung

Code und Dokumentation des Skills stehen unter der MIT-Lizenz. SciFig-Medien und -Vorlagen behalten eigene Nutzungsbedingungen; die MIT-Lizenz des Skills gilt nicht für diese Ressourcen.

[MIT](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/LICENSE)

## SciFig mit Code und KI-Assistenten nutzen

Binden Sie die Arbeitsbereiche Illustrationen, Datendiagramme und Flussdiagramme über die öffentliche API und den Remote-MCP-Server in Ihre Forschung ein. Nutzen Sie für die Erstellung, Bearbeitung und den Export dasselbe SciFig-Konto und Credit-Guthaben. Mit dem offiziellen Plugin können Sie die Verbindung ohne Guthabenverbrauch prüfen, Illustrationen erstellen, eine bestimmte Version bearbeiten, Daten visualisieren, Flussdiagramme zeichnen, Dateien exportieren und Ergebnisse erneut abrufen. Sie können auch Skizzen, Fotos oder PDFs als Vorlage verwenden, Abbildungen verbessern oder Daten aus einem bestimmten Excel-Arbeitsblatt visualisieren. Für jede Verbindung lässt sich ein tägliches Credit-Limit festlegen. Wenn die Abbildung einen Link zum Editor enthält, öffnen Sie ihn und bestätigen Sie die Version, die Sie zu Ihren Projekten hinzufügen möchten.

- [Offizielles Plugin entdecken](https://github.com/lilingm963/scifig-plugins)
- [Überblick über API und MCP](https://scifig.ai/de/developers)
- [MCP-Installationsanleitung](https://scifig.ai/de/developers/mcp/install.md)
- [API-Referenz](https://scifig.ai/de/docs/api)
