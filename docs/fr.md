# SciFig Scientific Figure Skill

[English](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.md) · [中文](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.zh.md) · [Français](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.fr.md) · [Español](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.es.md) · [Italiano](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.it.md) · [Deutsch](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.de.md) · [日本語](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ja.md) · [한국어](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ko.md)

Un parcours léger de création de figures pour les agents compatibles avec SKILL.md, dont Codex et Claude Code. Définissez l’objectif, structurez la figure, préparez un prompt et générez un brouillon avec un outil d’image disponible.

Structurez une figure et préparez des prompts dans un agent. La génération utilise son outil d’image ou votre API configurée ; ce Skill n’appelle pas d’API SciFig.

## Installer dans votre agent

Demandez à votre agent d’installer ce dépôt ou utilisez la commande ci-dessous. Redémarrez-le après l’installation. Si la commande n’est pas disponible, consultez la méthode prise en charge par votre agent.

```bash
npx -y skills@latest add lilingm963/scifig-ai-scientific-figure-skill --skill scifig-scientific-figure --agent codex --global
```

## Utiliser le Skill

Demandez explicitement scifig-scientific-figure. Précisez l’usage, le format, les libellés, les contraintes des sources et le style. Vérifiez une figure à la fois et conservez valeurs et unités. Sans outil d’image ni API configurée, préparez le prompt puis poursuivez sur SciFig.

[Trois exemples à essayer](https://github.com/lilingm963/SciFig-AI/blob/main/examples/https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.fr.md)

![SciFig](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/raw/main/assets/examples/sketch-to-figure-workflow.webp)

## Limites de génération et d’export

Ce Skill prépare des prompts et des brouillons matriciels ; il ne produit pas lui-même de SVG ou PPTX éditable, ne connecte pas de compte SciFig et n’appelle pas d’API SciFig. La modification et l’export sur la plateforme sont distincts. La vérification scientifique vous incombe.

## Trois espaces de travail

### Illustration

Transformez descriptions et références en illustrations scientifiques, puis affinez le résultat avec les outils disponibles.

### DataChart

Créez des graphiques à partir de tableaux et soignez leur présentation. Vérifiez valeurs, unités, axes et légendes avec les données sources.

### FlowChart

Visualisez des processus de recherche et des parcours structurés, puis ajustez les nœuds et leurs relations dans l’éditeur.

```bash
python3 scripts/build_figure_prompt.py --topic "Synthetic teaching workflow" --flow "input -> check -> review" --ratio 16:9 --keep "Synthetic"
```

[SKILL.md](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/skills/scifig-scientific-figure/SKILL.md)

Vérifiez le sens scientifique, les libellés et les sources avant de partager. Les options de modification et d’export varient selon l’espace et le parcours ; les tutoriels présentent des exemples précis.

## Ressources publiques

- [SciFig](https://scifig.ai/fr/?ref=github-skill)
- [Modèles d’affiches et de présentations](https://github.com/scifig-ai/scientific-poster-and-presentation-templates)
- [Médiathèque officielle](https://github.com/lilingm963/SciFig-AI/blob/main/docs/media-library.fr.md)
- [GitHub](https://github.com/lilingm963/SciFig-AI)

## Licences et utilisation

Le code et la documentation du Skill sont sous licence MIT. Les médias et modèles SciFig conservent leurs propres conditions ; la licence MIT du Skill ne s’y étend pas.

[MIT](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/LICENSE)

## Utiliser SciFig avec du code et des assistants IA

Intégrez les espaces Illustrations, Graphiques et Diagrammes de flux à votre travail de recherche grâce à l’API publique et au serveur MCP distant. Générez, modifiez et exportez avec le même compte SciFig et le même solde de crédits. Le plugin officiel propose sept fonctions pour vérifier la connexion sans dépenser de crédits, créer une illustration, modifier une version précise, tracer un graphique, créer un diagramme de flux, exporter des fichiers ou retrouver un résultat. Vous pouvez aussi partir d’un croquis, d’une photo ou d’un PDF, améliorer une illustration ou tracer un graphique à partir d’une feuille Excel de votre choix. Fixez une limite quotidienne de crédits par connexion. Si l’illustration comporte un lien vers l’éditeur, ouvrez-le et confirmez l’ajout de cette version à vos projets.

- [Découvrir le plugin officiel](https://github.com/lilingm963/scifig-plugins)
- [Présentation de l’API et du MCP](https://scifig.ai/fr/developers)
- [Guide d’installation MCP](https://scifig.ai/fr/developers/mcp/install.md)
- [Référence de l’API](https://scifig.ai/fr/docs/api)
