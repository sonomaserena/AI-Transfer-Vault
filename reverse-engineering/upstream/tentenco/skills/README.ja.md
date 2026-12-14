# Tenten Skills

[English](./README.md) · [繁體中文](./README.zh-TW.md) · [简体中文](./README.zh-CN.md) · **日本語**

[Tenten](https://tenten.co) が日々の実務で使っている Agent Skills を、パブリックに公開しています。

## このリポジトリの目的

Tenten では、Agent Skills がナレッジ共有の新しい単位になりつつあると考えています。よく書かれた skill は、経験者の仕事の進め方——プロセス、判断基準、落とし穴——を、どんな AI エージェントでも再現可能な形にパッケージ化したものです。

私たちは、エンジニアリング、プロジェクト管理、マーケティング、コンテンツ制作、クライアントワークといった実務のために、社内で skills を設計・テスト・改善しています。このリポジトリはその成果の公開アーカイブです。今後、公開可能なすべての skills を継続的にここへ記録していくため、コレクションは増え続けます。

公開する理由はシンプルで、skills はオープンな場でこそ磨かれるからです。ぜひ fork して、自分たちのスタックに合わせて改変し、問題があれば教えてください。

## クイックスタート

[skills.sh](https://skills.sh) インストーラーを使う場合：

```bash
npx skills@latest add tentenco/skills
```

手動インストールの場合——任意の skill フォルダをエージェントの skills ディレクトリへコピーします：

```bash
# Claude Code（グローバル）
cp -r skills/engineering/multi-model-orchestrator ~/.claude/skills/

# プロジェクト単位
cp -r skills/engineering/multi-model-orchestrator <project>/.claude/skills/
```

一部の skills には追加コンポーネント（subagent 定義、CLAUDE.md スニペット）が付属します。追加手順が必要な skill のフォルダには `SETUP.md` があります。

## リポジトリ構成

```
skills/
└── <category>/                  # engineering、pm、marketing、productivity…
    └── <skill-name>/
        ├── SKILL.md             # skill 本体（frontmatter + 指示）
        ├── SETUP.md             # インストール手順（必要な場合）
        ├── agents/              # 付属の subagent 定義（ある場合）
        ├── scripts/             # 付属の実行スクリプト（ある場合）
        └── 使用說明.html         # 繁体字中国語の使用ガイド（プロンプト例付き）
```

各 skill は自己完結型です：1 フォルダに必要なものすべてと、コピペで使えるプロンプト例付きのガイドが入っています。

## Skills カタログ

### Engineering（エンジニアリング）

| Skill | 説明 |
|-------|------|
| [multi-model-orchestrator](./skills/engineering/multi-model-orchestrator/SKILL.md) | 複雑な開発タスクをマルチモデルのチームで実行：メインモデルがテックリードとして指揮を執り、深い推論は Opus subagent へ、機械的な作業は Sonnet subagent へ、別視点が必要な問題は Codex にブラインドで委任。トップティアモデルの使用量を節約しつつ品質を維持します。 |
| [fable-codex-setup](./skills/engineering/fable-codex-setup/SKILL.md) | 新しい Claude Code プロジェクトを一回の呼び出しで「Fable 5 オーケストレーター × Codex 実行役」構成にブートストラップ：OpenAI Codex プラグインの確認、メインモデルを Fable 5 に設定、deep-reasoner（Opus）・fast-worker（Sonnet）・codex-executor の 3 つの subagent を作成し、CLAUDE.md にオーケストレーションのワークフローを書き込みます。multi-model-orchestrator のセットアップ用コンパニオン skill。 |
| [content-to-skill](./skills/engineering/content-to-skill/SKILL.md) | あらゆるコンテンツ——記事、メモ、プロンプト、ワークフロー、デバッグ記録——を再利用可能でスコープが明確、かつテスト可能な Agent Skill に変換。skill 化する価値があるかの判断や、Skill・プロンプト・チェックリスト・Agent のどれを使うべきかの選択も支援します。 |
| [agent-research-eval](./skills/engineering/agent-research-eval/SKILL.md) | 同一の凍結済み質問を設定済み AI 製品の Web UI に順番に送り、send-once のブラウザ自動化で回答を収集。ローカルの frontier judge と challenger が匿名評価し、HTML スコアカードと別途統合したベスト回答を保存します。 |
| [chatgpt-pro-coding-agent](./skills/engineering/chatgpt-pro-coding-agent/SKILL.md) | 固定 ChatGPT Project と CodexPro MCP を通じて ChatGPT Pro Web を外部シニアエンジニアとして利用しつつ、Codex がリポジトリ権限、send-once 状態、ローカル検証、最終完了判定を保持します。 |
| [claude-code-loop-harness](./skills/engineering/claude-code-loop-harness/SKILL.md) | Boris Cherny が公開した Claude Code の手法を基に、上限付き Agent Harness を設計・実行します。`/loop`、`/goal`、hooks、routines、Dynamic Workflows、worktrees を区別し、pilot、ハード予算、独立検証、人間の承認ゲート、監査可能な実行記録を必須にします。 |
| [voice-ramble-spec-agent](./skills/engineering/voice-ramble-spec-agent/SKILL.md) | 散らかった口頭の製品・ソフトウェア案を、意図の再構築、一問ずつの要件確認、仕様の凍結、独立した実行ゲートを通じて、確認済みでテスト可能な仕様と明確な Coding Agent 引き継ぎ文書に変換します。 |
| [reuse-first](./skills/engineering/reuse-first/SKILL.md) | 大規模な実装前に、根拠のある再利用判断を必須化します。内部コードと関連 Agent Skills を確認し、repositories と packages を調査して候補を評価したうえで、コーディング前に USE・ADAPT・HARVEST・BUILD のいずれかを明示的に選択します。 |

### Business（事業リサーチ）

| Skill | 説明 |
|-------|------|
| [Co-founder / Business Research](./skills/business/co-founder-business-research/SKILL.md) | アイデアや参考事例を、出典付きの事業調査と操作できるDashboardに変換。事業モデルの整理、実商品と仕入先の確認、総コストと段階的予算、根拠と意思決定の記録、文書プレビューと動作検証までを扱います。 |

### Content（コンテンツ）

| Skill | 説明 |
|-------|------|
| [codex-auto-clip-workflow](./skills/content/codex-auto-clip-workflow/SKILL.md) | AI コーディングエージェントが参考にしたバズ動画のショット構成を自分の素材へ適用し、短尺動画編集を自動化：FFmpeg でカット検出、素材をビジュアルマッチング、TTS ナレーション＋字幕を生成し、再編集可能な CapCut（剪映）ドラフトとして出力します。 |
| [kura-yang-content-pipeline](./skills/content/kura-yang-content-pipeline/SKILL.md) | Kura Yang／MOT TIMES を参考にした編集トーンで、デザイン、建築、ホテル、製品、人物に関する掲載可能な繁体字中国語の長文記事を作成し、リズム、意味密度、意図的な不完全さを組み込みます。 |
| [tenten-blog-writer](./skills/content/tenten-blog-writer/SKILL.md) | トピック、下書き、SNS の URL からバイリンガル編集パッケージを生成します。繁体字中国語の長文記事と、翻訳ではなくネイティブに書き起こした英語版をセットで出力し、30 項目の AI 臭さ検出、台湾ローカライズと句読点規則、深さと出典の基準、SEO/AEO/GEO 構造、3 層の品質ゲート、Nano Banana インフォグラフィック用プロンプトを備えます。内部リンクは CSV ではなくライブの MCP コンテンツインデックスから取得し、自前のデータベースに差し替えられます。 |
| [aman-style-writer](./skills/content/aman-style-writer/SKILL.md) | Aman Resorts のハウスボイスで編集・マーケティングのコピーを書く——公開されている編集記事ライブラリ全体（50 記事・47,784 語）からリバースエンジニアリングした執筆仕様。長文編集とカードコピーという 2 つのレジスターモデル、実測に基づくリズム目標、そして校正済みの Python チェッカーを同梱（実際の Aman 記事 26/26 が通過し、ありがちな高級旅行コピーは弾かれます）。 |

### Marketing（マーケティング）

| Skill | 説明 |
|-------|------|
| [sns-ops-ai-team](./skills/marketing/sns-ops-ai-team/SKILL.md) | ソーシャルメディア運用のために役割分担した「AI 運用チーム」を構築——戦略・リサーチ・企画・コピーライティング・集客＋販売設計・タスク管理——を AI が担い、人間はレビューと承認だけを行います。 |
| [tenten-link-building](./skills/marketing/tenten-link-building/SKILL.md) | SEO 内部リンクの自動化：記事執筆時にオンライン MCP コンテンツインデックス（タイトル・キーワード・GA4 トラフィック加重ランキング）を照会し、厳格なポリシーに従って同一言語の内部リンクを 3–5 件挿入、公開後は新 URL を検索エンジンへ送信します。Tenten のインデックスに接続——自社のコンテンツ DB にも応用可能。 |
| [go-to-market-audit](./skills/marketing/go-to-market-audit/SKILL.md) | 生の製品・マネタイズのアイデアを、検証済みの GTM 計画に鍛え上げます:既存アセットのエビデンス調査、12 ステーションの意思決定ツリー尋問(戦略的役割・ICP・ビーチヘッド市場・価格設定・構築順序・撤退基準など)を経て、創業ドキュメント GTM-STRATEGY.md とサインオフチェックリスト付きの洗練された自己完結型 HTML レビューを出力。Express モードは一括実行で全決定を記録、対話モードは一問ずつ尋問します。 |

*今後 skills の公開に合わせて、PM・生産性などのカテゴリを追加していきます。*

## ライセンス

MIT — [LICENSE](./LICENSE) を参照。
