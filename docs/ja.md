# SciFig Scientific Figure Skill

[English](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.md) · [中文](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.zh.md) · [Français](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.fr.md) · [Español](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.es.md) · [Italiano](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.it.md) · [Deutsch](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.de.md) · [日本語](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ja.md) · [한국어](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ko.md)

Codex や Claude Code など、SKILL.md に対応するエージェント向けの軽量な科学図表制作フローです。研究の目的を把握し、図を構成してプロンプトを準備し、利用可能な画像ツールで草案を生成します。

エージェントで図の構成とプロンプトを準備します。生成には利用可能な画像ツールか設定済みの画像 API を使います。この Skill は SciFig API を呼び出しません。

## エージェントにインストール

エージェントにこのリポジトリのインストールを依頼するか、以下のコマンドを使います。インストール後にエージェントを再起動してください。コマンドが使えない場合は、対応するインストール方法を確認してください。

```bash
npx -y skills@latest add lilingm963/scifig-ai-scientific-figure-skill --skill scifig-scientific-figure --agent codex --global
```

## Skill を使う

scifig-scientific-figure を明示的に指定し、用途、縦横比、ラベル、出典に関する制約、スタイルを伝えます。1点ずつ確認し、元の数値と単位を保持してください。画像ツールや設定済み API がなければ、プロンプトを準備して SciFig で続けます。

[3つの作例を試す](https://github.com/lilingm963/SciFig-AI/blob/main/examples/https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ja.md)

![SciFig](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/raw/main/assets/examples/sketch-to-figure-workflow.webp)

## 生成・書き出しの範囲

この Skill はプロンプトとラスター画像の草案を準備します。編集可能な SVG や PPTX の作成、SciFig アカウントの認証、SciFig API の呼び出しは行いません。プラットフォーム上の編集・書き出しは別の手順です。科学的な内容はご自身で確認してください。

## 3つのワークスペース

### Illustration

説明や参考資料から科学イラストを作成し、利用できる編集ツールで仕上げます。

### DataChart

表形式のデータからグラフを作成し、見せ方を調整します。数値、単位、軸、凡例を元データと照合してください。

### FlowChart

研究プロセスや構造化された手順を図にし、エディターでノードと関係を調整します。

```bash
python3 scripts/build_figure_prompt.py --topic "Synthetic teaching workflow" --flow "input -> check -> review" --ratio 16:9 --keep "Synthetic"
```

[SKILL.md](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/skills/scifig-scientific-figure/SKILL.md)

共有する前に科学的な意味、ラベル、出典を確認してください。編集・書き出しの選択肢はワークスペースや制作手順によって異なります。チュートリアルで具体例をご覧ください。

## 公開リソース

- [SciFig](https://scifig.ai/ja/?ref=github-skill)
- [ポスター・プレゼンテーション用テンプレート](https://github.com/scifig-ai/scientific-poster-and-presentation-templates)
- [公式メディアライブラリ](https://github.com/lilingm963/SciFig-AI/blob/main/docs/media-library.ja.md)
- [GitHub](https://github.com/lilingm963/SciFig-AI)

## ライセンスと利用について

Skill のコードとドキュメントは MIT ライセンスです。SciFig の素材とテンプレートにはそれぞれの利用条件があり、Skill の MIT ライセンスは適用されません。

[MIT](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/LICENSE)

## コードや AI アシスタントから SciFig を使う

公開 API とリモート MCP サーバーを通じて、科学イラスト、データグラフ、フローチャートの各ワークスペースを研究のワークフローに組み込めます。同じ SciFig アカウントとクレジット残高で生成・編集・エクスポートができます。公式プラグインでは、クレジットを消費せずに接続を確認できます。ほかに、イラスト作成、指定した版の編集、データのグラフ化、フローチャート作成、ファイルの書き出し、作成済みの結果の取得に対応しています。スケッチ、写真、PDF からの作図や、既存の図の画質改善、Excel で指定したシートのグラフ化にも対応しています。接続ごとに 1 日のクレジット利用上限を設定できます。図に編集用リンクがある場合は、リンクを開いてバージョンを確認し、プロジェクトに追加できます。

- [公式プラグインを見る](https://github.com/lilingm963/scifig-plugins)
- [API・MCP の概要](https://scifig.ai/ja/developers)
- [MCP インストールガイド](https://scifig.ai/ja/developers/mcp/install.md)
- [API リファレンス](https://scifig.ai/ja/docs/api)
