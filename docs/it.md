# SciFig Scientific Figure Skill

[English](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.md) · [中文](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.zh.md) · [Français](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.fr.md) · [Español](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.es.md) · [Italiano](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.it.md) · [Deutsch](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.de.md) · [日本語](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ja.md) · [한국어](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ko.md)

Un flusso leggero per figure scientifiche negli agenti compatibili con SKILL.md, tra cui Codex e Claude Code. Definisci l’obiettivo, struttura la figura, prepara un prompt e genera una bozza con uno strumento per immagini disponibile.

Struttura una figura e prepara i prompt in un agente. La generazione usa il suo strumento per immagini o l’API configurata; questo Skill non chiama un’API SciFig.

## Installa nel tuo agente

Chiedi al tuo agente di installare questo repository oppure usa il comando seguente. Riavvialo dopo l’installazione. Se il comando non è disponibile, verifica il metodo supportato dal tuo agente.

```bash
npx -y skills@latest add lilingm963/scifig-ai-scientific-figure-skill --skill scifig-scientific-figure --agent codex --global
```

## Usa lo Skill

Richiedi esplicitamente scifig-scientific-figure. Specifica scopo, proporzioni, etichette, vincoli delle fonti e stile. Verifica una figura alla volta, preservando valori e unità. Senza strumento per immagini o API configurata, prepara il prompt e continua su SciFig.

[Prova tre esempi](https://github.com/lilingm963/SciFig-AI/blob/main/examples/https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.it.md)

![SciFig](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/raw/main/assets/examples/sketch-to-figure-workflow.webp)

## Limiti di generazione ed esportazione

Questo Skill prepara prompt e bozze raster; non produce direttamente SVG o PPTX modificabili, non autentica un account SciFig e non chiama un’API SciFig. Modifica ed esportazione sulla piattaforma sono flussi separati. La verifica scientifica resta responsabilità dell’utente.

## Tre spazi di lavoro

### Illustration

Trasforma descrizioni e riferimenti in illustrazioni scientifiche, poi perfeziona il risultato con gli strumenti di modifica disponibili.

### DataChart

Crea grafici da dati tabellari e curane la presentazione. Verifica valori, unità, assi e legende rispetto ai dati originali.

### FlowChart

Visualizza processi di ricerca e flussi strutturati, poi modifica nodi e relazioni nell’editor.

```bash
python3 scripts/build_figure_prompt.py --topic "Synthetic teaching workflow" --flow "input -> check -> review" --ratio 16:9 --keep "Synthetic"
```

[SKILL.md](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/skills/scifig-scientific-figure/SKILL.md)

Prima di condividere, verifica il significato scientifico, le etichette e le fonti. Le opzioni di modifica ed esportazione dipendono dallo spazio e dal flusso di lavoro; i tutorial mostrano esempi concreti.

## Risorse pubbliche

- [SciFig](https://scifig.ai/it/?ref=github-skill)
- [Modelli per poster e presentazioni](https://github.com/scifig-ai/scientific-poster-and-presentation-templates)
- [Raccolta multimediale ufficiale](https://github.com/lilingm963/SciFig-AI/blob/main/docs/media-library.it.md)
- [GitHub](https://github.com/lilingm963/SciFig-AI)

## Licenze e utilizzo

Il codice e la documentazione dello Skill sono sotto licenza MIT. Materiali e modelli SciFig mantengono condizioni proprie; la licenza MIT dello Skill non si estende a queste risorse.

[MIT](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/LICENSE)

## Usa SciFig con codice e assistenti IA

Integra gli spazi Illustrazioni, Grafici e Diagrammi di flusso nel tuo lavoro di ricerca tramite l’API pubblica e il server MCP remoto. Genera, modifica ed esporta con lo stesso account SciFig e lo stesso saldo crediti. Il plugin ufficiale offre sette funzioni per verificare la connessione senza consumare crediti, creare illustrazioni, modificare una versione specifica, tracciare grafici, disegnare diagrammi di flusso, esportare file e recuperare risultati. Puoi anche partire da uno schizzo, una foto o un PDF, migliorare un’illustrazione o creare un grafico da un foglio Excel a scelta. Puoi impostare un limite giornaliero di crediti per ogni connessione. Se l’illustrazione include un link all’editor, aprilo e conferma l’aggiunta di questa versione ai tuoi progetti.

- [Scopri il plugin ufficiale](https://github.com/lilingm963/scifig-plugins)
- [Panoramica di API e MCP](https://scifig.ai/it/developers)
- [Guida all’installazione MCP](https://scifig.ai/it/developers/mcp/install.md)
- [Riferimento API](https://scifig.ai/it/docs/api)
