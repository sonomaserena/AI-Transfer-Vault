# reuse-first

給 Codex 使用的 **Reuse-First Engineering Gate**。

它的目的不是「幫你搜尋 GitHub」而已，而是強制 Agent 在大型開發工作開始前依序完成：

`Internal Reuse → Skill Discovery → GitHub/Package Search → Evaluation → USE/ADAPT/HARVEST/BUILD → Plan → Code`

## 建議安裝方式

### 方式 A：GitHub CLI（推薦）

先確認 `gh` 已登入，且版本包含 `gh skill`：

```bash
gh auth status
gh skill --help
```

在本資料夾的上一層執行：

```bash
gh skill install ./reuse-first   --from-local   --agent codex   --scope user
```

安裝後確認：

```bash
gh skill list --agent codex --scope user
```

重新啟動 Codex，讓它重新載入 Skills。

### 方式 B：手動安裝

Codex 目前可從使用者層級的 `~/.agents/skills` 載入 Skill：

```bash
mkdir -p ~/.agents/skills/reuse-first
cp SKILL.md ~/.agents/skills/reuse-first/SKILL.md
```

之後重新啟動 Codex。

## 搭配建議

這個 Skill 是 orchestrator。若環境中已有下列 Skills，它會把它們當作 subroutine：

- `find-skills`
- `github-search`
- `github-repo-explore`

沒有安裝也能運作，因為核心 discovery 優先使用 GitHub CLI：

```bash
gh skill search
gh skill preview
gh search repos
gh search code
gh repo view
```

## 建議使用方式

你可以直接對 Codex 說：

```text
Use reuse-first before designing or implementing this feature.
```

或把它安裝成 user-scope，讓 Codex 根據 `description` 自動判斷何時啟用。

## 安全原則

- 第三方 Skill 先 preview、再決定是否安裝。
- 不自動把未審查 Skill 安裝到 user/global scope。
- Repo 必須檢查 license、maintenance、security 與 integration cost。
- `BUILD` 是最後選項，不是預設選項。
