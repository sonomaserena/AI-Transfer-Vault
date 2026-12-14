# Tenten Skills

[English](./README.md) · **繁體中文** · [简体中文](./README.zh-CN.md) · [日本語](./README.ja.md)

[Tenten](https://tenten.co) 每天實際在用的 Agent Skills，公開分享。

## 為什麼做這個 repo

在 Tenten，我們相信 Agent Skills 正在成為知識分享的新單位。一個寫得好的 skill，能把有經驗的人處理一件事的方式——流程、判斷、地雷——封裝成任何 AI agent 都能重複執行的形式。

我們在內部為真實工作設計、測試、迭代這些 skills：工程、專案管理、行銷、內容、客戶交付。這個 repo 是這些成果的公開長期紀錄——之後所有能公開的 skills 都會持續收錄到這裡，讓這個集合不斷成長。

公開分享，是因為 skills 在開放環境中會變得更好。歡迎 fork、改成適合你們技術棧的版本，也歡迎回報問題。

## 快速開始

用 [skills.sh](https://skills.sh) 安裝器：

```bash
npx skills@latest add tentenco/skills
```

或手動安裝——把任一 skill 資料夾複製到 agent 的 skills 目錄：

```bash
# Claude Code（全域）
cp -r skills/engineering/multi-model-orchestrator ~/.claude/skills/

# 或單一專案
cp -r skills/engineering/multi-model-orchestrator <project>/.claude/skills/
```

部分 skills 附帶額外元件（subagent 定義、CLAUDE.md 片段）。需要額外步驟的 skill 資料夾內都有 `SETUP.md`。

## Repo 結構

```
skills/
└── <category>/                  # engineering、pm、marketing、productivity…
    └── <skill-name>/
        ├── SKILL.md             # skill 本體（frontmatter + 指令）
        ├── SETUP.md             # 安裝步驟（如有需要）
        ├── agents/              # 附帶的 subagent 定義（如有）
        ├── scripts/             # 附帶的可執行工具（如有）
        └── 使用說明.html         # 繁體中文使用說明，含可複製的 prompt 範例
```

每個 skill 都是自包含的：一個資料夾、所需的一切，加上一份含 prompt 範例、真人可讀的使用說明。

## Skills 目錄

### Engineering（工程）

| Skill | 說明 |
|-------|------|
| [multi-model-orchestrator](./skills/engineering/multi-model-orchestrator/SKILL.md) | 把複雜開發任務交給多模型團隊執行：主模型擔任 tech-lead 指揮者，深度推理派給 Opus subagent、機械性工作派給 Sonnet subagent、需要不同視角的問題交給 Codex 盲測同儕。省下頂級模型用量，品質不打折。 |
| [fable-codex-setup](./skills/engineering/fable-codex-setup/SKILL.md) | 一次調用就把全新 Claude Code 專案初始化成「Fable 5 指揮官 × Codex 執行者」架構：檢查 OpenAI Codex plugin、將主模型設為 Fable 5、建立 deep-reasoner（Opus）、fast-worker（Sonnet）、codex-executor 三個 sub-agent，並把協作規則寫進 CLAUDE.md。是 multi-model-orchestrator 的配套初始化 skill。 |
| [content-to-skill](./skills/engineering/content-to-skill/SKILL.md) | 把任何內容——文章、筆記、prompt、工作流程、除錯過程——轉成一個可重複使用、範圍明確、可測試的 Agent Skill，並協助判斷值不值得做成 skill，以及該用 Skill、prompt、checklist 還是 Agent。 |
| [agent-research-eval](./skills/engineering/agent-research-eval/SKILL.md) | 將同一份凍結問題依序送到已設定的 AI 產品 Web 介面，以 send-once 瀏覽器自動化收集答案，再由本機 frontier judge 與 challenger 匿名評分，最後歸檔獨立的 HTML 評分表與最佳整合答案。 |
| [chatgpt-pro-coding-agent](./skills/engineering/chatgpt-pro-coding-agent/SKILL.md) | 透過固定 ChatGPT Project 與 CodexPro MCP，把 ChatGPT Pro Web 當成外部資深工程師；Codex 仍掌握 repository 權限、send-once 狀態、本機驗收與最終完成判定。 |
| [claude-code-loop-harness](./skills/engineering/claude-code-loop-harness/SKILL.md) | 依據 Boris Cherny 公開的 Claude Code 方法，設計並執行有明確上限的 Agent Harness。清楚區分 `/loop`、`/goal`、hooks、routines、Dynamic Workflows 與 worktrees，並強制 pilot、硬性預算、獨立驗證、人工批准閘門及可稽核的執行紀錄。 |
| [voice-ramble-spec-agent](./skills/engineering/voice-ramble-spec-agent/SKILL.md) | 把混亂的口述產品或軟體想法，透過意圖重建、一次一題的需求訪談、規格凍結與獨立執行閘門，轉成已確認、可測試的規格與乾淨的 Coding Agent 交接文件。 |
| [reuse-first](./skills/engineering/reuse-first/SKILL.md) | 在重大實作前強制完成有證據的重用決策：先查找內部程式碼與相關 Agent Skills，再研究 repositories 與 packages、評分候選方案，最後明確選擇 USE、ADAPT、HARVEST 或 BUILD，通過閘門後才開始寫程式。 |

### Business（商業研究）

| Skill | 說明 |
|-------|------|
| [Co-founder / Business Research](./skills/business/co-founder-business-research/SKILL.md) | 把 idea、社群案例或創辦人簡報做成可查證、可操作的研究 Dashboard：還原商業機制、核對實際商品與店家、完整成本與分階段預算、證據和決策台帳，並完成文件預覽、互動與交接驗收。 |

### Content（內容）

| Skill | 說明 |
|-------|------|
| [codex-auto-clip-workflow](./skills/content/codex-auto-clip-workflow/SKILL.md) | 讓 AI coding agent 把參考爆款影片的分鏡結構套用到你自己的素材上，自動化短影音剪輯：FFmpeg 偵測鏡頭切點、視覺比對素材、生成 TTS 旁白＋字幕，輸出成可再編輯的剪映草稿。 |
| [kura-yang-content-pipeline](./skills/content/kura-yang-content-pipeline/SKILL.md) | 以 Kura Yang／MOT TIMES 式編輯語氣撰寫可直接刊登的繁體中文設計、建築、旅宿、產品與人物深度長文，並內建節奏變化、語意密度與控制性不完美三項寫作指紋。 |
| [tenten-blog-writer](./skills/content/tenten-blog-writer/SKILL.md) | 從主題、草稿或社群 URL 產出雙語編輯包：繁體中文長文加上原生撰寫（非翻譯）的英文版，內建 30 項 AI 痕跡清查、臺灣化與教育部標點規範、深度與來源標準、SEO/AEO/GEO 結構、三層品質檢核，以及 Nano Banana infographic prompts。內部連結改由線上 MCP 內容索引提供，不再依賴 CSV——換成自己的資料庫即可沿用。 |
| [aman-style-writer](./skills/content/aman-style-writer/SKILL.md) | 用 Aman Resorts 的品牌語調寫編輯與行銷文案——從他們完整公開編輯庫（50 篇、47,784 字）逆向工程出的寫作規格。內含長文／卡片兩套語域模型、量化節奏基準，以及一支校準過的 Python 檢核器：26/26 篇真實 Aman 文章通過，通用奢華旅遊爛文案則會被擋下。 |

### Marketing（行銷）

| Skill | 說明 |
|-------|------|
| [sns-ops-ai-team](./skills/marketing/sns-ops-ai-team/SKILL.md) | 為社群內容建立角色分工的「AI 運營團隊」——策略、研究、企劃、文案、流量＋銷售設計、任務追蹤——讓 AI 做運營的活，人只負責審核與拍板。 |
| [tenten-link-building](./skills/marketing/tenten-link-building/SKILL.md) | SEO 內部連結自動化：寫文章時查詢線上 MCP 內容索引（標題、關鍵字、GA4 流量權重排序），依嚴格政策插入 3–5 個同語言內部連結，發佈後把新 URL 回填提交搜尋引擎。連接 Tenten 的索引——可改接你自己的內容資料庫。 |
| [go-to-market-audit](./skills/marketing/go-to-market-audit/SKILL.md) | 把原始的產品／變現想法煉成經過拷問的 GTM 計畫:先對既有資產做證據偵察,再走 12 站決策樹拷問(戰略角色、ICP、灘頭堡市場、定價、建置順序、停損線等),產出創始文件 GTM-STRATEGY.md 與精緻的自包含 HTML review(含待簽核清單)。Express 模式一次跑完並記錄所有決策;互動模式逐題拷問。 |

*之後發布更多 skills 時，會陸續增加 PM、生產力等分類。*

## 授權

MIT — 見 [LICENSE](./LICENSE)。
