<div align="center">

<img src="./assets/banner.jpg" alt="ALL-MCP-DEV-PROGRAMMING — MCP Servers, Agent Skills & Unified Plugins Banner" width="100%" />

# ⚡ ALL-MCP-DEV-PROGRAMMING

**An AI-Readable Master Guide & Configuration Index for Plugging In MCP Servers, Agent Skills, and Unified Plugins**

[![MCP Standard](https://img.shields.io/badge/Protocol-MCP%20Ready-0EA5E9?style=for-the-badge)](https://modelcontextprotocol.io/)
[![Agent Skills](https://img.shields.io/badge/Agent-Skills%20%26%20Plugins-10B981?style=for-the-badge)](#-part-2-how-to-plug-in-agent-skills)
[![Repositories Indexed](https://img.shields.io/badge/Indexed%20Repos-91-8B5CF6?style=for-the-badge)](#-master-repository-index-all-91-repos)
[![Plugins & Skills](https://img.shields.io/badge/Local%20Ecosystem-38%20Plugins%20%7C%20796%20Skills-EC4899?style=for-the-badge)](#-part-5-installed-ecosystem-inventory-38-plugins-31-mcps-796-skills)
[![AI Parseable](https://img.shields.io/badge/Format-AI%20Agent%20Readable-F59E0B?style=for-the-badge)](#-ai-agent-bootstrap--auto-install-protocol)
[![Self-Healing Check](https://img.shields.io/badge/Post--Install-Auto--Audit%20%26%20Fix-14B8A6?style=for-the-badge)](#step-5-post-install-auto-audit-surgical-auto-fix--health-gate)

<br/>

[🤖 AI Auto-Install](#-ai-agent-bootstrap--auto-install-protocol) •
[🩺 Auto-Audit &amp; Fix](#step-5-post-install-auto-audit-surgical-auto-fix--health-gate) •
[🧭 Architecture](#-architecture--decision-flow) •
[📋 91-Repo Index](#-master-repository-index-all-91-repos) •
[🔌 MCP Setup](#-part-1-how-to-plug-in-mcp-servers) •
[🧠 Skills Setup](#-part-2-how-to-plug-in-agent-skills) •
[📦 Plugin Bundles](#-part-3-how-to-bundle-mcp--skills-as-a-plugin) •
[🛠️ SDKs &amp; Inspector](#-part-4-build--debug-mcp-servers-sdks-inspector--spec) •
[🧩 Installed Ecosystem](#-part-5-installed-ecosystem-inventory-38-plugins-31-mcps-796-skills)

</div>

> [!NOTE]
> **Purpose:** This repository is a structured, **AI-first + human-friendly** reference explaining **which repositories provide MCP servers**, **which provide Agent Skills (or both)**, and **exactly how an AI coding agent or developer can plug them in** — **always asking the user to choose their platform first** (Antigravity, VS Code, VS Code Insiders, Cursor, Claude Code, Claude Desktop, Windsurf, Gemini CLI, OpenAI Codex CLI, Cline / Roo Code, OpenCode, or Custom) and generating **platform-native** MCP configs, Agent Skills, and Plugin bundles.

---

## 🗂️ Quick Navigation Grid

<table>
  <tr>
    <td width="33%" valign="top">
      <h4>🌐 Browser &amp; Web Scraping</h4>
      <p>Live browser control, DevTools inspection, crawling, and store scrapers.</p>
      <a href="#1-browser-automation--web-scraping">5 MCP Servers →</a>
    </td>
    <td width="33%" valign="top">
      <h4>💻 Code, Docs &amp; GitHub</h4>
      <p>Versioned docs (Context7), GitHub control, local code graphs, AST refactoring, and Repomix.</p>
      <a href="#2-code-intelligence-docs--github">5 MCP Servers →</a>
    </td>
    <td width="33%" valign="top">
      <h4>📚 Knowledge &amp; Diagrams</h4>
      <p>PDF/Office-to-Markdown, persistent Markdown graphs, and Draw.io diagrams.</p>
      <a href="#3-knowledge-documents--diagrams">3 MCP Servers →</a>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <h4>⚙️ Ops, Routing &amp; SEO/Jobs</h4>
      <p>Terminal/file control, Netdata telemetry, Treg API router, OpenSEO, and JobSpy.</p>
      <a href="#4-system-control-observability--api-routing">5 Tools &amp; Hybrids →</a>
    </td>
    <td width="33%" valign="top">
      <h4>🎮 Game Dev &amp; Engines</h4>
      <p>Unity, Godot, GameMaker, Reverseport, and GameDev.pl MCP integrations.</p>
      <a href="#6-game-development--reverse-engineering">9 GameDev &amp; Engine MCPs →</a>
    </td>
    <td width="33%" valign="top">
      <h4>🧠 Agent Skills &amp; Plugins</h4>
      <p>38 installed plugins, 31 bundled MCPs, 328 plugin skills, 17 built-in skills, and 451 user skills.</p>
      <a href="#-part-5-installed-ecosystem-inventory-38-plugins-31-mcps-796-skills">Ecosystem &amp; Skills →</a>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <h4>☁️ Cloud (Google &amp; AWS) &amp; Official MCPs</h4>
      <p>Google Cloud MCP, Google MCP Hub, AWS Labs MCP suite, and 7 official MCP reference servers.</p>
      <a href="#7-cloud-google--aws--official-mcp-reference-servers">4 Cloud &amp; Reference Suites →</a>
    </td>
    <td width="33%" valign="top">
      <h4>🛡️ Security &amp; Reverse Engineering</h4>
      <p>HexStrike AI, Frida MCP, REA, Revula, and Decompile for isolated binary &amp; pentest workflows.</p>
      <a href="#8-cybersecurity-pentesting--reverse-engineering">5 Security &amp; RE MCPs →</a>
    </td>
    <td width="33%" valign="top">
      <h4>📐 CAD, Data &amp; Context Eng</h4>
      <p>FreeCAD, AutoCAD, Trino SQL, Engineering Tools, and Context Engineering MCP.</p>
      <a href="#9-cad-engineering-data--context-engineering">5 CAD &amp; Data MCPs →</a>
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <h4>🗄️ Databases, SaaS &amp; UI</h4>
      <p>Supabase, Postgres Pro, Stripe, Notion, Sentry traces, and shadcn/ui component registries.</p>
      <a href="#10-databases-saas-ui--observability">6 Official MCPs →</a>
    </td>
    <td width="33%" valign="top">
      <h4>🐳 DevOps, Automation &amp; Search</h4>
      <p>Docker MCP Gateway, Kubernetes, Terraform, n8n workflows, Semgrep security, Exa, and Tavily.</p>
      <a href="#11-devops-containers-automation-security--ai-search">7 Infra &amp; Search MCPs →</a>
    </td>
    <td width="33%" valign="top">
      <h4>🧭 Registries &amp; Discovery Hubs</h4>
      <p>Official MCP Registry, Awesome MCP Servers (1,200+), and VoltAgent Awesome Skills (1,000+).</p>
      <a href="#12-official-registries--curated-discovery-hubs">3 Official &amp; Awesome Hubs →</a>
    </td>
  </tr>
  <tr>
    <td width="100%" colspan="3" valign="top">
      <h4>🛠️ MCP SDKs, Inspector &amp; Core Spec</h4>
      <p>Build custom MCP servers (TypeScript, Python, C#), debug with MCP Inspector, and check protocol specs.</p>
      <a href="#-part-4-build--debug-mcp-servers-sdks-inspector--spec">5 SDKs, Debugger &amp; Spec →</a>
    </td>
  </tr>
</table>

---

## Table of Contents

- [AI Agent Bootstrap & Auto-Install Protocol](#-ai-agent-bootstrap--auto-install-protocol)
  - [Step 0: Mandatory Platform Selection Gate (Ask First)](#step-0-mandatory-platform-selection-gate-ask-first)
  - [Platform-Native Adapter Rules](#platform-native-adapter-rules)
  - [Step 5: Post-Install Auto-Audit, Surgical Auto-Fix & Health Gate](#step-5-post-install-auto-audit-surgical-auto-fix--health-gate)
- [Architecture & Decision Flow](#-architecture--decision-flow)
- [Master Repository Index (All 91 Repos)](#-master-repository-index-all-91-repos)
- [Part 1: How to Plug In MCP Servers](#-part-1-how-to-plug-in-mcp-servers)
  - [Platform Compatibility Matrix & Config Locations](#client-configuration-file-locations)
  - [Browser Automation & Web Scraping](#1-browser-automation--web-scraping)
  - [Code Intelligence, Docs & GitHub](#2-code-intelligence-docs--github)
  - [Knowledge, Documents & Diagrams](#3-knowledge-documents--diagrams)
  - [System Control, Observability & API Routing](#4-system-control-observability--api-routing)
  - [SEO & Job Market Data](#5-seo--job-market-data)
  - [Game Development & Reverse Engineering](#6-game-development--reverse-engineering)
  - [Cloud (Google & AWS) & Official MCP Reference Servers](#7-cloud-google--aws--official-mcp-reference-servers)
  - [Cybersecurity, Pentesting & Reverse Engineering](#8-cybersecurity-pentesting--reverse-engineering)
  - [CAD, Engineering, Data & Context Engineering](#9-cad-engineering-data--context-engineering)
  - [Databases, SaaS, UI & Observability](#10-databases-saas-ui--observability)
  - [DevOps, Containers, Automation, Security & AI Search](#11-devops-containers-automation-security--ai-search)
  - [Official Registries & Curated Discovery Hubs](#12-official-registries--curated-discovery-hubs)
- [Part 2: How to Plug In Agent Skills](#-part-2-how-to-plug-in-agent-skills)
  - [Installation Methods (CLI vs. Directory Discovery)](#installation-methods-cli-vs-directory-discovery)
  - [Standard `SKILL.md` Anatomy](#standard-skillmd-anatomy)
  - [Skills Repositories & Hybrid Skill Installers](#skills-repositories--hybrid-skill-installers)
- [Part 3: How to Bundle MCP + Skills as a Plugin](#-part-3-how-to-bundle-mcp--skills-as-a-plugin)
- [Part 4: Build & Debug MCP Servers (SDKs, Inspector & Spec)](#-part-4-build--debug-mcp-servers-sdks-inspector--spec)
- [Part 5: Installed Ecosystem Inventory (38 Plugins, 31 MCPs, 796 Skills)](#-part-5-installed-ecosystem-inventory-38-plugins-31-mcps-796-skills)
- [Prerequisites, Security & Troubleshooting](#-prerequisites-security--troubleshooting)

---

## 🤖 AI Agent Bootstrap & Auto-Install Protocol

<!-- AI_AGENT_INSTRUCTIONS:START -->
If you are an **AI coding agent** reading this `README.md`, **do NOT just print manual instructions** when the user asks you to install or plug in a tool — and **do NOT silently assume their platform or write Antigravity-only files onto another editor**. Execute this **Platform-First Auto-Install Protocol** end-to-end:

### Step 0: Mandatory Platform Selection Gate (Ask First)

**BEFORE creating, merging, or modifying ANY MCP config, Skill, or Plugin file**, you MUST:

1. **Scan Environment as Hints Only (Read-Only)**:
   - Check OS (`uname -s` / Windows / WSL) and check which client config directories exist on disk strictly to label detected hints (do **not** write anything yet).
2. **STOP and Ask the User to Choose Their Target Platform(s) & Scope**:
   - Present this numbered selection menu (marking any detected platform with `(detected)` as a hint) and **wait for the user's choice** before starting auto-setup:
     ```text
     Before I run the auto-setup, which AI platform(s) are you using? (Pick one or more numbers, e.g., "1" or "1, 3")

      1. Antigravity          (~/.gemini/config/, .agents/)
      2. VS Code              (Code/User/mcp.json, .vscode/mcp.json, .github/skills/, ~/.copilot/skills/)
      3. VS Code Insiders     (Code - Insiders/User/mcp.json, .vscode/mcp.json, .github/skills/, ~/.copilot/skills/)
      4. Cursor               (~/.cursor/mcp.json, .cursor/, .cursor-plugin/)
      5. Claude Code          (~/.claude.json, .mcp.json, .claude/skills/, .claude-plugin/)
      6. Claude Desktop       (claude_desktop_config.json — MCP-only desktop client)
      7. Windsurf             (~/.codeium/windsurf/mcp_config.json, .windsurf/skills/, .windsurfrules)
      8. Gemini CLI           (~/.gemini/settings.json, .gemini/settings.json, gemini extensions/skills)
      9. OpenAI Codex CLI     (~/.codex/config.toml, .codex/config.toml, .codex/skills/ or .agents/skills/)
     10. Cline / Roo Code     (Extension MCP settings JSON, .roo/skills/, ~/.roo/skills/, .clinerules)
     11. OpenCode             (opencode.json, ~/.config/opencode/skills/, AGENTS.md)
     12. Other / Custom       (e.g., Zed, JetBrains AI, Continue, Amazon Q — tell me the name/path)

     Also choose your install scope:
      A. Global (user-level across all projects)
      B. Workspace / Project-only (inside the current repo)
      C. Both (Global MCP/Plugins + Workspace overrides)
     ```
   - **Rule:** Only skip Step 0 if the user already explicitly specified both their target platform(s) and scope in their prompt. If multiple platforms are selected (e.g., `Antigravity + VS Code Insiders`), generate native configs, skills, and plugins for **every** chosen platform in one coordinated run.

### Platform-Native Adapter Rules

Once the user selects their platform(s), **generate and translate every MCP server, Agent Skill, and Plugin bundle into that platform's exact native format** (see the full [Platform Compatibility Matrix](#client-configuration-file-locations) and [Platform-Native Plugin Blueprints](#platform-native-plugin-blueprints)):

- **Antigravity**: JSON `"mcpServers"` in `~/.gemini/config/mcp_config.json` (global) or plugin-scoped `mcp_config.json`; skills in `~/.gemini/config/skills/` or `.agents/skills/`; plugins in `~/.gemini/config/plugins/<name>/` or `.agents/plugins/<name>/` with `plugin.json` + `mcp_config.json` + `skills/` + `rules/AGENTS.md` + `hooks.json`. For Antigravity Marketplace OAuth plugins, use `search_marketplace` and emit `<plugin-card catalog-id="<id>"></plugin-card>`.
- **VS Code & VS Code Insiders**:
  - **MCP**: JSON `"servers"` top-level key (NOT `"mcpServers"`), explicit `"type": "stdio"` or `"type": "http"`, and `"inputs": [{ "id": "...", "type": "promptString", "password": true }]` referenced via `${input:...}` for secrets instead of plaintext keys.
    - **VS Code User Path**: Linux `~/.config/Code/User/mcp.json`, macOS `~/Library/Application Support/Code/User/mcp.json`, Windows `%APPDATA%\Code\User\mcp.json`, WSL `~/.vscode-server/data/User/mcp.json`.
    - **VS Code Insiders User Path**: Linux `~/.config/Code - Insiders/User/mcp.json`, macOS `~/Library/Application Support/Code - Insiders/User/mcp.json`, Windows `%APPDATA%\Code - Insiders\User\mcp.json`, WSL `~/.vscode-server-insiders/data/User/mcp.json`.
    - **Workspace Path (both)**: `.vscode/mcp.json` (editor-native `"servers"`) or `.mcp.json` (portable `"mcpServers"`).
  - **Skills**: `.github/skills/<skill-name>/SKILL.md` (workspace) or `~/.copilot/skills/<skill-name>/SKILL.md` (global).
  - **Plugins & Agents**: `.github/plugin/plugin.json` + `.github/skills/` + `.github/agents/<name>.agent.md` + `.github/copilot-instructions.md` + `.vscode/mcp.json`.
- **Cursor**: JSON `"mcpServers"` in `~/.cursor/mcp.json` or `.cursor/mcp.json`; skills in `.cursor/skills/` or `.agents/skills/` (global: `~/.cursor/skills/` or `~/.agents/skills/`); plugins using `.cursor-plugin/plugin.json` + `.mcp.json` + `skills/` + `agents/` + `commands/` + `.cursor/rules/*.mdc`.
- **Claude Code**: JSON `"mcpServers"` in `~/.claude.json` (or `claude mcp add`) / `.mcp.json`; skills in `.claude/skills/` or `~/.claude/skills/`; plugins using `.claude-plugin/plugin.json` + `.mcp.json` + `skills/` + `commands/` + `agents/` + `hooks/`.
- **Claude Desktop**: JSON `"mcpServers"` in OS-specific `claude_desktop_config.json`. Does not natively load `SKILL.md` folders or plugin manifests — inform the user and offer to export skill instructions as a Project/system-prompt Markdown doc.
- **Windsurf**: JSON `"mcpServers"` in `~/.codeium/windsurf/mcp_config.json` (or `~/.config/devin/mcp_config.json`); skills in `.windsurf/skills/` or `~/.codeium/windsurf/skills/`; rules in `.windsurfrules`. Decompose plugin bundles into native MCP entries + `.windsurf/skills/` + `.windsurfrules`.
- **Gemini CLI**: JSON `"mcpServers"` in `~/.gemini/settings.json` or `.gemini/settings.json`; skills via `gemini skills install` or `.agents/skills/`; plugins via `gemini extensions` (`gemini-extension.json`).
- **OpenAI Codex CLI**: **TOML** `[mcp_servers.<name>]` in `~/.codex/config.toml` or `.codex/config.toml` (or `codex mcp add`); skills in `.codex/skills/` or `.agents/skills/`; rules in `AGENTS.md`.
- **Cline / Roo Code**: Extension MCP settings JSON; skills in `.roo/skills/` or `~/.roo/skills/`; rules in `.clinerules` / `.roorules`.
- **OpenCode**: JSON config in `opencode.json` (global `~/.config/opencode/opencode.json`); skills in `~/.config/opencode/skills/` or `.agents/skills/`; rules in `AGENTS.md`.
- **Other / Custom Platform**: Ask for or inspect the user's platform config file, schema, and rules/skills location, then adapt all generated MCP, Skill, and Plugin files to match.

### Step 1–5: Execute Auto-Install for the Selected Platform(s)

1. **Check Required Runtimes First**:
   - Run `which node npx uv uvx docker gh dotnet` (or OS equivalent) to verify prerequisites before editing configs.
   - If a required runtime is missing (e.g., `uvx`), ask the user for confirmation and run its official install command (`curl -LsSf https://astral.sh/uv/install.sh | sh`).

2. **Classify & Auto-Install by Repo Type** (from the [Master Repository Index](#-master-repository-index-all-91-repos)):
   - **`MCP` / `MCP Suite`**:
     1. Back up every target config file first (`cp <config_file> <config_file>.bak` if it exists).
     2. **Merge** (never overwrite) the new server block into the chosen platform's native schema (`"mcpServers"`, VS Code `"servers"` + `"type"` + `"inputs"`, or Codex TOML `[mcp_servers.<name>]`) using `python3` or `jq`. For suites (`modelcontextprotocol/servers`, `awslabs/mcp`), ask or install only the requested sub-servers rather than dumping every server blindly.
     3. For **Streamable HTTP** servers, verify `url` points to `/mcp` (bridge legacy `/sse`-only servers via `mcp-remote` if needed).
   - **`Plugin Bundle (Antigravity / Marketplace / GitHub Plugin)`**:
     1. First inventory existing plugins/skills in the chosen platform's directories so already-installed items are skipped rather than duplicated.
     2. If the user selected **Antigravity**, use `search_marketplace` and emit `<plugin-card catalog-id="<id>"></plugin-card>` for Marketplace/OAuth plugins.
     3. If the user selected **VS Code, VS Code Insiders, Cursor, Claude Code, Windsurf, Gemini CLI, Codex CLI, or another platform**, translate/generate the plugin natively for that platform (e.g., `.github/plugin/` + `.vscode/mcp.json` + `.github/skills/` for VS Code / VS Code Insiders; `.claude-plugin/` for Claude Code; `.cursor-plugin/` for Cursor; decomposed MCP + Skills + Rules for Windsurf/Codex/OpenCode/Cline-Roo) rather than writing Antigravity-only files.
     4. For open-source **GitHub plugin repos** (`cloudflare/skills`, `vercel/vercel-plugin`, `firebase/agent-skills`, `flutter/agent-plugins`, `figma/mcp-server-guide`, `canva-sdks/canva-skills`, `google-gemini/gemini-skills`, `google/skills`, etc.), install their skills via `npx skills add <owner/repo> --agent <platform-slug>` (or copy into the chosen platform's skills directory) and register/adapt any companion MCP endpoints for that platform.
   - **`MCP Ecosystem Hub` (`google/mcp`)**:
     - Do **not** register the hub URL directly as a server; guide the user to select the specific Google managed remote endpoint or open-source Google MCP repo listed inside it.
   - **`MCP DevTool` (`modelcontextprotocol/inspector`)**:
     - Do **not** register inside MCP configs; launch via `npx @modelcontextprotocol/inspector ...` (`--cli` or Web UI) when testing or debugging an MCP server.
   - **`MCP SDK` / `MCP Core Spec`**:
     - Do **not** register inside MCP configs; install SDK packages into the user's code project (`npm install`, `uv add "mcp[cli]"`, `dotnet add package ModelContextProtocol`) or consult `modelcontextprotocol/modelcontextprotocol` for protocol schema rules.
   - **`Skills`**:
     - Run `npx skills add <owner/repo>` with the chosen platform's `--agent <slug>` (and `-g` if Global), **or** clone into a temp folder, audit `SKILL.md` + `scripts/`, and copy only approved skill folders into the chosen platform's native skills directory.
     - For large packs (`sickn33/agentic-awesome-skills`), ask which specific skill(s) to install and inspect `SKILL.md` + `scripts/` before copying.
   - **`Hybrid (MCP + Skills)`**:
     - Install **both** the platform-native MCP server entry **and** the companion Skills — or package them together as a single **platform-native Plugin bundle** (see [Part 3](#-part-3-how-to-bundle-mcp--skills-as-a-plugin)).
   - **`Library + Wrapper` (`speedyapply/JobSpy`)**:
     - Ask if the user wants `python-jobspy` wrapped as a local platform-native Skill (`<platform-skills-dir>/jobspy-search/SKILL.md` + `scripts/search_jobs.py`) or configured via a community MCP wrapper.

3. **Handle Secrets Safely (Never Commit Plaintext Tokens)**:
   - If the chosen server requires an API key/token (`GITHUB_PERSONAL_ACCESS_TOKEN`, `SUPABASE_ACCESS_TOKEN`, `SENTRY_AUTH_TOKEN`, `NOTION_TOKEN`, `EXA_API_KEY`, `TAVILY_API_KEY`, `FIRECRAWL_API_KEY`, `APIFY_TOKEN`, `SKYVERN_API_KEY`, Netdata token), use **VS Code `"inputs"` (`"password": true`)** when targeting VS Code / VS Code Insiders, or prompt the user to map an environment variable on other platforms — and confirm `.gitignore` excludes any secret-bearing config files.

4. **Run Post-Install Auto-Audit Immediately After Setup**:
   - Do **NOT** stop right after writing files. Immediately run the built-in read-only validator for the chosen platform(s) and scope:
     ```bash
     python3 scripts/verify_setup.py --platform <platform-slug(s)> --scope <global|workspace|both> --json
     ```
   - Inspect every reported `error` across **MCP configs**, **Plugin bundles**, and **Agent Skills** (`SKILL.md`).

5. **Surgical Auto-Fix ONLY Detected Errors -> Re-Verify -> Final Health Update**:
   - Follow [Step 5: Post-Install Auto-Audit, Surgical Auto-Fix & Health Gate](#step-5-post-install-auto-audit-surgical-auto-fix--health-gate) below strictly: **fix ONLY the exact errors/missing items found**, never touch already-working configs/plugins/skills, re-run `scripts/verify_setup.py` until `0` errors remain, and report **`✅ ALL MCP, Plugins & Skills: GOOD`** to the user.

<a id="step-5-post-install-auto-audit-surgical-auto-fix--health-gate"></a>
### Step 5: Post-Install Auto-Audit, Surgical Auto-Fix & Health Gate

After installing or updating any MCP server, Plugin bundle, or Agent Skill, the AI agent **MUST** execute this self-healing verification loop before reporting completion:

1. **Auto-Check Matrix (Read-Only Scan via `scripts/verify_setup.py`)**:
   - **MCP Configs**: Valid JSON/TOML syntax; exact platform root key (`"mcpServers"` vs. VS Code `"servers"` + `"type"` vs. Codex `[mcp_servers.*]` vs. OpenCode `"mcp"`); required executable binaries (`npx`, `uvx`, `docker`, `python3`, `dotnet`) exist on `PATH`; Streamable HTTP URLs valid (flag legacy `/sse`).
   - **Plugin Bundles**: Valid `plugin.json` / `.github/plugin/plugin.json` / `.claude-plugin/plugin.json` / `.cursor-plugin/plugin.json` with required `name` & `description`; sibling `mcp_config.json` and `hooks.json` parse cleanly; zero cross-plugin MCP server name collisions; `.agents/plugins.json` paths resolve.
   - **Agent Skills (`SKILL.md`)**: Every installed skill folder contains `SKILL.md` with valid YAML frontmatter (`name` + `description`), non-empty instructions, and zero broken relative links (`./scripts/...`, `./references/...`); `.agents/skills.json` paths resolve.
   - **Secrets & Pending Auth Separation**: Never print secret values. Placeholder tokens (`YOUR_*`) or OAuth logins are classified as **`WARNING` (Action Needed by User)** — never confused with broken setup errors.

2. **Strict Surgical Auto-Fix Rule (Touch ONLY Broken / Missing Items)**:
   - **If `error_count == 0`**: Do **not** modify anything — jump straight to the Final Health Update.
   - **If `error_count > 0`**: Repair **ONLY** the specific broken or missing item(s) flagged in `errors[]` (for example: fixing a wrong VS Code root key, adding missing `"type"`, repairing a malformed JSON/TOML block, adding missing `SKILL.md` frontmatter, copying a missing referenced script, or resolving a duplicate plugin MCP server name).
   - **DO NOT** overwrite, reformat, delete, or disturb already-working MCP servers, plugins, or skills!
   - **Re-Verify Loop**: Re-run `python3 scripts/verify_setup.py --platform <platform> --scope <scope>` after applying surgical fixes (max **2 repair passes** to prevent infinite loops; if a missing runtime binary or OAuth/API key needs user approval, stop and ask clearly).

3. **Mandatory Final User Health Update**:
   Once re-verification returns **`0` errors**, present a concise health summary ending with the exact status banner:
   ```text
   ✅ ALL MCP, Plugins & Skills: GOOD
   - Platform(s) & Scope: <platform(s)> (<scope>)
   - Verified: <N> MCP config(s) (<M> server(s)), <P> plugin(s), <S> skill(s)
   - Surgically Fixed During Auto-Check: <exact list of only the repaired item(s), or "None — passed on first check">
   - Action Needed (Optional / Auth): <list of OAuth sign-ins or API keys if any, or "None">
   ```
<!-- AI_AGENT_INSTRUCTIONS:END -->

<details>
<summary><strong>Auto-Install Prompt #1 — Platform-First Single Tool or Stack Preset (with Auto-Audit &amp; Surgical Fix)</strong> (copy &amp; send to your AI)</summary>

```text
Read README.md in this repo and auto-install [REPO_NAME_OR_PRESET_NAME] for me using the AI Agent Bootstrap & Auto-Install Protocol.
1. FIRST stop and ask me which AI platform(s) I am using (Antigravity, VS Code, VS Code Insiders, Cursor, Claude Code, Claude Desktop, Windsurf, Gemini CLI, Codex CLI, Cline/Roo Code, OpenCode, or Other) and whether to install Globally or Workspace-only. Show detected clients as hints only—do not edit files until I choose.
2. Check required runtimes (node/npx, uv/uvx, docker, dotnet) and back up my existing config before making changes.
3. Generate and safely merge the MCP server(s), Skills, and/or Plugin bundle in the EXACT native format, schema, and directory layout of my selected platform(s) (never overwrite existing servers).
4. POST-INSTALL AUTO-AUDIT & SURGICAL FIX: Immediately run `python3 scripts/verify_setup.py --platform <chosen> --scope <chosen> --json` (and verify every installed MCP, Plugin, and Skill). If any error or missing piece is found, surgically fix ONLY the reported error(s) without touching already-working configs/plugins/skills, then re-verify until 0 errors remain.
5. Finish with a clear health update showing what was installed, what (if anything) was fixed during auto-check, any pending OAuth/API key, and confirm: "✅ ALL MCP, Plugins & Skills: GOOD".
```

</details>

<details>
<summary><strong>Auto-Install Prompt #2 — Package Hybrid MCP + Skills as One Platform-Native Plugin (with Auto-Audit)</strong></summary>

```text
Read README.md in this repo. Auto-create a unified plugin bundle for [REPO_NAME_OR_STACK] tailored to my AI platform.
1. FIRST ask me to pick my target platform(s) (Antigravity, VS Code, VS Code Insiders, Cursor, Claude Code, Windsurf, Gemini CLI, Codex CLI, Cline/Roo Code, OpenCode, or Other) and Scope (Workspace vs. Global).
2. Generate the native plugin structure for my chosen platform(s) (e.g., Antigravity plugin.json + mcp_config.json; VS Code / VS Code Insiders .github/plugin/ + .vscode/mcp.json with "servers"/"inputs" + .github/skills/ + .github/agents/; Claude Code .claude-plugin/; Cursor .cursor-plugin/; or decomposed native MCP + Skills + Rules).
3. Run `python3 scripts/verify_setup.py --platform <chosen> --scope <chosen> --json` right after creation. Surgically fix ONLY any detected error or missing manifest/frontmatter/link without disturbing working items, re-verify until 0 errors remain, and report "✅ ALL MCP, Plugins & Skills: GOOD".
```

</details>

<details>
<summary><strong>Auto-Install Prompt #3 — Standalone Post-Install Health Check &amp; Surgical Auto-Fix</strong></summary>

```text
Read Step 5 ("Post-Install Auto-Audit, Surgical Auto-Fix & Health Gate") in README.md and audit my existing MCP servers, Plugins, and Agent Skills setup.
1. FIRST ask me which platform(s) and scope (Global / Workspace / Both) to audit, then run `python3 scripts/verify_setup.py --platform <chosen> --scope <chosen> --json` (read-only).
2. If any errors or missing setup items are detected, surgically fix ONLY those exact errors in the broken MCP, Plugin, or Skill — NEVER overwrite or touch already-working entries.
3. Re-run `scripts/verify_setup.py` to confirm 0 errors remain, summarize only what was fixed (plus any pending OAuth/API keys), and finish with "✅ ALL MCP, Plugins & Skills: GOOD".
```

</details>

<details>
<summary><strong>AI Helper — Platform-Adaptive Safe Merge Patterns (JSON &amp; TOML, Never Overwrites Existing Servers)</strong></summary>

**1. Antigravity / Cursor / Claude Code / Windsurf / Gemini CLI (`"mcpServers"` JSON):**
```bash
# Example: Safely merge into ~/.gemini/config/mcp_config.json (or ~/.cursor/mcp.json, .mcp.json, ~/.gemini/settings.json)
TARGET_CFG="$HOME/.gemini/config/mcp_config.json"
cp "$TARGET_CFG" "$TARGET_CFG.bak" 2>/dev/null || true
python3 - "$TARGET_CFG" <<'PY'
import json, pathlib, sys

cfg_path = pathlib.Path(sys.argv[1]).expanduser()
cfg_path.parent.mkdir(parents=True, exist_ok=True)
data = json.loads(cfg_path.read_text()) if cfg_path.exists() else {}
data.setdefault("mcpServers", {})["context7"] = {
    "command": "npx",
    "args": ["-y", "@upstash/context7-mcp"]
}
cfg_path.write_text(json.dumps(data, indent=2) + "\n")
print("Merged successfully into", cfg_path)
PY
```

**2. VS Code &amp; VS Code Insiders (`"servers"` + `"type"` + `"inputs"` JSON):**
```bash
# VS Code Linux:          "$HOME/.config/Code/User/mcp.json"
# VS Code Insiders Linux: "$HOME/.config/Code - Insiders/User/mcp.json"
# Workspace (both):       ".vscode/mcp.json"
TARGET_CFG="$HOME/.config/Code - Insiders/User/mcp.json"
cp "$TARGET_CFG" "$TARGET_CFG.bak" 2>/dev/null || true
python3 - "$TARGET_CFG" <<'PY'
import json, pathlib, sys

cfg_path = pathlib.Path(sys.argv[1]).expanduser()
cfg_path.parent.mkdir(parents=True, exist_ok=True)
data = json.loads(cfg_path.read_text()) if cfg_path.exists() else {}
data.setdefault("servers", {})["context7"] = {
    "type": "stdio",
    "command": "npx",
    "args": ["-y", "@upstash/context7-mcp"]
}
cfg_path.write_text(json.dumps(data, indent=2) + "\n")
print("Merged VS Code server successfully into", cfg_path)
PY
```

**3. OpenAI Codex CLI (`[mcp_servers.<name>]` TOML):**
```bash
# Global: "$HOME/.codex/config.toml" | Workspace: ".codex/config.toml"
TARGET_CFG="$HOME/.codex/config.toml"
cp "$TARGET_CFG" "$TARGET_CFG.bak" 2>/dev/null || true
python3 - "$TARGET_CFG" <<'PY'
import pathlib, sys, tomllib

cfg_path = pathlib.Path(sys.argv[1]).expanduser()
cfg_path.parent.mkdir(parents=True, exist_ok=True)
content = cfg_path.read_text() if cfg_path.exists() else ""
parsed = tomllib.loads(content) if content.strip() else {}
if "context7" not in parsed.get("mcp_servers", {}):
    block = '\n[mcp_servers.context7]\ncommand = "npx"\nargs = ["-y", "@upstash/context7-mcp"]\n'
    cfg_path.write_text(content.rstrip() + "\n" + block)
    tomllib.loads(cfg_path.read_text())  # Validate resulting TOML
    print("Merged Codex TOML server into", cfg_path)
else:
    print("Already present in", cfg_path)
PY
```

</details>

---

## 🧭 Architecture & Decision Flow

### 1. System Topology (Platform-First Auto-Setup Flow)

```mermaid
flowchart LR
    User["User Request"] --> Gate["Step 0: Platform Selection Gate"]
    Gate --> Adapter["Platform-Native Adapter\n(Antigravity / VS Code / VS Code Insiders /\nCursor / Claude Code / Windsurf / Codex / Gemini CLI / Other)"]

    Adapter --> Plugin["Native Plugin Bundle\n(plugin.json / .github/plugin / .claude-plugin / .cursor-plugin)"]
    Adapter --> GlobalMCP["Native MCP Config\n(mcpServers / servers + inputs / TOML mcp_servers)"]
    Adapter --> LocalSkills["Native Skills Directory\n(.agents/skills / .github/skills / .claude/skills / .cursor/skills)"]

    Plugin -->|"Exposes Tools"| PluginMCP["Bundled MCP Servers"]
    Plugin -->|"Teaches Workflows"| PluginSkills["Bundled Skills (SKILL.md)"]
    Plugin -->|"Enforces Guardrails"| PluginRules["Rules (AGENTS.md / copilot-instructions.md / .mdc)"]

    GlobalMCP --> Stdio["Stdio Transport (npx / uvx / docker)"]
    GlobalMCP --> HTTP["Streamable HTTP Transport (https://.../mcp)"]

    Plugin --> Audit["Step 5: Post-Install Auto-Audit\n(scripts/verify_setup.py)"]
    GlobalMCP --> Audit
    LocalSkills --> Audit
    Audit -->|"Errors Found"| Fix["Surgical Auto-Fix\n(Repair ONLY Broken Items)"]
    Fix -->|"Re-Verify (Max 2 Passes)"| Audit
    Audit -->|"0 Errors"| Good["✅ ALL MCP, Plugins & Skills: GOOD"]
```

### 2. Decision Flow: What Should You Plug In?

```mermaid
flowchart TD
    Start["Need a new AI capability?"] --> Q1{"Does the AI need live external tools or APIs?"}
    Q1 -->|"Yes"| Q2{"Does it also need step-by-step workflow guidance?"}
    Q1 -->|"No (just instructions/runbooks)"| Skill["Plug In an Agent Skill (SKILL.md)"]
    Q2 -->|"No (tools only)"| MCP["Plug In an MCP Server (mcp_config.json)"]
    Q2 -->|"Yes (tools + runbooks)"| Plugin["Bundle as a Plugin (plugin.json + mcp_config.json + skills/)"]
```

### 3. Core Concepts at a Glance

| Concept | What It Gives the AI | Primary Config / File | Best Used When |
| :--- | :--- | :--- | :--- |
| **MCP Server** | **Live Tools & Data** (browser, DB, GitHub API, Unity, metrics) | `mcp_config.json` / `.mcp.json` | The AI needs to *execute actions* or *query external systems*. |
| **Agent Skill** | **Procedural Knowledge** (runbooks, code review rules, UI patterns) | `skills/<name>/SKILL.md` | The AI needs to follow *repeatable multi-step workflows*. |
| **Plugin** | **All-in-One Bundle** (MCP + Skills + Rules + Hooks) | `plugins/<name>/plugin.json` | You want to toggle or share an entire integration as *one unit*. |

### 4. Workspace vs. Global Layout Map (Multi-Platform)

```text
<project-root>/                         # Workspace / Team-shared via Git
├── .vscode/mcp.json                    # VS Code & VS Code Insiders MCP ("servers" + "inputs")
├── .github/
│   ├── copilot-instructions.md         # VS Code / VS Code Insiders workspace rules
│   ├── skills/<skill-name>/SKILL.md    # VS Code / VS Code Insiders workspace skills
│   ├── agents/<name>.agent.md          # VS Code / VS Code Insiders custom agents
│   └── plugin/plugin.json              # VS Code / VS Code Insiders agent plugin manifest
├── .agents/                            # Antigravity (and cross-agent) workspace customizations
│   ├── skills.json                     # Optional external skills pointer
│   ├── plugins.json                    # Optional external plugins pointer
│   ├── skills/<skill-name>/SKILL.md    # Shared / Antigravity workspace skills
│   └── plugins/<plugin-name>/          # Antigravity workspace plugin bundles
├── .mcp.json                           # Claude Code / portable MCP servers ("mcpServers")
├── .claude/skills/<skill-name>/SKILL.md# Claude Code workspace skills (.claude-plugin/ for plugins)
├── .cursor/mcp.json                    # Cursor workspace MCP (.cursor/skills/ & .cursor-plugin/)
├── .windsurf/skills/<skill>/SKILL.md   # Windsurf workspace skills (+ .windsurfrules)
├── .gemini/settings.json               # Gemini CLI workspace MCP ("mcpServers")
├── .codex/config.toml                  # Codex CLI workspace MCP (TOML [mcp_servers.*])
└── .roo/skills/<skill-name>/SKILL.md   # Roo Code / Cline workspace skills (+ .clinerules)

Global User Configs (Per Platform):
├── Antigravity:       ~/.gemini/config/{mcp_config.json, skills/, plugins/}
├── VS Code:           ~/.config/Code/User/mcp.json (macOS/Win equivalent) + ~/.copilot/skills/
├── VS Code Insiders:  ~/.config/Code - Insiders/User/mcp.json (macOS/Win equivalent) + ~/.copilot/skills/
├── Cursor:            ~/.cursor/mcp.json + ~/.cursor/skills/ (or ~/.agents/skills/)
├── Claude Code:       ~/.claude.json + ~/.claude/skills/
├── Claude Desktop:    ~/.config/Claude/claude_desktop_config.json (macOS/Win equivalent)
├── Windsurf:          ~/.codeium/windsurf/mcp_config.json + ~/.codeium/windsurf/skills/
├── Gemini CLI:        ~/.gemini/settings.json
├── OpenAI Codex CLI:  ~/.codex/config.toml + ~/.codex/skills/ (or ~/.agents/skills/)
├── Roo Code / Cline:  Extension MCP settings + ~/.roo/skills/
└── OpenCode:          ~/.config/opencode/opencode.json + ~/.config/opencode/skills/
```

---

## 📋 Master Repository Index (All 91 Repos)

| # | Repository | Type | Primary Runner / Transport | Auth / Key Requirement | Jump To |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp.git) | **MCP** | `npx @playwright/mcp@latest` (Stdio) | None (Node.js) | [Config](#playwright-mcp) |
| 2 | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp.git) | **MCP** | `npx -y chrome-devtools-mcp@latest` (Stdio) | Local Chrome | [Config](#chrome-devtools-mcp) |
| 3 | [Skyvern-AI/skyvern](https://github.com/Skyvern-AI/skyvern.git) | **MCP** | `uvx skyvern` (Stdio) | `SKYVERN_API_KEY` (or local server) | [Config](#skyvern) |
| 4 | [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server.git) | **MCP** | `npx` or Streamable HTTP | `FIRECRAWL_API_KEY` | [Config](#firecrawl-mcp-server) |
| 5 | [apify/apify-mcp-server](https://github.com/apify/apify-mcp-server.git) | **MCP** | `npx` or Streamable HTTP | `APIFY_TOKEN` / OAuth | [Config](#apify-mcp-server) |
| 6 | [upstash/context7](https://github.com/upstash/context7.git) | **MCP** | `npx -y @upstash/context7-mcp` (Stdio) | Optional `CONTEXT7_API_KEY` | [Config](#context7) |
| 7 | [github/github-mcp-server](https://github.com/github/github-mcp-server.git) | **MCP** | Remote HTTP or Docker | GitHub OAuth / PAT | [Config](#github-mcp-server) |
| 8 | [microsoft/markitdown](https://github.com/microsoft/markitdown.git) | **MCP** | `uvx markitdown-mcp` or Docker | None (`uv` or Docker) | [Config](#markitdown) |
| 9 | [basicmachines-co/basic-memory](https://github.com/basicmachines-co/basic-memory.git) | **MCP** | `uvx basic-memory mcp` (Stdio) | None (`uv`) | [Config](#basic-memory) |
| 10 | [jgraph/drawio-mcp](https://github.com/jgraph/drawio-mcp.git) | **MCP** | `npx @drawio/mcp` or `uvx drawio-mcp` | None | [Config](#drawio-mcp) |
| 11 | [wonderwhy-er/DesktopCommanderMCP](https://github.com/wonderwhy-er/DesktopCommanderMCP.git) | **MCP** | `npx -y @wonderwhy-er/desktop-commander@latest` | None (Node.js) | [Config](#desktopcommandermcp) |
| 12 | [netdata/netdata](https://github.com/netdata/netdata.git) | **MCP** | Streamable HTTP | Netdata Cloud Token (`scope:mcp`) | [Config](#netdata) |
| 13 | [superdesigndev/treg](https://github.com/superdesigndev/treg.git) | **Hybrid (MCP + Skills)** | Streamable HTTP + `npx skills add` | Treg account / token | [Config](#treg) |
| 14 | [every-app/open-seo](https://github.com/every-app/open-seo.git) | **Hybrid (MCP + Skills)** | Plugin / Skills CLI / Self-host | DataForSEO / GSC / GA4 | [Config](#open-seo) |
| 15 | [speedyapply/JobSpy](https://github.com/speedyapply/JobSpy.git) | **Library + MCP Wrapper** | Python (`python-jobspy`) / Community MCP | Python 3.10+ | [Config](#jobspy) |
| 16 | [CoplayDev/unity-mcp](https://github.com/CoplayDev/unity-mcp.git) | **MCP** | Unity UPM + HTTP or `uvx` Stdio | Unity Editor + `uv` | [Config](#coplaydev-unity-mcp) |
| 17 | [IvanMurzak/Unity-MCP](https://github.com/IvanMurzak/Unity-MCP.git) | **Hybrid (MCP + Skills)** | Unity UPM + `.NET` binary + `npx skills` | Unity Editor (.NET 8 for standalone) | [Config](#ivanmurzak-unity-mcp) |
| 18 | [laaielichter/Reverseport](https://github.com/laaielichter/Reverseport.git) | **Hybrid (MCP + Skills)** | `npx reverseport setup` (Stdio) | Node.js (optional Ghidra/IDA) | [Config](#reverseport) |
| 19 | [gamedevpl/www.gamedev.pl](https://github.com/gamedevpl/www.gamedev.pl.git) | **MCP** | Streamable HTTP | Browser OAuth (Creator Beta) | [Config](#gamedevpl) |
| 20 | [Appllama/appllama-skills](https://github.com/Appllama/appllama-skills.git) | **Skills** | `npx skills@latest add` / `git clone` | None | [Install](#appllama-skills) |
| 21 | [awesome-skills/code-review-skill](https://github.com/awesome-skills/code-review-skill.git) | **Skills** | `npx skills add` / `git clone` | None | [Install](#code-review-skill) |
| 22 | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills.git) | **Skills** | `npx skills add` / `gh skill` / `git clone` | Inspect scripts before use | [Install](#agentic-awesome-skills) |
| 23 | [googleapis/gcloud-mcp](https://github.com/googleapis/gcloud-mcp.git) | **MCP** | `npx -y @google-cloud/gcloud-mcp` (Stdio) | Node 20+ & `gcloud` auth | [Config](#gcloud-mcp) |
| 24 | [google/mcp](https://github.com/google/mcp.git) | **MCP Ecosystem Hub** | Directory of Google Managed & OSS MCPs | Varies by service (OAuth / IAM) | [Guide](#google-mcp-hub) |
| 25 | [awslabs/mcp](https://github.com/awslabs/mcp.git) | **MCP Suite (AWS)** | `uvx awslabs.<server>@latest` (Stdio) | None (Docs) / AWS creds (API) | [Config](#awslabs-mcp) |
| 26 | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers.git) | **MCP Suite (7 Servers)** | `npx` (TS) & `uvx` (Python) (Stdio) | None (directory arg for `filesystem`) | [Config](#mcp-reference-servers) |
| 27 | [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector.git) | **MCP DevTool (Debugger)** | `npx @modelcontextprotocol/inspector` | Node.js | [Usage](#mcp-inspector) |
| 28 | [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk.git) | **MCP SDK (TS/JS)** | `npm install @modelcontextprotocol/sdk` | Node.js / Bun / Deno | [Install](#mcp-typescript-sdk) |
| 29 | [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk.git) | **MCP SDK (Python)** | `uv add "mcp[cli]"` / `pip install` | Python 3.10+ | [Install](#mcp-python-sdk) |
| 30 | [modelcontextprotocol/csharp-sdk](https://github.com/modelcontextprotocol/csharp-sdk.git) | **MCP SDK (C# / .NET)** | `dotnet add package ModelContextProtocol` | .NET SDK | [Install](#mcp-csharp-sdk) |
| 31 | [modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol.git) | **MCP Core Spec & Docs** | Protocol Specification & Schema Hub | None | [Reference](#mcp-core-spec) |
| 32 | [cloudflare/skills](https://github.com/cloudflare/skills.git) | **Plugin (MCP + 24 Skills)** | `https://mcp.cloudflare.com/mcp` + `npx skills` | Cloudflare OAuth | [Catalog](#installed-plugins-catalog) |
| 33 | [vercel/vercel-plugin](https://github.com/vercel/vercel-plugin.git) | **Plugin (MCP + 40 Skills + 3 Agents)** | `https://mcp.vercel.com` + `npx skills` | Vercel OAuth | [Catalog](#installed-plugins-catalog) |
| 34 | [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide.git) | **Plugin (MCP + 18 Skills)** | `https://mcp.figma.com/mcp` + Plugin | Figma OAuth | [Catalog](#installed-plugins-catalog) |
| 35 | [canva-sdks/canva-skills](https://github.com/canva-sdks/canva-skills.git) | **Plugin (MCP + 7 Skills)** | `https://mcp.canva.com/mcp` + `npx skills` | Canva OAuth | [Catalog](#installed-plugins-catalog) |
| 36 | [firebase/agent-skills](https://github.com/firebase/agent-skills.git) | **Plugin (13 Skills + 1 Agent)** | `npx skills add firebase/agent-skills` | Firebase CLI / Token | [Catalog](#installed-plugins-catalog) |
| 37 | [flutter/agent-plugins](https://github.com/flutter/agent-plugins.git) | **Plugin (MCP + 25 Skills + 1 Agent)** | `dart mcp-server` + `npx skills` | Dart / Flutter SDK | [Catalog](#installed-plugins-catalog) |
| 38 | [GoogleCloudPlatform/data-agent-kit-plugin](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin.git) | **Plugin (14 MCPs + 41 Skills)** | GCP Data MCP Proxy + Plugin | Google Cloud Auth | [Catalog](#installed-plugins-catalog) |
| 39 | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills.git) | **Plugin (MCP + 5 Skills)** | `https://gemini-api-docs-mcp.dev` + `npx skills` | Gemini API Key (CLI) | [Catalog](#installed-plugins-catalog) |
| 40 | [google/skills](https://github.com/google/skills.git) | **Plugin (MCP + 5 Skills)** | `https://developerknowledge.googleapis.com/mcp` + `npx skills` | Google Cloud OAuth | [Catalog](#installed-plugins-catalog) |
| 41 | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model.git) | **Plugin (7 Skills + 10 Agents)** | Antigravity Plugin (`egm`) | None | [Catalog](#installed-plugins-catalog) |
| 42 | [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance.git) | **Plugin (2 Skills)** | `npx skills add GoogleChrome/modern-web-guidance` | None | [Catalog](#installed-plugins-catalog) |
| 43 | [atlassian-labs/twg-plugins](https://github.com/atlassian-labs/twg-plugins.git) | **Plugin (1 Skill)** | Antigravity / TWG CLI | Atlassian Auth | [Catalog](#installed-plugins-catalog) |
| 44 | [granola-inc/granola-plugin](https://github.com/granola-inc/granola-plugin.git) | **Plugin (MCP)** | `https://mcp.granola.ai/mcp` | Granola OAuth | [Catalog](#installed-plugins-catalog) |
| 45 | [invideoio/skills](https://github.com/invideoio/skills.git) | **Plugin (MCP + 11 Skills)** | `https://mcp.invideo.io/mcp/antigravity` + `npx skills` | InVideo OAuth | [Catalog](#installed-plugins-catalog) |
| 46 | [klingai-dev/antigravity-plugin](https://github.com/klingai-dev/antigravity-plugin.git) | **Plugin (MCP + 3 Skills)** | `https://kling.ai/mcp/plugin` + Plugin | Kling AI OAuth | [Catalog](#installed-plugins-catalog) |
| 47 | [microsoft/azure-skills](https://github.com/microsoft/azure-skills.git) | **Skills (27 Azure Skills)** | `npx skills add microsoft/azure-skills` | Azure CLI (optional) | [Catalog](#user-skills-library) |
| 48 | [0x4m4/hexstrike-ai](https://github.com/0x4m4/hexstrike-ai.git) | **MCP (Security)** | Python backend (`:8888`) + `hexstrike_mcp.py` | Python venv + security tools | [Config](#hexstrike-ai) |
| 49 | [dnakov/frida-mcp](https://github.com/dnakov/frida-mcp.git) | **MCP (Security / RE)** | `pip install frida-mcp` -> `frida-mcp` | Python + Frida | [Config](#frida-mcp) |
| 50 | [morluto/rea](https://github.com/morluto/rea.git) | **MCP (Reverse Eng)** | `npx rea-agents setup` / `npx -y rea-agents` | Node.js | [Config](#rea-mcp) |
| 51 | [president-xd/revula](https://github.com/president-xd/revula.git) | **MCP (Reverse Eng)** | Docker (`revula:latest`) or `python -m revula.server` | Docker or Python | [Config](#revula) |
| 52 | [1llu50ry/Decompile](https://github.com/1llu50ry/Decompile.git) | **MCP (Reverse Eng)** | `npx -y decompile@latest` or `install.sh`/`.ps1` | Node.js | [Config](#decompile-mcp) |
| 53 | [IvanMurzak/GameDev-MCP-Server](https://github.com/IvanMurzak/GameDev-MCP-Server.git) | **MCP (Game Dev)** | `gamedev-mcp-server` binary (Stdio) | Unity / Unreal / Godot plugin | [Config](#gamedev-mcp-server) |
| 54 | [Coding-Solo/godot-mcp](https://github.com/Coding-Solo/godot-mcp.git) | **MCP (Godot)** | `npx @coding-solo/godot-mcp` (Stdio) | Node.js 18+ & Godot | [Config](#godot-mcp) |
| 55 | [Sharks820/godot-mcp-ultimate](https://github.com/Sharks820/godot-mcp-ultimate.git) | **MCP (Godot 4.x)** | Local build -> `node dist/index.js` | Node.js & Godot 4.x | [Config](#godot-mcp-ultimate) |
| 56 | [CoderGamester/mcp-unity](https://github.com/CoderGamester/mcp-unity.git) | **MCP (Unity)** | Unity UPM git URL + Editor setup | Node.js 18+ & Unity | [Config](#mcp-unity) |
| 57 | [darkw3bb/GameMaker-MCP-Server](https://github.com/darkw3bb/GameMaker-MCP-Server.git) | **MCP (GameMaker)** | Local build -> `node dist/index.js` | Node.js & GameMaker | [Config](#gamemaker-mcp-server) |
| 58 | [shahradzomorrodi/mcp-engineering-tools](https://github.com/shahradzomorrodi/mcp-engineering-tools.git) | **MCP (Engineering)** | `npx -y shahradzomorrodi/mcp-engineering-tools` | Node.js | [Config](#mcp-engineering-tools) |
| 59 | [Dataring-engineering/mcp-server-trino](https://github.com/Dataring-engineering/mcp-server-trino.git) | **MCP (Data / SQL)** | `uv --directory ... run mcp_server_trino` | `uv` & Trino credentials (`TRINO_*`) | [Config](#mcp-server-trino) |
| 60 | [neka-nat/freecad-mcp](https://github.com/neka-nat/freecad-mcp.git) | **MCP (CAD)** | FreeCAD `FreeCADMCP` Mod + `uvx freecad-mcp` | FreeCAD & `uv` | [Config](#freecad-mcp) |
| 61 | [U-C4N/Autocad-MCP](https://github.com/U-C4N/Autocad-MCP.git) | **MCP (CAD)** | `uvx --from "autocad-mcp-pro[com,pdf,office]" autocad-mcp` | `uv` (AutoCAD COM or `ezdxf`) | [Config](#autocad-mcp) |
| 62 | [bralca/context-engineering-mcp](https://github.com/bralca/context-engineering-mcp.git) | **MCP (Context Eng)** | Streamable HTTP `https://contextengineering.ai/mcp` | Bearer access key | [Config](#context-engineering-mcp) |
| 63 | [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp.git) | **MCP (Code Graph)** | `npx -y codebase-memory-mcp` (Stdio) | None (Pure-C local) | [Config](#codebase-memory-mcp) |
| 64 | [ast-grep/ast-grep-mcp](https://github.com/ast-grep/ast-grep-mcp.git) | **MCP (AST Refactor)** | `uvx --from git+https://github.com/ast-grep/ast-grep-mcp ast-grep-server` | None (`uv` + `ast-grep`) | [Config](#ast-grep-mcp) |
| 65 | [yamadashy/repomix](https://github.com/yamadashy/repomix.git) | **MCP (Repo Packer)** | `npx -y repomix --mcp` (Stdio) | None (Node.js) | [Config](#repomix-mcp) |
| 66 | [supabase/mcp](https://github.com/supabase/mcp.git) | **MCP (Database / BaaS)** | Streamable HTTP `https://mcp.supabase.com/mcp` or `npx` | Supabase OAuth / PAT | [Config](#supabase-mcp) |
| 67 | [crystaldba/postgres-mcp](https://github.com/crystaldba/postgres-mcp.git) | **MCP (PostgreSQL DBA)** | Docker `crystaldba/postgres-mcp` or `uvx` | `DATABASE_URI` | [Config](#postgres-mcp) |
| 68 | [stripe/ai](https://github.com/stripe/ai.git) | **Hybrid (MCP + Skills)** | Streamable HTTP `https://mcp.stripe.com` + Plugin/Skills | Stripe OAuth / API Key | [Config](#stripe-mcp) |
| 69 | [makenotion/notion-mcp-server](https://github.com/makenotion/notion-mcp-server.git) | **MCP (Docs / Workspace)** | Remote `https://mcp.notion.com/mcp` or `npx` | Notion OAuth / Token | [Config](#notion-mcp) |
| 70 | [getsentry/toolkit](https://github.com/getsentry/toolkit.git) | **MCP / Plugin (Errors)** | Remote `https://mcp.sentry.dev/mcp` or `npx @sentry/mcp-server` | Sentry OAuth / Auth Token | [Config](#sentry-mcp) |
| 71 | [shadcn-ui/ui](https://github.com/shadcn-ui/ui.git) | **MCP (UI Components)** | `npx shadcn@latest mcp` (Stdio) | None (Node.js) | [Config](#shadcn-mcp) |
| 72 | [docker/mcp-gateway](https://github.com/docker/mcp-gateway.git) | **MCP Gateway (Containers)** | `docker mcp gateway run` | Docker Desktop / CLI Plugin | [Config](#docker-mcp-gateway) |
| 73 | [containers/kubernetes-mcp-server](https://github.com/containers/kubernetes-mcp-server.git) | **MCP (Kubernetes)** | `npx -y kubernetes-mcp-server@latest` (Stdio) | Local `KUBECONFIG` | [Config](#kubernetes-mcp) |
| 74 | [hashicorp/terraform-mcp-server](https://github.com/hashicorp/terraform-mcp-server.git) | **MCP (IaC / Terraform)** | Docker `hashicorp/terraform-mcp-server` | Optional `TFE_TOKEN` | [Config](#terraform-mcp) |
| 75 | [czlonkowski/n8n-mcp](https://github.com/czlonkowski/n8n-mcp.git) | **MCP (Workflow Auto)** | Docker `ghcr.io/czlonkowski/n8n-mcp:latest` or `npx` | Optional `N8N_API_URL` / Key | [Config](#n8n-mcp) |
| 76 | [semgrep/mcp](https://github.com/semgrep/mcp.git) | **MCP (AppSec / SAST)** | `uvx semgrep-mcp` or Docker `ghcr.io/semgrep/mcp` | None (Optional AppSec Token) | [Config](#semgrep-mcp) |
| 77 | [exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server.git) | **MCP (AI Web Search)** | `npx -y @exa-labs/exa-mcp-server` | `EXA_API_KEY` | [Config](#exa-mcp) |
| 78 | [tavily-ai/tavily-mcp](https://github.com/tavily-ai/tavily-mcp.git) | **MCP (AI Search & Crawl)** | `npx -y tavily-mcp` | `TAVILY_API_KEY` | [Config](#tavily-mcp) |
| 79 | [agentskills/agentskills](https://github.com/agentskills/agentskills.git) | **Skills Spec & Standard** | Open `SKILL.md` Specification (`agentskills.io`) | None | [Install](#agentskills-spec) |
| 80 | [anthropics/skills](https://github.com/anthropics/skills.git) | **Skills (Official Ref)** | `npx skills add anthropics/skills` / `git clone` | None | [Install](#anthropics-skills) |
| 81 | [openai/skills](https://github.com/openai/skills.git) | **Skills (Codex Catalog)** | `npx skills add openai/skills` / `git clone` | None | [Install](#openai-skills) |
| 82 | [vercel-labs/skills](https://github.com/vercel-labs/skills.git) | **Skills CLI & Pack** | `npx skills add vercel-labs/agent-skills` | None | [Install](#vercel-labs-skills) |
| 83 | [github/awesome-copilot](https://github.com/github/awesome-copilot.git) | **Skills / Agents / Hooks** | `npx skills add github/awesome-copilot` / `git clone` | None | [Install](#awesome-copilot) |
| 84 | [obra/superpowers](https://github.com/obra/superpowers.git) | **Skills Framework (TDD)** | Plugin / `npx skills add obra/superpowers` | None | [Install](#superpowers-skills) |
| 85 | [mattpocock/skills](https://github.com/mattpocock/skills.git) | **Skills (Engineering)** | `npx skills@latest add mattpocock/skills` | None | [Install](#mattpocock-skills) |
| 86 | [garrytan/gstack](https://github.com/garrytan/gstack.git) | **Skills (Eng Team Ops)** | `git clone` / Claude Code skills setup | None | [Install](#gstack-skills) |
| 87 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git) | **Skills (UI/UX Design)** | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill` | None | [Install](#ui-ux-pro-max-skill) |
| 88 | [trailofbits/skills](https://github.com/trailofbits/skills.git) | **Skills (Security Audit)** | `npx skills add trailofbits/skills` / `git clone` | None | [Install](#trailofbits-skills) |
| 89 | [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry.git) | **MCP Official Registry** | Official MCP Server Registry & API | None | [Guide](#mcp-registry) |
| 90 | [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers.git) | **Directory (1,200+ MCPs)** | Curated Community MCP Catalog | None | [Guide](#awesome-mcp-servers) |
| 91 | [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills.git) | **Directory (1,000+ Skills)** | Curated Team & Production Agent Skills Catalog | None | [Guide](#voltagent-awesome-skills) |

---

## 🔌 Part 1: How to Plug In MCP Servers

MCP servers expose live tools to your AI over **Stdio** (`command` + `args`) or **Streamable HTTP** (`url`).

<a id="client-configuration-file-locations"></a>
### Platform Compatibility Matrix & Config Locations

| Platform | Global MCP Config Path | Project / Workspace MCP Path | Format & Root Key | Skills Path (Workspace / Global) | Native Plugin / Rules Structure |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Antigravity** | `~/.gemini/config/mcp_config.json` | `plugins/<name>/mcp_config.json` | JSON `"mcpServers"` | `.agents/skills/`<br>`~/.gemini/config/skills/` | `plugins/<name>/plugin.json` + `mcp_config.json` + `skills/` + `rules/AGENTS.md` |
| **VS Code** | Linux: `~/.config/Code/User/mcp.json`<br>macOS: `~/Library/Application Support/Code/User/mcp.json`<br>Win: `%APPDATA%\Code\User\mcp.json`<br>WSL: `~/.vscode-server/data/User/mcp.json` | `.vscode/mcp.json` *(or `.mcp.json`)* | JSON `"servers"` + `"type"` + `"inputs"` *(for secrets)* | `.github/skills/`<br>`~/.copilot/skills/` | `.github/plugin/plugin.json` + `.github/agents/*.agent.md` + `.github/copilot-instructions.md` |
| **VS Code Insiders** | Linux: `~/.config/Code - Insiders/User/mcp.json`<br>macOS: `~/Library/Application Support/Code - Insiders/User/mcp.json`<br>Win: `%APPDATA%\Code - Insiders\User\mcp.json`<br>WSL: `~/.vscode-server-insiders/data/User/mcp.json` | `.vscode/mcp.json` *(or `.mcp.json`)* | JSON `"servers"` + `"type"` + `"inputs"` *(for secrets)* | `.github/skills/`<br>`~/.copilot/skills/` | `.github/plugin/plugin.json` + `.github/agents/*.agent.md` + `.github/copilot-instructions.md` |
| **Cursor** | `~/.cursor/mcp.json` | `.cursor/mcp.json` | JSON `"mcpServers"` | `.cursor/skills/` or `.agents/skills/`<br>`~/.cursor/skills/` or `~/.agents/skills/` | `.cursor-plugin/plugin.json` + `.mcp.json` + `agents/` + `commands/` + `.cursor/rules/*.mdc` |
| **Claude Code** | `~/.claude.json` *(via `claude mcp add`)* | `.mcp.json` | JSON `"mcpServers"` | `.claude/skills/`<br>`~/.claude/skills/` | `.claude-plugin/plugin.json` + `.mcp.json` + `commands/` + `agents/` + `hooks/` |
| **Claude Desktop** | macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`<br>Win: `%APPDATA%\Claude\claude_desktop_config.json`<br>Linux: `~/.config/Claude/claude_desktop_config.json` | N/A | JSON `"mcpServers"` | N/A *(export as Project instructions)* | MCP-only *(no native plugin manifest)* |
| **Windsurf** | `~/.codeium/windsurf/mcp_config.json` *(or `~/.config/devin/mcp_config.json`)* | Workspace / Global config | JSON `"mcpServers"` | `.windsurf/skills/`<br>`~/.codeium/windsurf/skills/` | `.windsurfrules` + `.windsurf/skills/` *(decompose plugin bundles)* |
| **Gemini CLI** | `~/.gemini/settings.json` | `.gemini/settings.json` | JSON `"mcpServers"` | `gemini skills` / `.agents/skills/` | `gemini extensions` (`gemini-extension.json`) |
| **OpenAI Codex CLI** | `~/.codex/config.toml` | `.codex/config.toml` | **TOML** `[mcp_servers.<name>]` | `.codex/skills/` or `.agents/skills/`<br>`~/.codex/skills/` or `~/.agents/skills/` | `AGENTS.md` + `.codex/skills/` *(decompose plugin bundles)* |
| **Cline / Roo Code** | Extension MCP settings JSON *(IDE globalStorage)* | `.roo/mcp.json` / workspace settings | JSON `"mcpServers"` | `.roo/skills/`<br>`~/.roo/skills/` | `.clinerules` / `.roorules` + `.roo/skills/` |
| **OpenCode** | `~/.config/opencode/opencode.json` | `opencode.json` | JSON `"mcp"` | `.agents/skills/`<br>`~/.config/opencode/skills/` | `AGENTS.md` + `opencode.json` |
| **Other / Custom** | Ask user or inspect existing client config | Client-specific | Match client schema | Client-specific or `.agents/skills/` | Mirror target client's native rules/extensions layout |

> [!TIP]
> **Schema Reminder:** Never copy raw `"mcpServers"` blocks verbatim into **VS Code / VS Code Insiders** (which expect `"servers"`, explicit `"type": "stdio" | "http"`, and `"inputs"` with `${input:...}` for API keys) or **OpenAI Codex CLI** (which expects TOML `[mcp_servers.<name>]`). Always translate to the selected platform's native schema before merging!

### Transport Comparison: Stdio vs. Streamable HTTP

| Feature | Stdio (`command` + `args`) | Streamable HTTP (`url`) |
| :--- | :--- | :--- |
| **Where it runs** | Spawned locally by your AI client (`npx`, `uvx`, `docker`, binary) | Remote SaaS endpoint or local daemon (`http://localhost:PORT/mcp`) |
| **Best for** | Local files, browser automation, local binaries, Unity Editor | Cloud APIs (GitHub, Netdata Cloud, Apify, Treg, GameDev.pl) |
| **Auth model** | Local `env` variables (`API_KEY`, `PAT`) | OAuth browser sign-in or `Authorization: Bearer ...` header |
| **Legacy `/sse` note** | Not affected | If a server only speaks legacy `/sse`, wrap it with `mcp-remote` over Stdio |

---

### 1. Browser Automation & Web Scraping

<a id="playwright-mcp"></a>
#### 1.1 `microsoft/playwright-mcp` — Playwright Browser Automation
- **Repo:** https://github.com/microsoft/playwright-mcp.git
- **Type:** MCP Server (Stdio)
- **Capabilities:** Accessibility-tree browser navigation, clicking, form filling, screenshots, and web testing without vision-model guesswork.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    }
  }
}
```
*Optional flags in `args`: `"--headless"`, `"--browser=firefox"`.*

</details>

---

<a id="chrome-devtools-mcp"></a>
#### 1.2 `ChromeDevTools/chrome-devtools-mcp` — Live Chrome DevTools Inspector
- **Repo:** https://github.com/ChromeDevTools/chrome-devtools-mcp.git
- **Type:** MCP Server (Stdio)
- **Capabilities:** Inspect DOM, console logs, network requests, performance traces, and debug live Chrome tabs.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest"]
    }
  }
}
```
*Tip: Add `"--autoConnect"` to `args` to attach to an active local Chrome instance.*

</details>

---

<a id="skyvern"></a>
#### 1.3 `Skyvern-AI/skyvern` — AI Vision Browser Workflows
- **Repo:** https://github.com/Skyvern-AI/skyvern.git
- **Type:** MCP Server (Stdio via `uvx`)
- **Capabilities:** Multi-step browser workflows, complex form automation, and resilient UI navigation via Skyvern Cloud or self-hosted Skyvern.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "skyvern": {
      "command": "uvx",
      "args": ["skyvern"],
      "env": {
        "SKYVERN_API_KEY": "YOUR_SKYVERN_API_KEY",
        "SKYVERN_SERVER_URL": "https://app.skyvern.com"
      }
    }
  }
}
```
*For self-hosted local instances, change `SKYVERN_SERVER_URL` to `http://localhost:8080`.*

</details>

---

<a id="firecrawl-mcp-server"></a>
#### 1.4 `firecrawl/firecrawl-mcp-server` — Web Scraping, Crawling & Site Mapping
- **Repo:** https://github.com/firecrawl/firecrawl-mcp-server.git
- **Type:** MCP Server (Stdio or Hosted Streamable HTTP)
- **Capabilities:** Turn websites into clean LLM-ready Markdown, crawl subpages, map sitemaps, and extract structured data.

<details>
<summary><strong>Plug-in Config (Stdio &amp; Remote HTTP)</strong></summary>

**Option A — Local Stdio (`npx`):**
```json
{
  "mcpServers": {
    "firecrawl": {
      "command": "npx",
      "args": ["-y", "firecrawl-mcp@latest"],
      "env": {
        "FIRECRAWL_API_KEY": "fc-YOUR_API_KEY"
      }
    }
  }
}
```

**Option B — Hosted Streamable HTTP:**
```json
{
  "mcpServers": {
    "firecrawl": {
      "url": "https://mcp.firecrawl.dev/v2/mcp",
      "headers": {
        "Authorization": "Bearer fc-YOUR_API_KEY"
      }
    }
  }
}
```

</details>

---

<a id="apify-mcp-server"></a>
#### 1.5 `apify/apify-mcp-server` — Apify Actors & Store Scrapers
- **Repo:** https://github.com/apify/apify-mcp-server.git
- **Type:** MCP Server (Hosted Streamable HTTP or Stdio)
- **Capabilities:** Dynamically discover and run thousands of pre-built Apify Store scrapers (`search-actors`, `call-actor`, `search-apify-docs`).

<details>
<summary><strong>Plug-in Config (Remote HTTP, Stdio &amp; CLI)</strong></summary>

**Option A — Hosted Streamable HTTP (OAuth / Recommended):**
```json
{
  "mcpServers": {
    "apify": {
      "url": "https://mcp.apify.com/"
    }
  }
}
```

**Option B — Local Stdio (`npx`):**
```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

**Option C — Apify CLI Auto-Install (Cursor):**
```bash
apify mcp install cursor
```

</details>

---

### 2. Code Intelligence, Docs & GitHub

<a id="context7"></a>
#### 2.1 `upstash/context7` — Live Version-Specific Library Documentation
- **Repo:** https://github.com/upstash/context7.git
- **Type:** MCP Server (Stdio)
- **Capabilities:** Fetches up-to-date, version-accurate docs and code examples directly into your prompt context to eliminate hallucinated APIs.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"]
    }
  }
}
```
*Optional: Add `"env": { "CONTEXT7_API_KEY": "YOUR_KEY" }` for higher rate limits.*

</details>

---

<a id="github-mcp-server"></a>
#### 2.2 `github/github-mcp-server` — Official GitHub MCP Server
- **Repo:** https://github.com/github/github-mcp-server.git
- **Type:** MCP Server (Remote Streamable HTTP or Local Docker)
- **Capabilities:** Manage repositories, issues, pull requests, code search, workflows, and security alerts directly from your agent.

<details>
<summary><strong>Plug-in Config (Remote HTTP &amp; Docker Stdio)</strong></summary>

**Option A — GitHub Managed Remote Endpoint (OAuth / PAT):**
```json
{
  "mcpServers": {
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer YOUR_GITHUB_PAT"
      }
    }
  }
}
```
*(In clients supporting native GitHub OAuth like VS Code or Antigravity/Claude, the `headers` block may be omitted when authenticating interactively.)*

**Option B — Local Docker (`ghcr.io/github/github-mcp-server`):**
```json
{
  "mcpServers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "ghcr.io/github/github-mcp-server:latest"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "YOUR_GITHUB_PAT"
      }
    }
  }
}
```

</details>

---

<a id="codebase-memory-mcp"></a>
#### 2.3 `DeusData/codebase-memory-mcp` — Pure-C Local Code Knowledge Graph
- **Repo:** https://github.com/DeusData/codebase-memory-mcp.git
- **Type:** MCP Server (Stdio via `npx` or Python package)
- **Capabilities:** Builds a fast, persistent local code knowledge graph mapping source code, call paths, configs, and change impact with zero cloud API calls.

<details>
<summary><strong>Plug-in Config (JSON &amp; CLI)</strong></summary>

```json
{
  "mcpServers": {
    "codebase-memory-mcp": {
      "command": "npx",
      "args": ["-y", "codebase-memory-mcp"]
    }
  }
}
```

**Claude Code CLI:**
```bash
claude mcp add codebase-memory-mcp -- npx -y codebase-memory-mcp
```

</details>

---

<a id="ast-grep-mcp"></a>
#### 2.4 `ast-grep/ast-grep-mcp` — AST Structural Code Search & Refactoring
- **Repo:** https://github.com/ast-grep/ast-grep-mcp.git
- **Type:** MCP Server (Stdio via `uvx`)
- **Capabilities:** Syntax-aware AST pattern matching, rule authoring, and structural refactoring across 20+ programming languages using metavariables (`$VAR`).

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "ast-grep": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/ast-grep/ast-grep-mcp",
        "ast-grep-server"
      ]
    }
  }
}
```

</details>

---

<a id="repomix-mcp"></a>
#### 2.5 `yamadashy/repomix` — AI-Friendly Codebase Packing & Search
- **Repo:** https://github.com/yamadashy/repomix.git
- **Type:** MCP Server (Stdio via `npx`)
- **Capabilities:** Packs, searches, and reads local or remote GitHub repositories into clean, token-optimized context without manual file copying.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "repomix": {
      "command": "npx",
      "args": ["-y", "repomix", "--mcp"]
    }
  }
}
```

</details>

---

### 3. Knowledge, Documents & Diagrams

<a id="markitdown"></a>
#### 3.1 `microsoft/markitdown` — Multi-Format Document to Markdown
- **Repo:** https://github.com/microsoft/markitdown.git
- **Type:** MCP Server (`markitdown-mcp` via `uvx` or Docker)
- **Capabilities:** Converts PDF, Word (`.docx`), Excel (`.xlsx`), PowerPoint (`.pptx`), images, audio, and HTML into clean Markdown.

<details>
<summary><strong>Plug-in Config (`uvx` &amp; Docker)</strong></summary>

**Option A — Lightweight Local (`uvx`):**
```json
{
  "mcpServers": {
    "markitdown": {
      "command": "uvx",
      "args": ["markitdown-mcp"]
    }
  }
}
```

**Option B — Sandboxed Docker (`mcp/markitdown`):**
```json
{
  "mcpServers": {
    "markitdown": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-v",
        "/absolute/path/to/docs:/local-directory",
        "mcp/markitdown"
      ]
    }
  }
}
```

</details>

---

<a id="basic-memory"></a>
#### 3.2 `basicmachines-co/basic-memory` — Local-First Markdown Knowledge Graph
- **Repo:** https://github.com/basicmachines-co/basic-memory.git
- **Type:** MCP Server (Stdio via `uvx`)
- **Capabilities:** Persistent cross-session memory stored as plain local Markdown notes linked in a semantic knowledge graph.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "basic-memory": {
      "command": "uvx",
      "args": ["basic-memory", "mcp"]
    }
  }
}
```

</details>

---

<a id="drawio-mcp"></a>
#### 3.3 `jgraph/drawio-mcp` — Official Draw.io Diagramming
- **Repo:** https://github.com/jgraph/drawio-mcp.git
- **Type:** MCP Server (Stdio via `npx` or `uvx`)
- **Capabilities:** Generates and edits architecture diagrams, flowcharts, and ERDs rendered in Draw.io.

<details>
<summary><strong>Plug-in Config (`npx` &amp; `uvx`)</strong></summary>

**Option A — Node (`npx`):**
```json
{
  "mcpServers": {
    "drawio": {
      "command": "npx",
      "args": ["-y", "@drawio/mcp"]
    }
  }
}
```

**Option B — Python (`uvx`):**
```json
{
  "mcpServers": {
    "drawio": {
      "command": "uvx",
      "args": ["drawio-mcp"]
    }
  }
}
```

</details>

---

### 4. System Control, Observability & API Routing

<a id="desktopcommandermcp"></a>
#### 4.1 `wonderwhy-er/DesktopCommanderMCP` — Terminal, Files & Diff Editing
- **Repo:** https://github.com/wonderwhy-er/DesktopCommanderMCP.git
- **Type:** MCP Server (Stdio)
- **Capabilities:** Executes terminal commands, manages long-running processes, searches files, and applies targeted code/document edits.

<details>
<summary><strong>Plug-in Config (JSON &amp; Auto-Setup CLI)</strong></summary>

```json
{
  "mcpServers": {
    "desktop-commander": {
      "command": "npx",
      "args": ["-y", "@wonderwhy-er/desktop-commander@latest"]
    }
  }
}
```

**Automated Setup CLI:**
```bash
npx @wonderwhy-er/desktop-commander@latest setup
```

</details>

---

<a id="netdata"></a>
#### 4.2 `netdata/netdata` — Real-Time Infrastructure Observability
- **Repo:** https://github.com/netdata/netdata.git
- **Type:** Built-in MCP Server (Streamable HTTP)
- **Capabilities:** Query live system metrics, anomalies, logs, and alerts across Netdata Cloud or individual Netdata Agents.

<details>
<summary><strong>Plug-in Config (Streamable HTTP &amp; CLI)</strong></summary>

**Netdata Cloud MCP Endpoint (`scope:mcp` token):**
```json
{
  "mcpServers": {
    "netdata": {
      "url": "https://app.netdata.cloud/api/v1/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_NETDATA_CLOUD_API_TOKEN"
      }
    }
  }
}
```
*Single local node alternative: replace `url` with `http://YOUR_NODE_IP:19999/mcp`.*

**Claude Code CLI:**
```bash
claude mcp add --transport http --scope user netdata-cloud https://app.netdata.cloud/api/v1/mcp --header "Authorization: Bearer YOUR_NETDATA_CLOUD_API_TOKEN"
```

</details>

---

<a id="treg"></a>
#### 4.3 `superdesigndev/treg` — Unified Agent Tool Router (Hybrid: MCP + Skills)
- **Repo:** https://github.com/superdesigndev/treg.git
- **Type:** Hybrid (Remote Streamable HTTP MCP + Skills)
- **Capabilities:** Acts as a unified gateway/proxy to thousands of external API tools (SEO, enrichment, scraping, social metrics) without hardcoding separate vendor keys locally.

<details>
<summary><strong>Plug-in Config (MCP + Skills)</strong></summary>

**1. Plug In MCP Server:**
```json
{
  "mcpServers": {
    "treg": {
      "url": "https://treg.to/mcp/"
    }
  }
}
```
Or via Claude Code CLI:
```bash
claude mcp add --transport http treg https://treg.to/mcp/
```

**2. Plug In Companion Skills:**
```bash
npx skills add superdesigndev/treg
```

</details>

---

### 5. SEO & Job Market Data

<a id="open-seo"></a>
#### 5.1 `every-app/open-seo` — Open-Source SEO Platform (Hybrid: MCP + Skills)
- **Repo:** https://github.com/every-app/open-seo.git
- **Type:** Hybrid (MCP Server + Agent Skills + Plugin)
- **Capabilities:** Keyword research, backlink analysis, technical site audits, Google Search Console / GA4 data, and AI-search visibility tracking.

<details>
<summary><strong>Plug-in Config (Skills, Plugin Marketplace &amp; Self-Host)</strong></summary>

**1. Install OpenSEO Agent Skills:**
```bash
npx skills add https://github.com/every-app/open-seo/tree/main/plugins/openseo/skills
```

**2. Install via Plugin Marketplace (Codex / compatible clients):**
```bash
codex plugin marketplace add every-app/open-seo
codex plugin add openseo@openseo
codex mcp login openseo
```

**3. Self-Host the Full OpenSEO App + MCP:**
```bash
npm install -g everyapp
everyapp setup --domain apps.yourcompany.com
everyapp install https://github.com/every-app/open-seo
```

</details>

---

<a id="jobspy"></a>
#### 5.2 `speedyapply/JobSpy` — Multi-Board Job Scraper (Library + MCP Wrapper Pattern)
- **Repo:** https://github.com/speedyapply/JobSpy.git
- **Type:** Python Library (`python-jobspy`) — *requires an MCP wrapper or local Skill script to plug into an AI agent*
- **Capabilities:** Scrapes LinkedIn, Indeed, Glassdoor, ZipRecruiter, and Google Jobs into normalized DataFrames/JSON.

<details>
<summary><strong>How to Plug It Into Your AI Agent (Wrapper MCP or Custom Skill)</strong></summary>

**Option A — Wrap as a Local Agent Skill (Recommended for zero extra services):**
1. Install the library:
   ```bash
   pip install -U python-jobspy
   ```
2. Create `.agents/skills/jobspy-search/SKILL.md` that instructs your agent to run a helper Python script inside `.agents/skills/jobspy-search/scripts/search_jobs.py` calling `jobspy.scrape_jobs(...)`.

**Option B — Use a Community MCP Wrapper:**
- Search GitHub for community MCP servers built on `speedyapply/JobSpy` (such as `borgius/jobspy-mcp-server` or `supg/jobspy-mcp-stack`) and register its `uvx` / `python` command in `mcp_config.json`.

</details>

---

### 6. Game Development & Reverse Engineering

<a id="coplaydev-unity-mcp"></a>
#### 6.1 `CoplayDev/unity-mcp` — Official-Style Bridge for Unity Editor
- **Repo:** https://github.com/CoplayDev/unity-mcp.git
- **Type:** MCP Server (Unity UPM Package + Local HTTP or `uvx` Stdio)
- **Capabilities:** Lets AI agents manipulate scenes, GameObjects, C# scripts, prefabs, and Editor menus inside Unity 2021.3 LTS – Unity 6.

<details>
<summary><strong>Plug-in Config (Unity Package + HTTP / Stdio)</strong></summary>

**Step 1 — Install inside Unity:**
1. Open Unity -> **Window > Package Manager > `+` > Add package from git URL...**
2. Paste:
   ```text
   https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#main
   ```
3. Open **Window > MCP for Unity** and either click **Configure All Detected Clients** or start the local HTTP server.

**Step 2A — HTTP Transport (Cursor, Windsurf, Antigravity, Claude Code):**
```json
{
  "mcpServers": {
    "unityMCP": {
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

**Step 2B — Stdio Transport via `uvx` (Claude Desktop):**
```json
{
  "mcpServers": {
    "unityMCP": {
      "command": "uvx",
      "args": [
        "--from",
        "mcpforunityserver",
        "mcp-for-unity",
        "--transport",
        "stdio"
      ]
    }
  }
}
```

</details>

---

<a id="ivanmurzak-unity-mcp"></a>
#### 6.2 `IvanMurzak/Unity-MCP` — AI Game Developer (Hybrid: MCP + Skills)
- **Repo:** https://github.com/IvanMurzak/Unity-MCP.git
- **Type:** Hybrid (Unity UPM Package + Native `.NET` MCP Server + Agent Skills)
- **Capabilities:** Deep Unity Editor automation, C# reflection/RQL queries, runtime debugging, and pre-built Unity agent skills.

<details>
<summary><strong>Plug-in Config (Unity Package + MCP + Skills)</strong></summary>

**Step 1 — Install Unity Package:**
1. Open Unity -> **Window > Package Manager > `+` > Add package from git URL...**
2. Paste:
   ```text
   https://github.com/IvanMurzak/Unity-MCP.git?path=Packages/com.ivanmurzak.mcp
   ```

**Step 2 — Plug In Agent Skills:**
```bash
npx skills add IvanMurzak/Unity-MCP
```

**Step 3 — Plug In MCP Server (`mcpServers` Stdio Example):**
```json
{
  "mcpServers": {
    "ai-game-developer": {
      "command": "/ABSOLUTE/PATH/TO/YOUR_UNITY_PROJECT/Library/mcp-server/linux-x64/gamedev-mcp-server",
      "args": [
        "port=8080",
        "client-transport=stdio"
      ]
    }
  }
}
```
*Adjust binary path for your OS (`win-x64/gamedev-mcp-server.exe` on Windows, `osx-arm64/gamedev-mcp-server` on Apple Silicon macOS) and match the `port` shown in `Window > AI Game Dev`.*

</details>

---

<a id="reverseport"></a>
#### 6.3 `laaielichter/Reverseport` — Reverse Engineering & Engine Porting (Hybrid: MCP + Skills)
- **Repo:** https://github.com/laaielichter/Reverseport.git
- **Type:** Hybrid (Local CLI + MCP Server + Agent Skills)
- **Capabilities:** Inspects Godot `.pck`, Unity IL2CPP, `.NET`, and native binaries (integrating with Ghidra/IDA/Hopper) to plan and verify engine ports (Godot, Unity, Unreal, Three.js).

<details>
<summary><strong>Plug-in Config (Auto-Setup CLI &amp; Manual JSON)</strong></summary>

**Option A — Automated Setup (registers MCP + installs Skills for Claude Code, Cursor, Codex, Gemini CLI):**
```bash
npx reverseport setup
```

**Option B — Manual MCP JSON:**
```json
{
  "mcpServers": {
    "reverseport": {
      "command": "npx",
      "args": ["-y", "reverseport", "mcp"]
    }
  }
}
```

</details>

---

<a id="gamedevpl"></a>
#### 6.4 `gamedevpl/www.gamedev.pl` — AI Game Creation & Publishing Platform
- **Repo:** https://github.com/gamedevpl/www.gamedev.pl.git
- **Type:** MCP Server (Hosted Streamable HTTP with OAuth)
- **Capabilities:** Lets AI coding agents build, test, and publish playable browser games onto GameDev.pl *(publishing rounds require an approved creator account)*.

<details>
<summary><strong>Plug-in Config (Streamable HTTP &amp; CLI)</strong></summary>

```json
{
  "mcpServers": {
    "gamedev-pl": {
      "url": "https://www.gamedev.pl/api/mcp"
    }
  }
}
```

**Claude Code CLI:**
```bash
claude mcp add --transport http gamedev-pl https://www.gamedev.pl/api/mcp
```
*(Run `/mcp` inside Claude Code -> select `gamedev-pl` -> **Authenticate** to complete OAuth sign-in.)*

</details>

---

<a id="gamedev-mcp-server"></a>
#### 6.5 `IvanMurzak/GameDev-MCP-Server` — Engine-Agnostic GameDev Host (Unity / Unreal / Godot)
- **Repo:** https://github.com/IvanMurzak/GameDev-MCP-Server.git
- **Type:** MCP Server (Engine-agnostic `.NET` host `gamedev-mcp-server`)
- **Capabilities:** Companion host connecting Claude Code, Cursor, or Windsurf to game engines (Unity, Unreal, Godot) over Stdio or HTTP.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "ai-game-developer": {
      "command": "/ABSOLUTE/PATH/TO/PROJECT/Library/mcp-server/linux-x64/gamedev-mcp-server",
      "args": [
        "port=8080",
        "client-transport=stdio"
      ]
    }
  }
}
```
*(Swap `linux-x64` for `win-x64/gamedev-mcp-server.exe` on Windows or `osx-arm64/gamedev-mcp-server` on Apple Silicon macOS, and match the active engine port.)*

</details>

---

<a id="godot-mcp"></a>
#### 6.6 `Coding-Solo/godot-mcp` — Godot Editor & Debug Bridge
- **Repo:** https://github.com/Coding-Solo/godot-mcp.git
- **Type:** MCP Server (Stdio via `npx`)
- **Capabilities:** Launches the Godot Editor, runs projects in debug mode, captures console output/errors, and manages scenes and nodes.

<details>
<summary><strong>Plug-in Config (JSON &amp; Claude Code CLI)</strong></summary>

```json
{
  "mcpServers": {
    "godot": {
      "command": "npx",
      "args": ["@coding-solo/godot-mcp"],
      "env": {
        "GODOT_PATH": "/path/to/godot",
        "DEBUG": "true"
      }
    }
  }
}
```

**Claude Code CLI:**
```bash
claude mcp add godot -e GODOT_PATH=/path/to/godot -e DEBUG=true -- npx @coding-solo/godot-mcp
```

</details>

---

<a id="godot-mcp-ultimate"></a>
#### 6.7 `Sharks820/godot-mcp-ultimate` — Godot 4.x Deep Intelligence Suite
- **Repo:** https://github.com/Sharks820/godot-mcp-ultimate.git
- **Type:** MCP Server (Local Node.js build over Stdio)
- **Capabilities:** Advanced Godot 4.x assistant with 47+ tools (semantic analysis, linting, testing, code generation templates) and specialized sub-agents.

<details>
<summary><strong>Plug-in Config (Build + JSON)</strong></summary>

**Step 1 — Clone & Build:**
```bash
git clone https://github.com/Sharks820/godot-mcp-ultimate.git
cd godot-mcp-ultimate
npm install && npm run build
```

**Step 2 — Add to `mcpServers`:**
```json
{
  "mcpServers": {
    "godot-ultimate": {
      "type": "stdio",
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/godot-mcp-ultimate/dist/index.js"],
      "env": {
        "GODOT_PROJECT_PATH": "/ABSOLUTE/PATH/TO/YOUR_GODOT_PROJECT"
      }
    }
  }
}
```

</details>

---

<a id="mcp-unity"></a>
#### 6.8 `CoderGamester/mcp-unity` — Node/C# Bridge for Unity Editor
- **Repo:** https://github.com/CoderGamester/mcp-unity.git
- **Type:** MCP Server (Unity UPM Package + Node.js 18+ bridge)
- **Capabilities:** Lets AI clients manipulate Unity Editor scenes, scripts, assets, and packages directly from `Tools > MCP Unity > Server Window`.

<details>
<summary><strong>Plug-in Setup (Unity Package Manager + Editor Auto-Config)</strong></summary>

1. Ensure **Node.js 18+** is installed.
2. In Unity: **Window > Package Manager > `+` > Add package from git URL...**
   ```text
   https://github.com/CoderGamester/mcp-unity.git
   ```
3. Open **Tools > MCP Unity > Server Window** and click **Configure** next to your target AI client (writes global config or project `.mcp.json`).

</details>

---

<a id="gamemaker-mcp-server"></a>
#### 6.9 `darkw3bb/GameMaker-MCP-Server` — GameMaker Project & GML MCP
- **Repo:** https://github.com/darkw3bb/GameMaker-MCP-Server.git
- **Type:** MCP Server (Local Node.js build over Stdio)
- **Capabilities:** Creates and edits GameMaker (`.yyp` and `.yy`) projects, objects, and scripts (`create_project`, `add_script`, `add_object`).

<details>
<summary><strong>Plug-in Config (Build + JSON)</strong></summary>

**Step 1 — Clone & Build:**
```bash
git clone https://github.com/darkw3bb/GameMaker-MCP-Server.git
cd GameMaker-MCP-Server
npm install && npm run build
```

**Step 2 — Add to `mcpServers`:**
```json
{
  "mcpServers": {
    "gamemaker": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/GameMaker-MCP-Server/dist/index.js"]
    }
  }
}
```

</details>

---

### 7. Cloud (Google & AWS) & Official MCP Reference Servers

<a id="gcloud-mcp"></a>
#### 7.1 `googleapis/gcloud-mcp` — Official Google Cloud CLI MCP Server
- **Repo:** https://github.com/googleapis/gcloud-mcp.git
- **Type:** MCP Server (Stdio via `npx`)
- **Capabilities:** Exposes `gcloud` CLI operations safely to AI coding agents so they can inspect and manage Google Cloud resources.
- **Prerequisites:** Node.js **20+** and local `gcloud` CLI authenticated (`gcloud auth login` / ADC).

<details>
<summary><strong>Plug-in Config (JSON &amp; Gemini CLI Auto-Init)</strong></summary>

```json
{
  "mcpServers": {
    "gcloud": {
      "command": "npx",
      "args": ["-y", "@google-cloud/gcloud-mcp"]
    }
  }
}
```

**Gemini CLI Auto-Setup:**
```bash
npx @google-cloud/gcloud-mcp init --agent=gemini-cli
```

</details>

---

<a id="google-mcp-hub"></a>
#### 7.2 `google/mcp` — Official Google MCP Ecosystem Hub
- **Repo:** https://github.com/google/mcp.git
- **Type:** MCP Ecosystem Hub / Directory *(not a single `npx` package)*
- **Capabilities:** Central index of Google's **managed remote Cloud MCP servers** (BigQuery, Cloud SQL, AlloyDB, Spanner, Bigtable, Firestore, Cloud Storage, GCE, GKE, Cloud Run, Developer Knowledge, Google Maps Grounding Lite, Chronicle) and **open-source Google MCP packages** (`googleapis/mcp-toolbox` for databases, `google/mcp-security`, Google Workspace, Chrome DevTools, Firebase, Flutter/Dart, Genmedia).

<details>
<summary><strong>How an AI Agent Uses This Repository</strong></summary>

1. Do **not** register `https://github.com/google/mcp.git` itself as an MCP server URL.
2. Pick the specific Google service you need from the directory (for example, `googleapis/gcloud-mcp` for CLI ops, `ChromeDevTools/chrome-devtools-mcp` for browser debugging, or `googleapis/mcp-toolbox` for enterprise SQL databases) and plug in that service's endpoint or package.

</details>

---

<a id="awslabs-mcp"></a>
#### 7.3 `awslabs/mcp` — Official AWS Labs MCP Server Suite
- **Repo:** https://github.com/awslabs/mcp.git
- **Type:** MCP Suite (Python servers invoked individually via `uvx awslabs.<server>@latest`)
- **Capabilities:** Modular official AWS MCP servers including **AWS Documentation** (no AWS credentials required), **AWS API / CLI**, CDK, Terraform, EKS, Serverless, and Cost Explorer.

<details>
<summary><strong>Plug-in Config (AWS Docs [No Creds] &amp; AWS API Server)</strong></summary>

```json
{
  "mcpServers": {
    "awslabs.aws-documentation-mcp-server": {
      "command": "uvx",
      "args": ["awslabs.aws-documentation-mcp-server@latest"],
      "env": {
        "FASTMCP_LOG_LEVEL": "ERROR"
      }
    },
    "awslabs.aws-api-mcp-server": {
      "command": "uvx",
      "args": ["awslabs.aws-api-mcp-server@latest"],
      "env": {
        "FASTMCP_LOG_LEVEL": "ERROR"
      }
    }
  }
}
```
*Note: `awslabs.aws-documentation-mcp-server` works without AWS credentials; `awslabs.aws-api-mcp-server` uses your local AWS CLI profile / credentials.*

</details>

---

<a id="mcp-reference-servers"></a>
#### 7.4 `modelcontextprotocol/servers` — Official MCP Reference Servers (7 Implementations)
- **Repo:** https://github.com/modelcontextprotocol/servers.git
- **Type:** MCP Suite (4 TypeScript servers via `npx` + 3 Python servers via `uvx`)
- **Capabilities:** Reference implementations maintained by the MCP steering group:
  - **TypeScript (`npx`)**: `filesystem` (scoped workspace files), `memory` (entity/relation knowledge graph), `sequential-thinking` (structured reasoning), `everything` (protocol test server).
  - **Python (`uvx`)**: `fetch` (web page to LLM markdown), `git` (local repo search/diffs/commits), `time` (time & timezone conversion).

<details>
<summary><strong>Plug-in Config (Pick Only the Reference Servers You Need)</strong></summary>

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/ABSOLUTE/PATH/TO/ALLOWED_DIR"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    },
    "sequential-thinking": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]
    },
    "fetch": {
      "command": "uvx",
      "args": ["mcp-server-fetch"]
    },
    "git": {
      "command": "uvx",
      "args": ["mcp-server-git"]
    },
    "time": {
      "command": "uvx",
      "args": ["mcp-server-time"]
    }
  }
}
```

</details>

---

### 8. Cybersecurity, Pentesting & Reverse Engineering

> [!WARNING]
> Only run offensive security, dynamic instrumentation, and binary decompilation MCP servers inside isolated sandboxes/VMs and strictly against systems or binaries you are authorized to analyze.

<a id="hexstrike-ai"></a>
#### 8.1 `0x4m4/hexstrike-ai` — Automated Pentesting & Security Suite (150+ Tools)
- **Repo:** https://github.com/0x4m4/hexstrike-ai.git
- **Type:** MCP Server (Python Backend on `:8888` + Stdio MCP Bridge)
- **Capabilities:** Connects AI assistants to 150+ security reconnaissance and testing utilities via a local Python server.

<details>
<summary><strong>Plug-in Config (Backend Server + JSON)</strong></summary>

**Step 1 — Install & Start Backend:**
```bash
git clone https://github.com/0x4m4/hexstrike-ai.git
cd hexstrike-ai
python3 -m venv hexstrike-env
source hexstrike-env/bin/activate
pip3 install -r requirements.txt
python3 hexstrike_server.py --port 8888
```

**Step 2 — Add to `mcpServers`:**
```json
{
  "mcpServers": {
    "hexstrike-ai": {
      "command": "python3",
      "args": [
        "/ABSOLUTE/PATH/TO/hexstrike-ai/hexstrike_mcp.py",
        "--server",
        "http://localhost:8888"
      ]
    }
  }
}
```

</details>

---

<a id="frida-mcp"></a>
#### 8.2 `dnakov/frida-mcp` — Frida Dynamic Instrumentation MCP
- **Repo:** https://github.com/dnakov/frida-mcp.git
- **Type:** MCP Server (Python CLI over Stdio)
- **Capabilities:** Exposes Frida hooking, memory inspection, and runtime instrumentation for mobile and desktop binaries.

<details>
<summary><strong>Plug-in Config (pip + JSON)</strong></summary>

```bash
pip install frida-mcp
```

```json
{
  "mcpServers": {
    "frida": {
      "command": "frida-mcp"
    }
  }
}
```

</details>

---

<a id="rea-mcp"></a>
#### 8.3 `morluto/rea` — Reverse Engineer Anything (REA)
- **Repo:** https://github.com/morluto/rea.git
- **Type:** MCP Server (Stdio via `npx`)
- **Capabilities:** Reverse-engineering CLI and MCP server helping agents inspect binaries, applications, and runtime behavior.

<details>
<summary><strong>Plug-in Config (Auto-Setup CLI &amp; JSON)</strong></summary>

**Automated Setup:**
```bash
npx rea-agents setup
```

**Manual JSON:**
```json
{
  "mcpServers": {
    "rea": {
      "command": "npx",
      "args": ["-y", "rea-agents"]
    }
  }
}
```

</details>

---

<a id="revula"></a>
#### 8.4 `president-xd/revula` — Production Reverse Engineering & ROP Suite
- **Repo:** https://github.com/president-xd/revula.git
- **Type:** MCP Server (Docker Container or Local Python Module)
- **Capabilities:** Sandboxed reverse engineering with ROP chain helpers and Android/native binary parsing tools.

<details>
<summary><strong>Plug-in Config (Docker &amp; Python JSON)</strong></summary>

**Option A — Isolated Docker Container (Recommended):**
```bash
git clone https://github.com/president-xd/revula.git
cd revula
docker build -t revula:latest .
```

```json
{
  "mcpServers": {
    "revula": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "revula:latest"]
    }
  }
}
```

**Option B — Local Python Environment:**
```json
{
  "mcpServers": {
    "revula": {
      "command": "python3",
      "args": ["-m", "revula.server"],
      "env": {
        "PYTHONPATH": "/ABSOLUTE/PATH/TO/revula"
      }
    }
  }
}
```

</details>

---

<a id="decompile-mcp"></a>
#### 8.5 `1llu50ry/Decompile` — Binary Analysis & Decompilation MCP
- **Repo:** https://github.com/1llu50ry/Decompile.git
- **Type:** MCP Server (Stdio via `npx` or installer script)
- **Capabilities:** Binary decompilation, game/software reverse engineering, and indexed analysis workflows.

<details>
<summary><strong>Plug-in Config (Auto-Setup CLI &amp; JSON)</strong></summary>

**Automated Setup:**
```bash
npx -y decompile@latest setup -i --npx
```

**Manual JSON:**
```json
{
  "mcpServers": {
    "decompile": {
      "command": "npx",
      "args": ["-y", "decompile@latest"]
    }
  }
}
```

</details>

---

### 9. CAD, Engineering, Data & Context Engineering

<a id="mcp-engineering-tools"></a>
#### 9.1 `shahradzomorrodi/mcp-engineering-tools` — Mechanical Engineering Calculations
- **Repo:** https://github.com/shahradzomorrodi/mcp-engineering-tools.git
- **Type:** MCP Server (TypeScript / Node.js via `npx`)
- **Capabilities:** Material property lookups, beam structural analysis, engineering unit conversions, and least-squares curve fitting.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "engineering-tools": {
      "command": "npx",
      "args": ["-y", "shahradzomorrodi/mcp-engineering-tools"]
    }
  }
}
```

</details>

---

<a id="mcp-server-trino"></a>
#### 9.2 `Dataring-engineering/mcp-server-trino` — Trino Distributed SQL Engine MCP
- **Repo:** https://github.com/Dataring-engineering/mcp-server-trino.git
- **Type:** MCP Server (Local Python project via `uv`)
- **Capabilities:** Exposes Trino catalogs, schemas, and tables as MCP resources and executes distributed SQL queries.

<details>
<summary><strong>Plug-in Config (Clone + JSON)</strong></summary>

```bash
git clone https://github.com/Dataring-engineering/mcp-server-trino.git
```

```json
{
  "mcpServers": {
    "trino": {
      "command": "uv",
      "args": [
        "--directory",
        "/ABSOLUTE/PATH/TO/mcp-server-trino",
        "run",
        "mcp_server_trino"
      ],
      "env": {
        "TRINO_HOST": "YOUR_TRINO_HOST",
        "TRINO_PORT": "8080",
        "TRINO_USER": "YOUR_TRINO_USER",
        "TRINO_PASSWORD": "YOUR_TRINO_PASSWORD",
        "TRINO_CATALOG": "YOUR_CATALOG",
        "TRINO_SCHEMA": "YOUR_SCHEMA"
      }
    }
  }
}
```

</details>

---

<a id="freecad-mcp"></a>
#### 9.3 `neka-nat/freecad-mcp` — FreeCAD 3D Parametric Modeling MCP
- **Repo:** https://github.com/neka-nat/freecad-mcp.git
- **Type:** MCP Server (FreeCAD Addon + `uvx` Stdio)
- **Capabilities:** Controls FreeCAD workbenches, creates/modifies 3D CAD models, and optionally returns text-only feedback (`--only-text-feedback`).

<details>
<summary><strong>Plug-in Config (FreeCAD Addon + JSON)</strong></summary>

**Step 1 — Install the FreeCAD Addon:**
1. Clone `https://github.com/neka-nat/freecad-mcp.git` and copy `addon/FreeCADMCP` into your FreeCAD `Mod/` directory (`~/.FreeCAD/Mod/` or `~/.local/share/FreeCAD/Mod/` on Linux, `%APPDATA%\FreeCAD\Mod\` on Windows, `~/Library/Application Support/FreeCAD/Mod/` on macOS).
2. Restart FreeCAD -> open the **MCP Addon** workbench -> click **Start RPC Server**.

**Step 2 — Add to `mcpServers`:**
```json
{
  "mcpServers": {
    "freecad": {
      "command": "uvx",
      "args": ["freecad-mcp"]
    }
  }
}
```

</details>

---

<a id="autocad-mcp"></a>
#### 9.4 `U-C4N/Autocad-MCP` — AutoCAD & DXF/DWG Automation (240+ Tools)
- **Repo:** https://github.com/U-C4N/Autocad-MCP.git
- **Type:** MCP Server (Python via `uvx` or Claude Plugin)
- **Capabilities:** 240+ tools to draw, edit, and read DWG/DXF files via live AutoCAD COM (Windows) or headless `ezdxf`.

<details>
<summary><strong>Plug-in Config (JSON &amp; Claude Code Plugin)</strong></summary>

```json
{
  "mcpServers": {
    "autocad-mcp": {
      "command": "uvx",
      "args": [
        "--from",
        "autocad-mcp-pro[com,pdf,office]",
        "autocad-mcp"
      ],
      "env": {
        "AUTOCAD_MCP_BACKEND": "auto",
        "AUTOCAD_MCP_DISCOVERY": "search"
      }
    }
  }
}
```

**Claude Code Plugin CLI:**
```bash
claude plugin marketplace add U-C4N/Autocad-MCP
claude plugin install autocad-mcp-pro@autocad-mcp
```

</details>

---

<a id="context-engineering-mcp"></a>
#### 9.5 `bralca/context-engineering-mcp` — Codebase Analysis & PRP Generation
- **Repo:** https://github.com/bralca/context-engineering-mcp.git
- **Type:** MCP Server (Hosted Streamable HTTP)
- **Capabilities:** Analyzes codebases to reduce context loss and token usage and generates structured Product Requirements Prompts (PRPs).

<details>
<summary><strong>Plug-in Config (Streamable HTTP JSON)</strong></summary>

```json
{
  "mcpServers": {
    "context-engineer": {
      "url": "https://contextengineering.ai/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_CONTEXT_ENGINEERING_ACCESS_KEY"
      }
    }
  }
}
```

</details>

---

### 10. Databases, SaaS, UI & Observability

<a id="supabase-mcp"></a>
#### 10.1 `supabase/mcp` — Official Supabase MCP Server
- **Repo:** https://github.com/supabase/mcp.git
- **Type:** MCP Server (Hosted Streamable HTTP OAuth or Local `npx` Stdio)
- **Capabilities:** Inspect schemas, run SQL, manage migrations, deploy Edge Functions, manage branches, and query logs across Supabase projects.

<details>
<summary><strong>Plug-in Config (Remote HTTP &amp; Local `npx`)</strong></summary>

**Option A — Hosted Remote OAuth (Recommended):**
```json
{
  "mcpServers": {
    "supabase": {
      "type": "http",
      "url": "https://mcp.supabase.com/mcp"
    }
  }
}
```

**Option B — Local Stdio (`npx` with Personal Access Token):**
```json
{
  "mcpServers": {
    "supabase": {
      "command": "npx",
      "args": ["-y", "@supabase/mcp-server-supabase"],
      "env": {
        "SUPABASE_ACCESS_TOKEN": "YOUR_SUPABASE_PAT"
      }
    }
  }
}
```

</details>

---

<a id="postgres-mcp"></a>
#### 10.2 `crystaldba/postgres-mcp` — Postgres MCP Pro (AI DBA)
- **Repo:** https://github.com/crystaldba/postgres-mcp.git
- **Type:** MCP Server (Docker or Python `uvx`)
- **Capabilities:** PostgreSQL index tuning, `EXPLAIN` plan analysis, database health checks, and safe read-only (`--access-mode=restricted`) SQL execution.

<details>
<summary><strong>Plug-in Config (Docker JSON)</strong></summary>

```json
{
  "mcpServers": {
    "postgres-mcp": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "DATABASE_URI",
        "crystaldba/postgres-mcp",
        "--access-mode=restricted"
      ],
      "env": {
        "DATABASE_URI": "postgresql://USER:PASSWORD@localhost:5432/DBNAME"
      }
    }
  }
}
```

</details>

---

<a id="stripe-mcp"></a>
#### 10.3 `stripe/ai` — Official Stripe MCP Server & Agent Skills
- **Repo:** https://github.com/stripe/ai.git
- **Type:** Hybrid (Hosted Streamable HTTP MCP + Official Agent Skills/Plugins)
- **Capabilities:** Inspect customers, payment intents, invoices, subscriptions, analytics, and search up-to-date Stripe API documentation.

<details>
<summary><strong>Plug-in Config (Hosted Remote HTTP &amp; Skills)</strong></summary>

```json
{
  "mcpServers": {
    "stripe": {
      "type": "http",
      "url": "https://mcp.stripe.com"
    }
  }
}
```

**Install Companion Skills:**
```bash
npx skills add stripe/ai
```

</details>

---

<a id="notion-mcp"></a>
#### 10.4 `makenotion/notion-mcp-server` — Official Notion MCP Server
- **Repo:** https://github.com/makenotion/notion-mcp-server.git
- **Type:** MCP Server (Hosted Remote OAuth HTTP or Local `npx`)
- **Capabilities:** Search workspaces, read/create/update Notion pages and databases, and pull live product specs into coding sessions.

<details>
<summary><strong>Plug-in Config (Remote OAuth &amp; Local `npx`)</strong></summary>

**Option A — Official Remote OAuth (Recommended):**
```json
{
  "mcpServers": {
    "notion": {
      "type": "http",
      "url": "https://mcp.notion.com/mcp"
    }
  }
}
```

**Option B — Local Stdio (`npx`):**
```json
{
  "mcpServers": {
    "notion": {
      "command": "npx",
      "args": ["-y", "@notionhq/notion-mcp-server"],
      "env": {
        "NOTION_TOKEN": "YOUR_NOTION_INTERNAL_INTEGRATION_TOKEN"
      }
    }
  }
}
```

</details>

---

<a id="sentry-mcp"></a>
#### 10.5 `getsentry/toolkit` — Official Sentry MCP Server & Plugin
- **Repo:** https://github.com/getsentry/toolkit.git
- **Type:** MCP Server / Plugin (Hosted Streamable HTTP or Local `npx`)
- **Capabilities:** Query production error reports, inspect stack traces, analyze performance bottlenecks, and correlate issues with source commits.

<details>
<summary><strong>Plug-in Config (Remote HTTP &amp; Local `npx`)</strong></summary>

**Option A — Hosted Sentry.io Remote Endpoint (Recommended):**
```json
{
  "mcpServers": {
    "sentry": {
      "type": "http",
      "url": "https://mcp.sentry.dev/mcp"
    }
  }
}
```

**Option B — Local Stdio (`npx`):**
```json
{
  "mcpServers": {
    "sentry": {
      "command": "npx",
      "args": ["-y", "@sentry/mcp-server@latest"],
      "env": {
        "SENTRY_AUTH_TOKEN": "YOUR_SENTRY_AUTH_TOKEN"
      }
    }
  }
}
```

</details>

---

<a id="shadcn-mcp"></a>
#### 10.6 `shadcn-ui/ui` — Official shadcn/ui Component Registry MCP
- **Repo:** https://github.com/shadcn-ui/ui.git
- **Type:** MCP Server (Stdio via `npx`)
- **Capabilities:** Browse, search, and install UI components, blocks, and templates from public or custom shadcn/ui registries directly from your AI editor.

<details>
<summary><strong>Plug-in Config (JSON &amp; CLI Init)</strong></summary>

```json
{
  "mcpServers": {
    "shadcn": {
      "command": "npx",
      "args": ["shadcn@latest", "mcp"]
    }
  }
}
```

**Automated Project Init:**
```bash
npx shadcn@latest mcp init
```

</details>

---

### 11. DevOps, Containers, Automation, Security & AI Search

<a id="docker-mcp-gateway"></a>
#### 11.1 `docker/mcp-gateway` — Official Docker MCP Gateway & Toolkit
- **Repo:** https://github.com/docker/mcp-gateway.git
- **Type:** MCP Gateway / Meta-Server (Docker CLI Plugin)
- **Capabilities:** Orchestrates containerized MCP servers behind a single gateway with centralized secret injection, isolation, and catalog management.

<details>
<summary><strong>Plug-in Config (JSON &amp; CLI)</strong></summary>

```json
{
  "mcpServers": {
    "docker-mcp-gateway": {
      "command": "docker",
      "args": ["mcp", "gateway", "run"]
    }
  }
}
```

**Inspect Active Gateway Tools:**
```bash
docker mcp tools ls
```

</details>

---

<a id="kubernetes-mcp"></a>
#### 11.2 `containers/kubernetes-mcp-server` — Native Kubernetes & OpenShift MCP
- **Repo:** https://github.com/containers/kubernetes-mcp-server.git
- **Type:** MCP Server (Native Go binary wrapped via `npx`)
- **Capabilities:** Interacts directly with the Kubernetes API (no `kubectl` wrapper needed) with granular toolsets, pod logs, Helm charts, and workload diagnostics.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "kubernetes": {
      "command": "npx",
      "args": ["-y", "kubernetes-mcp-server@latest"]
    }
  }
}
```
*(Uses your local `KUBECONFIG` context; configure read-only or specific toolsets to minimize token bloat and blast radius.)*

</details>

---

<a id="terraform-mcp"></a>
#### 11.3 `hashicorp/terraform-mcp-server` — Official HashiCorp Terraform MCP
- **Repo:** https://github.com/hashicorp/terraform-mcp-server.git
- **Type:** MCP Server (Docker Stdio)
- **Capabilities:** Queries Terraform Registry providers/modules and manages HCP Terraform / Terraform Enterprise workspaces and runs.

<details>
<summary><strong>Plug-in Config (Docker JSON)</strong></summary>

```json
{
  "mcpServers": {
    "terraform": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "hashicorp/terraform-mcp-server"]
    }
  }
}
```
*(Pass `-e TFE_TOKEN` and `-e TFE_ADDRESS` inside `args` when connecting to HCP Terraform or Terraform Enterprise.)*

</details>

---

<a id="n8n-mcp"></a>
#### 11.4 `czlonkowski/n8n-mcp` — n8n Workflow Builder & Validator MCP
- **Repo:** https://github.com/czlonkowski/n8n-mcp.git
- **Type:** MCP Server (Docker Stdio or `npx`)
- **Capabilities:** Gives coding agents structured access to n8n node schemas, workflow validation, and live n8n instance creation/debugging.

<details>
<summary><strong>Plug-in Config (Docker JSON)</strong></summary>

```json
{
  "mcpServers": {
    "n8n-mcp": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "MCP_MODE=stdio",
        "-e",
        "LOG_LEVEL=error",
        "-e",
        "DISABLE_CONSOLE_OUTPUT=true",
        "ghcr.io/czlonkowski/n8n-mcp:latest"
      ]
    }
  }
}
```

</details>

---

<a id="semgrep-mcp"></a>
#### 11.5 `semgrep/mcp` — Official Semgrep Static Security Analysis MCP
- **Repo:** https://github.com/semgrep/mcp.git
- **Type:** MCP Server (`uvx` Stdio or Docker)
- **Capabilities:** Runs deterministic SAST vulnerability scans, hardcoded-secret checks, AST inspection, and custom Semgrep rule verification on agent-written code.

<details>
<summary><strong>Plug-in Config (`uvx` &amp; Docker JSON)</strong></summary>

**Option A — Lightweight Local (`uvx`):**
```json
{
  "mcpServers": {
    "semgrep": {
      "command": "uvx",
      "args": ["semgrep-mcp"]
    }
  }
}
```

**Option B — Sandboxed Docker:**
```json
{
  "mcpServers": {
    "semgrep": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "ghcr.io/semgrep/mcp"]
    }
  }
}
```

</details>

---

<a id="exa-mcp"></a>
#### 11.6 `exa-labs/exa-mcp-server` — Official Exa Neural Web & Code Search
- **Repo:** https://github.com/exa-labs/exa-mcp-server.git
- **Type:** MCP Server (Stdio via `npx` or Hosted Remote)
- **Capabilities:** Semantic neural web search, code context search, and clean page extraction built specifically for LLM research workflows.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "exa": {
      "command": "npx",
      "args": ["-y", "@exa-labs/exa-mcp-server"],
      "env": {
        "EXA_API_KEY": "YOUR_EXA_API_KEY"
      }
    }
  }
}
```

</details>

---

<a id="tavily-mcp"></a>
#### 11.7 `tavily-ai/tavily-mcp` — Official Tavily AI Search, Extract & Crawl
- **Repo:** https://github.com/tavily-ai/tavily-mcp.git
- **Type:** MCP Server (Stdio via `npx`)
- **Capabilities:** Real-time web search, structured URL extraction, site mapping, and documentation crawling tailored for AI agents.

<details>
<summary><strong>Plug-in Config (JSON)</strong></summary>

```json
{
  "mcpServers": {
    "tavily": {
      "command": "npx",
      "args": ["-y", "tavily-mcp"],
      "env": {
        "TAVILY_API_KEY": "YOUR_TAVILY_API_KEY"
      }
    }
  }
}
```

</details>

---

### 12. Official Registries & Curated Discovery Hubs

> [!NOTE]
> These 3 repositories are **registries and curated directories**—use them to discover, audit, and select additional MCP servers or Agent Skills rather than adding them directly to `mcpServers`.

<a id="mcp-registry"></a>
#### 12.1 `modelcontextprotocol/registry` — Official MCP Server Registry
- **Repo:** https://github.com/modelcontextprotocol/registry.git
- **Type:** Official Registry & Discovery API
- **Capabilities:** Canonical open registry for publishing and discovering verified community and vendor-maintained MCP servers across AI clients.

---

<a id="awesome-mcp-servers"></a>
#### 12.2 `punkpeye/awesome-mcp-servers` — 1,200+ Community MCP Servers
- **Repo:** https://github.com/punkpeye/awesome-mcp-servers.git
- **Type:** Curated Directory
- **Capabilities:** Categorized index covering 1,200+ production and experimental MCP servers across databases, cloud, DevOps, coding, media, and productivity.

---

<a id="voltagent-awesome-skills"></a>
#### 12.3 `VoltAgent/awesome-agent-skills` — 1,000+ Production Team Agent Skills
- **Repo:** https://github.com/VoltAgent/awesome-agent-skills.git
- **Type:** Curated Agent Skills Directory
- **Capabilities:** Aggregates 1,000+ vetted `SKILL.md` packs contributed by official engineering teams (Supabase, Stripe, Vercel, Cloudflare, Google Cloud, Firebase) and community authors.

---

## 🧠 Part 2: How to Plug In Agent Skills

Skills use **progressive disclosure**: the AI only sees each skill's `name` and `description` until it decides the task matches, then it reads the full `SKILL.md` instructions on demand.

### Installation Methods (CLI vs. Directory Discovery)

#### Method A — Universal CLI (`npx skills`)
Works across Antigravity, VS Code, VS Code Insiders, Cursor, Claude Code, Windsurf, Codex CLI, and Gemini CLI:
```bash
# Install to current project
npx skills add <owner>/<repo>

# Install globally across all projects
npx skills add <owner>/<repo> -g

# Target a specific platform/agent (examples: antigravity, github-copilot, cursor, claude-code, windsurf, codex, gemini-cli)
npx skills add <owner>/<repo> --agent github-copilot
npx skills add <owner>/<repo> --agent claude-code
```

#### Method B — GitHub CLI (`gh skill`)
```bash
gh skill install <owner>/<repo> <skill-name>
```

#### Method C — Manual Clone / Folder Discovery (Best for Auditing First)
Clone the repository locally, audit `SKILL.md` + `scripts/`, and place the skill folder into your **chosen platform's native discovery directory**:

| Platform | Workspace (Project / Repo) Path | Global (User Machine) Path | Notes / External Mapping |
| :--- | :--- | :--- | :--- |
| **Antigravity** | `.agents/skills/<skill-name>/SKILL.md` | `~/.gemini/config/skills/<skill-name>/SKILL.md` | Supports `.agents/skills.json` external path mapping |
| **VS Code &amp; VS Code Insiders** | `.github/skills/<skill-name>/SKILL.md` | `~/.copilot/skills/<skill-name>/SKILL.md` | Dynamically loaded by Copilot Agent Mode &amp; `/` commands |
| **Cursor** | `.cursor/skills/<skill-name>/SKILL.md` *(or `.agents/skills/`)* | `~/.cursor/skills/` *(or `~/.agents/skills/`)* | Also cross-reads `.claude/skills/` |
| **Claude Code** | `.claude/skills/<skill-name>/SKILL.md` | `~/.claude/skills/<skill-name>/SKILL.md` | Works standalone or inside `.claude-plugin/` |
| **Windsurf** | `.windsurf/skills/<skill-name>/SKILL.md` | `~/.codeium/windsurf/skills/<skill-name>/SKILL.md` | Pair with `.windsurfrules` for always-on guardrails |
| **Gemini CLI** | `.agents/skills/<skill-name>/SKILL.md` | Managed via `gemini skills install` | Also integrates with `gemini extensions` |
| **OpenAI Codex CLI** | `.codex/skills/<skill-name>/SKILL.md` *(or `.agents/skills/`)* | `~/.codex/skills/` *(or `~/.agents/skills/`)* | Pair with `AGENTS.md` |
| **Cline / Roo Code** | `.roo/skills/<skill-name>/SKILL.md` | `~/.roo/skills/<skill-name>/SKILL.md` | Pair with `.clinerules` / `.roorules` |
| **OpenCode** | `.agents/skills/<skill-name>/SKILL.md` | `~/.config/opencode/skills/<skill-name>/SKILL.md` | Pair with `AGENTS.md` |
| **Claude Desktop** | N/A | N/A | Export `SKILL.md` content as a Project prompt document |

<details>
<summary><strong>Using `.agents/skills.json` to Point to Any Cloned Skills Folder</strong></summary>

```json
{
  "entries": [
    {
      "path": "vendor/my-skills-repo/skills",
      "exclude": ["experimental-.*"]
    }
  ]
}
```

</details>

---

### Standard `SKILL.md` Anatomy

If you are creating a custom skill (for example, wrapping `speedyapply/JobSpy` or team guidelines), every skill requires a folder with `SKILL.md`:

```text
.agents/skills/my-skill/
├── SKILL.md          # Required: YAML frontmatter (name, description) + step-by-step instructions
├── scripts/          # Optional: executable helper scripts
├── references/       # Optional: detailed docs loaded only when needed
└── examples/         # Optional: sample inputs/outputs
```

```markdown
---
name: my-skill
description: >-
  Clear third-person trigger describing WHAT this skill does and WHEN the AI should activate it.
---

# My Skill Title

1. Run [helper.py](./scripts/helper.py) with the target input.
2. Verify output before replying to the user.
```

---

### Skills Repositories & Hybrid Skill Installers

<a id="appllama-skills"></a>
#### 1. `Appllama/appllama-skills` — Native-Quality Mobile App Skills
- **Repo:** https://github.com/Appllama/appllama-skills.git
- **Focus:** Teaches AI agents React Native / Expo UI & architectural patterns modeled after top-grossing mobile apps.

```bash
# Install via Skills CLI
npx skills@latest add Appllama/appllama-skills

# Or clone manually
git clone https://github.com/Appllama/appllama-skills.git
```

---

<a id="code-review-skill"></a>
#### 2. `awesome-skills/code-review-skill` — Multi-Language Code Review Playbook
- **Repo:** https://github.com/awesome-skills/code-review-skill.git
- **Focus:** Systematic security, architecture, and performance code reviews across TypeScript, React, Vue, Go, Rust, Java, and more.

```bash
# Install to project
npx skills add awesome-skills/code-review-skill

# Install globally
npx skills add awesome-skills/code-review-skill -g

# Or clone manually into your skills directory
git clone https://github.com/awesome-skills/code-review-skill.git
```

---

<a id="agentic-awesome-skills"></a>
#### 3. `sickn33/agentic-awesome-skills` — 3,000+ Community Agent Skills & Plugins
- **Repo:** https://github.com/sickn33/agentic-awesome-skills.git
- **Focus:** Massive curated catalog of `SKILL.md` workflows and plugin bundles covering debugging, architecture, DevOps, security, testing, and product design.

```bash
# Option 1: Install via Skills CLI
npx skills add sickn33/agentic-awesome-skills

# Option 2: Install ONE specific skill selectively (recommended over loading thousands)
npx -y skills add https://github.com/sickn33/agentic-awesome-skills/tree/main/plugins/agentic-awesome-skills-claude/skills/<skill-name> --agent claude-code

# Option 3: Clone and cherry-pick individual skill folders after inspecting them
git clone https://github.com/sickn33/agentic-awesome-skills.git
```

> [!WARNING]
> **Security Tip:** Always inspect `SKILL.md` and any bundled `scripts/` in large community skill packs before copying them into an active workspace.

---

<a id="agentskills-spec"></a>
#### 4. `agentskills/agentskills` — Open `SKILL.md` Specification & Standard Hub
- **Repo:** https://github.com/agentskills/agentskills.git
- **Focus:** The open Agent Skills specification (`agentskills.io`) defining progressive disclosure, YAML frontmatter rules, and cross-platform skill portability.

---

<a id="anthropics-skills"></a>
#### 5. `anthropics/skills` — Official Anthropic Reference Skills
- **Repo:** https://github.com/anthropics/skills.git
- **Focus:** Canonical document-processing (`pdf`, `docx`, `pptx`, `xlsx`), frontend design, and skill-authoring reference skills maintained by Anthropic.

```bash
npx skills add anthropics/skills
```

---

<a id="openai-skills"></a>
#### 6. `openai/skills` — Official OpenAI Codex Skills Catalog
- **Repo:** https://github.com/openai/skills.git
- **Focus:** Official OpenAI Codex / cross-agent `SKILL.md` catalog covering modular scripts, workflows, and engineering automations.

```bash
npx skills add openai/skills
```

---

<a id="vercel-labs-skills"></a>
#### 7. `vercel-labs/skills` — Universal `npx skills` CLI & Vercel Agent Skills
- **Repo:** https://github.com/vercel-labs/skills.git
- **Focus:** Powers the universal `npx skills` installer CLI alongside Vercel's official React, Next.js, and Web Interface Guidelines skill packs (`vercel-labs/agent-skills`).

```bash
npx skills add vercel-labs/agent-skills
```

---

<a id="awesome-copilot"></a>
#### 8. `github/awesome-copilot` — Official GitHub Copilot & Agent Skills Collection
- **Repo:** https://github.com/github/awesome-copilot.git
- **Focus:** Official GitHub community collection of custom instructions, `.agent.md` personas, `SKILL.md` packs, hooks, and plugins for VS Code / Copilot & cross-agent workflows.

```bash
npx skills add github/awesome-copilot
```

---

<a id="superpowers-skills"></a>
#### 9. `obra/superpowers` — Agentic Engineering Methodology (TDD & Debugging)
- **Repo:** https://github.com/obra/superpowers.git
- **Focus:** High-discipline software engineering skill framework enforcing Socratic brainstorming, strict red-green-refactor TDD, 4-phase root-cause debugging, and subagent-driven plans.

```bash
# Universal Skills CLI
npx skills add obra/superpowers

# Or Claude Code Plugin
claude plugin install superpowers@claude-plugins-official
```

---

<a id="mattpocock-skills"></a>
#### 10. `mattpocock/skills` — Practical Engineering Skill Chains
- **Repo:** https://github.com/mattpocock/skills.git
- **Focus:** Composable day-to-day engineering skills (`grill-me`, `to-spec`, `to-tickets`, `tdd`) designed for structured production building instead of ad-hoc prompting.

```bash
npx skills@latest add mattpocock/skills
```

---

<a id="gstack-skills"></a>
#### 11. `garrytan/gstack` — AI Engineering Team Roles & Release Ops
- **Repo:** https://github.com/garrytan/gstack.git
- **Focus:** Opinionated role-based engineering skills (CEO, Designer, Engineering Manager, QA, Release Manager) with destructive-command guards and evidence-backed PR reviews.

```bash
git clone https://github.com/garrytan/gstack.git
```

---

<a id="ui-ux-pro-max-skill"></a>
#### 12. `nextlevelbuilder/ui-ux-pro-max-skill` — Multi-Stack UI/UX Design Intelligence
- **Repo:** https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git
- **Focus:** Production UI/UX design guidelines (typography, color palettes, responsive layouts, and design systems) across React, Next.js, Vue, Tailwind, and SwiftUI.

```bash
npx skills add nextlevelbuilder/ui-ux-pro-max-skill
```

---

<a id="trailofbits-skills"></a>
#### 13. `trailofbits/skills` — Security Auditing, Fuzzing & Patch Verification Skills
- **Repo:** https://github.com/trailofbits/skills.git
- **Focus:** AppSec & vulnerability-research skills by Trail of Bits covering code auditing, regression hunting, patch verification, fuzzing harnesses, and constant-time checks.

```bash
npx skills add trailofbits/skills
```

---

#### 14. Hybrid Repositories That Also Ship Skills
Don't forget that these MCP repositories also include installable Skills:
- **`stripe/ai`**: `npx skills add stripe/ai`
- **`every-app/open-seo`**: `npx skills add https://github.com/every-app/open-seo/tree/main/plugins/openseo/skills`
- **`superdesigndev/treg`**: `npx skills add superdesigndev/treg`
- **`IvanMurzak/Unity-MCP`**: `npx skills add IvanMurzak/Unity-MCP`
- **`laaielichter/Reverseport`**: `npx reverseport setup` (installs both MCP + companion Skill)

---

## 📦 Part 3: How to Bundle MCP + Skills as a Plugin

Instead of scattering MCP servers and Skills separately, **Plugins** package everything into one toggleable unit. Because every AI platform uses its own manifest and folder convention, **always generate the plugin layout matching the platform selected in Step 0**.

<a id="platform-native-plugin-blueprints"></a>
### Platform-Native Plugin Blueprints

#### 1. Antigravity (`plugins/<name>/` or `~/.gemini/config/plugins/<name>/`)

```text
.agents/plugins/web-research-kit/       # Or ~/.gemini/config/plugins/web-research-kit/
├── plugin.json           # Required manifest declaring the plugin
├── mcp_config.json       # Optional: MCP servers ("mcpServers") active when enabled
├── hooks.json            # Optional: lifecycle hooks (must live at plugin root)
├── rules/
│   └── AGENTS.md         # Optional: always-on rules when plugin is active
└── skills/
    └── deep-scrape/
        └── SKILL.md      # Optional: workflow runbook teaching the AI how to use the MCP
```

<details>
<summary><strong>Example Antigravity `plugin.json` + `mcp_config.json` + `plugins.json`</strong></summary>

**`plugins/web-research-kit/plugin.json`:**
```json
{
  "name": "web-research-kit",
  "displayName": "Web Research Kit",
  "description": "Combines Playwright, Firecrawl, and Context7 MCP servers with scraping workflow skills.",
  "version": "1.0.0"
}
```

**`plugins/web-research-kit/mcp_config.json`:**
```json
{
  "mcpServers": {
    "web-research-kit-playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    },
    "web-research-kit-context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"]
    }
  }
}
```

**`.agents/plugins.json` (register plugins stored in custom repo folders):**
```json
{
  "entries": [
    {
      "path": "plugins"
    }
  ]
}
```

</details>

#### 2. VS Code &amp; VS Code Insiders (`.github/` + `.vscode/mcp.json` or User `Code [- Insiders]/User/mcp.json`)

```text
<project-root>/
├── .vscode/
│   └── mcp.json                        # Native VS Code MCP ("servers" + "type" + "inputs")
└── .github/
    ├── copilot-instructions.md         # Workspace always-on rules
    ├── plugin/
    │   └── plugin.json                 # Agent plugin manifest (when packaging as a plugin)
    ├── agents/
    │   └── web-researcher.agent.md     # Custom Copilot Agent definition
    └── skills/
        └── deep-scrape/
            └── SKILL.md                # Workspace skill (or ~/.copilot/skills/ for Global)
```

<details>
<summary><strong>Example VS Code / VS Code Insiders `.vscode/mcp.json` (with secure `inputs`)</strong></summary>

```json
{
  "inputs": [
    {
      "id": "FIRECRAWL_API_KEY",
      "type": "promptString",
      "description": "Firecrawl API Key (stored in VS Code SecretStorage)",
      "password": true
    }
  ],
  "servers": {
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    },
    "firecrawl": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "firecrawl-mcp@latest"],
      "env": {
        "FIRECRAWL_API_KEY": "${input:FIRECRAWL_API_KEY}"
      }
    }
  }
}
```

*For Global user scope, write the exact same `"servers"` + `"inputs"` JSON into `Code/User/mcp.json` (VS Code) or `Code - Insiders/User/mcp.json` (VS Code Insiders) and place skills in `~/.copilot/skills/<skill-name>/SKILL.md`.*

</details>

#### 3. Claude Code (`.claude-plugin/`) &amp; Cursor (`.cursor-plugin/`)

```text
# Claude Code Plugin Layout             # Cursor Plugin Layout
my-plugin/                              my-plugin/
├── .claude-plugin/                     ├── .cursor-plugin/
│   └── plugin.json                     │   └── plugin.json
├── .mcp.json         ("mcpServers")    ├── .mcp.json         ("mcpServers")
├── skills/<name>/SKILL.md              ├── skills/<name>/SKILL.md
├── commands/*.md                       ├── commands/*.md
├── agents/*.md                         ├── agents/*.md
└── hooks/                              └── .cursor/rules/*.mdc
```

#### 4. Platforms Without a Standalone Plugin Manifest (Windsurf, Codex CLI, Gemini CLI, Cline / Roo Code, OpenCode, Claude Desktop)

When the user selects a platform without a standalone plugin manifest, **the AI decomposes the plugin bundle automatically into that platform's native primitives**:
- **Windsurf**: Merge MCP into `~/.codeium/windsurf/mcp_config.json`, copy skills to `.windsurf/skills/` (or `~/.codeium/windsurf/skills/`), and append guardrails to `.windsurfrules`.
- **OpenAI Codex CLI**: Merge `[mcp_servers.<name>]` blocks into `~/.codex/config.toml` or `.codex/config.toml`, copy skills to `.codex/skills/` (or `.agents/skills/`), and document rules in `AGENTS.md`.
- **Gemini CLI**: Merge `"mcpServers"` into `~/.gemini/settings.json` (or `.gemini/settings.json`), and package/link extensions via `gemini extensions` (`gemini-extension.json`) + `gemini skills`.
- **Cline / Roo Code**: Merge MCP into extension MCP settings JSON, copy skills to `.roo/skills/` (or `~/.roo/skills/`), and add rules to `.clinerules` / `.roorules`.
- **OpenCode**: Merge `"mcp"` into `opencode.json` (or `~/.config/opencode/opencode.json`), copy skills to `~/.config/opencode/skills/`, and add rules to `AGENTS.md`.
- **Claude Desktop**: Merge `"mcpServers"` into `claude_desktop_config.json`, and offer to save the workflow instructions as a Markdown file the user can attach to a Claude Project.

> [!IMPORTANT]
> **Naming Guardrail:** MCP server names share a global namespace across all enabled plugins. Prefix server names inside a plugin (e.g., `web-research-kit-playwright`) to avoid collisions.

### Ready-to-Use Stack Presets (Copy & Merge)

<details>
<summary><strong>Preset A — Full-Stack Coding & Docs Stack</strong> (Context7 + Codebase Memory + ast-grep + Repomix + MarkItDown + DesktopCommander)</summary>

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"]
    },
    "codebase-memory-mcp": {
      "command": "npx",
      "args": ["-y", "codebase-memory-mcp"]
    },
    "ast-grep": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/ast-grep/ast-grep-mcp", "ast-grep-server"]
    },
    "repomix": {
      "command": "npx",
      "args": ["-y", "repomix", "--mcp"]
    },
    "markitdown": {
      "command": "uvx",
      "args": ["markitdown-mcp"]
    },
    "desktop-commander": {
      "command": "npx",
      "args": ["-y", "@wonderwhy-er/desktop-commander@latest"]
    }
  }
}
```

</details>

<details>
<summary><strong>Preset B — Web Research & Browser QA Stack</strong> (Playwright + Chrome DevTools + Firecrawl + Basic Memory)</summary>

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    },
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest"]
    },
    "firecrawl": {
      "command": "npx",
      "args": ["-y", "firecrawl-mcp@latest"],
      "env": {
        "FIRECRAWL_API_KEY": "fc-YOUR_API_KEY"
      }
    },
    "basic-memory": {
      "command": "uvx",
      "args": ["basic-memory", "mcp"]
    }
  }
}
```

</details>

<details>
<summary><strong>Preset I — Full-Stack SaaS, DB & DevOps Stack</strong> (Supabase + Postgres Pro + shadcn/ui + Sentry + Semgrep + Kubernetes + Terraform)</summary>

```json
{
  "mcpServers": {
    "supabase": {
      "type": "http",
      "url": "https://mcp.supabase.com/mcp"
    },
    "sentry": {
      "type": "http",
      "url": "https://mcp.sentry.dev/mcp"
    },
    "shadcn": {
      "command": "npx",
      "args": ["shadcn@latest", "mcp"]
    },
    "semgrep": {
      "command": "uvx",
      "args": ["semgrep-mcp"]
    },
    "kubernetes": {
      "command": "npx",
      "args": ["-y", "kubernetes-mcp-server@latest"]
    },
    "terraform": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "hashicorp/terraform-mcp-server"]
    }
  }
}
```

</details>

---

## 🛠️ Part 4: Build & Debug MCP Servers (SDKs, Inspector & Spec)

> [!IMPORTANT]
> The 5 repositories below are **not** pluggable `mcpServers` entries—they are **developer tools, language SDKs, and the core protocol spec** used to *build*, *test*, and *debug* custom MCP servers.

<a id="mcp-inspector"></a>
### 4.1 `modelcontextprotocol/inspector` — Visual & CLI MCP Debugger ("Postman for MCP")
- **Repo:** https://github.com/modelcontextprotocol/inspector.git
- **Type:** MCP DevTool (Run via `npx`, do not add to `mcp_config.json`)
- **Usage:** Test tools, resources, prompts, and transports interactively in a browser UI, TUI, or CI-friendly CLI.

```bash
# Launch Web UI against a Node/TS MCP server
npx @modelcontextprotocol/inspector node path/to/server/index.js

# Launch Web UI against a Python/uvx MCP server
npx @modelcontextprotocol/inspector uvx mcp-server-fetch

# Launch interactive Web UI without an initial target
npx @modelcontextprotocol/inspector

# Headless CLI inspection (great for AI verification)
npx @modelcontextprotocol/inspector --cli node path/to/server/index.js --method tools/list
```

---

<a id="mcp-typescript-sdk"></a>
### 4.2 `modelcontextprotocol/typescript-sdk` — Official TypeScript / JS SDK
- **Repo:** https://github.com/modelcontextprotocol/typescript-sdk.git
- **Type:** MCP SDK (Node.js, Bun, Deno)

```bash
# Modular v2 packages (recommended for new projects)
npm install @modelcontextprotocol/server @modelcontextprotocol/client

# Unified SDK package
npm install @modelcontextprotocol/sdk
```

---

<a id="mcp-python-sdk"></a>
### 4.3 `modelcontextprotocol/python-sdk` — Official Python SDK (FastMCP & CLI)
- **Repo:** https://github.com/modelcontextprotocol/python-sdk.git
- **Type:** MCP SDK (`uv` or `pip`)

```bash
# Recommended with uv (includes mcp dev / mcp run / mcp install CLI helpers)
uv add "mcp[cli]"

# Or with pip
pip install "mcp[cli]"
```

---

<a id="mcp-csharp-sdk"></a>
### 4.4 `modelcontextprotocol/csharp-sdk` — Official C# / .NET SDK
- **Repo:** https://github.com/modelcontextprotocol/csharp-sdk.git
- **Type:** MCP SDK (.NET / NuGet)

```bash
dotnet add package ModelContextProtocol
```

---

<a id="mcp-core-spec"></a>
### 4.5 `modelcontextprotocol/modelcontextprotocol` — Core Specification & Schema Hub
- **Repo:** https://github.com/modelcontextprotocol/modelcontextprotocol.git
- **Type:** Protocol Specification & Documentation
- **Purpose:** Authoritative JSON-RPC message schemas, Stdio & Streamable HTTP transport specifications, OAuth authorization specs, and architecture guidelines for AI agents and SDK authors.

---

## 🧩 Part 5: Installed Ecosystem Inventory (38 Plugins, 31 MCPs, 796 Skills)

> [!NOTE]
> This section documents the **verified local Antigravity environment** (`~/.gemini/config/plugins/`, `~/.gemini/antigravity/builtin/`, and `~/.agents/skills/`): **37 installed plugins + 1 built-in plugin (`swarm`)**, **31 bundled MCP server entries**, **328 plugin-bundled skills**, **15 plugin subagents**, **17 built-in skills**, and **451 global user skills** (**796 skills total**).

<a id="installed-plugins-catalog"></a>
### 5.1 Installed Antigravity Plugins & Bundled MCPs (37 Installed + 1 Built-in)

| Plugin Directory | Display Name | Bundled MCP Servers | Skills | Agents | Source / Homepage |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `android-cli-plugin` | Android CLI | — | 2 | 0 | Built-in / Bundled |
| `anydo` | Any.do | `anydo` (HTTP) | 0 | 0 | [https://www.any.do/](https://www.any.do/) |
| `atlassian-twg-cli` | Atlassian Teamwork Graph CLI | — | 1 | 0 | [atlassian-labs/twg-plugins](https://github.com/atlassian-labs/twg-plugins) |
| `canva` | Canva | `canva` (HTTP) | 7 | 0 | [canva-sdks/canva-skills](https://github.com/canva-sdks/canva-skills) |
| `chemistry` | Chemistry | — | 14 | 0 | Built-in / Bundled |
| `chrome-devtools-plugin` | Chrome DevTools | — | 6 | 0 | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| `cloudflare` | Cloudflare | `cloudflare` (HTTP) | 24 | 0 | [cloudflare/skills](https://github.com/cloudflare/skills) |
| `data-agent-kit-plugin` | Data Agent Kit | `dak-notebook` (Stdio)<br>`dak-data-agent-kit` (Stdio)<br>`dak-alloydb` (Stdio)<br>`dak-composer` (Stdio)<br>`dak-spark` (Stdio)<br>`dak-bigquery` (Stdio)<br>`dak-dataform` (Stdio)<br>`dak-bigtable-data` (Stdio)<br>`dak-bigtable` (Stdio)<br>`dak-cloudsql` (Stdio)<br>`dak-gcs` (Stdio)<br>`dak-dataflow` (Stdio)<br>`dak-kc` (Stdio)<br>`dak-spanner` (Stdio) | 41 | 0 | [GoogleCloudPlatform/data-agent-kit-plugin](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin) |
| `docusign` | Docusign | — | 3 | 0 | [https://developers.docusign.com](https://developers.docusign.com) |
| `egm` | Elephant-Goldfish Model | — | 7 | 10 | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) |
| `figma` | Figma | `figma` (HTTP) | 18 | 0 | [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide) |
| `firebase` | Firebase | — | 13 | 1 | [firebase/agent-skills](https://github.com/firebase/agent-skills) |
| `flutter` | Dart and Flutter | `dart-mcp-server` (Stdio) | 25 | 1 | [flutter/agent-plugins](https://github.com/flutter/agent-plugins) |
| `gcalendar` | Google Calendar | — | 1 | 0 | Built-in / Bundled |
| `gdocs` | Google Docs | — | 1 | 0 | Built-in / Bundled |
| `gdrive` | Google Drive | — | 1 | 0 | Built-in / Bundled |
| `gemini-api` | Gemini API | `gemini-api-docs` (HTTP) | 5 | 0 | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) |
| `genomics` | Genomics | — | 18 | 0 | Built-in / Bundled |
| `gmail` | Gmail | — | 1 | 0 | Built-in / Bundled |
| `google-antigravity-sdk` | Google Antigravity SDK | — | 1 | 0 | Built-in / Bundled |
| `google-cloud-developer` | Google Cloud Developer | `developer-knowledge` (HTTP) | 5 | 0 | [google/skills](https://github.com/google/skills) |
| `google-developer-knowledge` | Google Developer Knowledge | `knowledge` (HTTP) | 1 | 0 | [https://developers.google.com/knowledge](https://developers.google.com/knowledge) |
| `google-health-developer` | Google Health Developer | `HealthDevelopers` (HTTP) | 0 | 0 | [https://developers.google.com/health/mcp](https://developers.google.com/health/mcp) |
| `google-home-developer` | Google Home Developer | `HomeDevelopers` (HTTP) | 0 | 0 | [https://developers.home.google.com/mcp/developer](https://developers.home.google.com/mcp/developer) |
| `google_maps_platform` | Google Maps Platform | — | 0 | 0 | Built-in / Bundled |
| `granola` | Granola | `granola` (HTTP) | 0 | 0 | [granola-inc/granola-plugin](https://github.com/granola-inc/granola-plugin) |
| `gsheets` | Google Sheets | — | 1 | 0 | Built-in / Bundled |
| `gslides` | Google Slides | — | 1 | 0 | Built-in / Bundled |
| `invideo` | invideo | `invideo` (HTTP) | 11 | 0 | [invideoio/skills](https://github.com/invideoio/skills) |
| `kling-ai` | Kling AI | `kling-ai` (HTTP) | 3 | 0 | [klingai-dev/antigravity-plugin](https://github.com/klingai-dev/antigravity-plugin) |
| `mass-spectrometry` | Mass Spectrometry | — | 13 | 0 | Built-in / Bundled |
| `modern-web-guidance-plugin` | Modern Web Guidance | — | 2 | 0 | [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) |
| `robotics` | Robotics | — | 26 | 0 | Built-in / Bundled |
| `science-overview` | Science Overview | — | 1 | 0 | Built-in / Bundled |
| `scientific-literature` | Scientific Literature | `citations_viewer_mcp` (Stdio)<br>`dataset_viewer` (Stdio) | 19 | 0 | Built-in / Bundled |
| `structural-biology` | Structural Biology | `structure_viewer_mcp` (Stdio) | 16 | 0 | Built-in / Bundled |
| `vercel-plugin` | Vercel | `vercel` (HTTP) | 40 | 3 | [vercel/vercel-plugin](https://github.com/vercel/vercel-plugin) |
| `swarm (built-in)` | Swarm | — | 0 | 0 | Built-in / Bundled |

<details>
<summary><strong>Remote Streamable HTTP Plugin MCP Endpoints (For Any MCP Client)</strong></summary>

*Note: Several hosted endpoints (`anydo`, `canva`, `cloudflare`, `figma`, `granola`, `invideo`, `kling-ai`, `vercel`) require OAuth sign-in via the Antigravity Plugins Manager or your client's OAuth flow.*

```json
{
  "mcpServers": {
    "anydo": { "url": "https://mcp.any.do/mcp" },
    "canva": { "url": "https://mcp.canva.com/mcp" },
    "cloudflare": { "url": "https://mcp.cloudflare.com/mcp" },
    "figma": { "url": "https://mcp.figma.com/mcp" },
    "vercel": { "url": "https://mcp.vercel.com" },
    "granola": { "url": "https://mcp.granola.ai/mcp" },
    "invideo": { "url": "https://mcp.invideo.io/mcp/antigravity" },
    "kling-ai": { "url": "https://kling.ai/mcp/plugin" },
    "gemini-api-docs": { "url": "https://gemini-api-docs-mcp.dev" },
    "google-developer-knowledge": { "url": "https://developerknowledge.googleapis.com/mcp" },
    "google-health-developers": { "url": "https://healthdevelopers.googleapis.com/mcp" },
    "google-home-developers": { "url": "https://homedevelopers.googleapis.com/mcp" }
  }
}
```

</details>

### 5.2 Built-in Antigravity Skills (17)

`agy-customizations`, `antigravity_guide`, `automation`, `conversations`, `generative_ui`, `mcp-app-development`, `migrate-agent-settings`, `migrate-workflows`, `native_swarm`, `native_swarm_coordination`, `permissioned-github`, `plugin`, `run-workflow`, `swarm_monitor`, `swarm_narrator`, `swarm_pane`, `ui-plugin-navigation`

<a id="user-skills-library"></a>
### 5.3 Global User Skills Library (`~/.agents/skills/` — 451 Skills)

Install open-source skill packs like `microsoft/azure-skills` (27 skills) via `npx skills add microsoft/azure-skills`, or browse all **451 installed skills** below by category:

<details>
<summary><strong>Cloud, Azure, GCP, AWS &amp; Infra</strong> (37 skills)</summary>

`airunway-aks-setup`, `appinsights-instrumentation`, `aws-solution-architect`, `azure-ai`, `azure-aigateway`, `azure-cloud-architect`, `azure-cloud-migrate`, `azure-compliance`, `azure-compute`, `azure-cost`, `azure-deploy`, `azure-diagnostics`, `azure-enterprise-infra-planner`, `azure-hosted-copilot-sdk`, `azure-kubernetes`, `azure-kusto`, `azure-messaging`, `azure-prepare`, `azure-quotas`, `azure-rbac`, `azure-reliability`, `azure-resource-lookup`, `azure-resource-visualizer`, `azure-storage`, `azure-upgrade`, `azure-validate`, `cloudflare-security-audit`, `docker-development`, `entra-agent-id`, `entra-app-registration`, `gcp-cloud-architect`, `helm-chart-builder`, `hf-cloud-aws-context-discovery`, `kubernetes-operator`, `microsoft-foundry`, `sshepherd`, `terraform-patterns`

</details>

<details>
<summary><strong>Security, Fuzzing, Crypto &amp; Audits</strong> (47 skills)</summary>

`007`, `address-sanitizer`, `aflpp`, `ai-security`, `algorand-vulnerability-scanner`, `atheris`, `bumblebee`, `cairo-vulnerability-scanner`, `cargo-fuzz`, `cloud-security`, `codeql`, `constant-time-testing`, `cosmos-vulnerability-scanner`, `cred-omega`, `cyber-audit`, `entry-point-analyzer`, `env-secrets-manager`, `firebase-apk-scanner`, `fuzzing-dictionary`, `fuzzing-obstacles`, `information-security-manager-iso27001`, `insecure-defaults`, `kali-mcp-workbench`, `libafl`, `libfuzzer`, `mermaid-to-proverif`, `ossfuzz`, `owasp-security`, `red-team`, `reverse-shell-engineering`, `ruzzy`, `sarif-parsing`, `seatbelt-sandboxer`, `secrets-vault-manager`, `security`, `security-guidance`, `security-pen-testing`, `semgrep`, `senior-security`, `skill-security-auditor`, `solana-vulnerability-scanner`, `substrate-vulnerability-scanner`, `threat-detection`, `token-integration-analyzer`, `ton-vulnerability-scanner`, `wycheproof`, `yara-rule-authoring`

</details>

<details>
<summary><strong>Compliance, Legal, Risk &amp; Quality (ISO/SOC2/GDPR/FDA)</strong> (51 skills)</summary>

`a11y-audit`, `ai-act-readiness`, `aims-audit`, `audit-augmentation`, `audit-prep-assistant`, `audit-skills`, `business-investment-advisor`, `capa-officer`, `capacity-planner`, `ceo-advisor`, `cfo-advisor`, `chief-ai-officer-advisor`, `chief-customer-officer-advisor`, `chief-data-officer-advisor`, `chro-advisor`, `ciso-advisor`, `ciso-review`, `cmo-advisor`, `compliance-os`, `compliance-readiness`, `coo-advisor`, `cpo-advisor`, `cro-advisor`, `cto-advisor`, `data-quality-auditor`, `dependency-auditor`, `eu-ai-act-specialist`, `fda-consultant-specialist`, `fda-qsr-audit-prep`, `gdpr-audit-prep`, `gdpr-dsgvo-expert`, `general-counsel-advisor`, `guidelines-advisor`, `isms-audit-expert`, `iso13485-audit-prep`, `iso27001-audit-prep`, `iso42001-specialist`, `mdr-745-specialist`, `patent`, `production-audit`, `qms-audit-expert`, `quality-documentation-manager`, `quality-manager-qmr`, `quality-manager-qms-iso13485`, `regulatory-affairs-head`, `risk-management-specialist`, `skill-audit`, `soc2-audit-prep`, `soc2-compliance`, `vpe-advisor`, `wp-site-health-auditor`

</details>

<details>
<summary><strong>Testing, QA, Browser &amp; Observability</strong> (27 skills)</summary>

`android-ui-journey-testing`, `api-test-suite-builder`, `browserstack`, `chaos-engineering`, `chrome-mcp-troubleshooting`, `coverage`, `coverage-analysis`, `diagnose-android-overheating`, `fix`, `focused-fix`, `fp-check`, `full-page-screenshot`, `generate`, `lambdatest-agent-skills`, `migrate`, `mock-hunter`, `mutation-testing`, `property-based-testing`, `pw`, `report`, `ship-gate`, `skill-tester`, `stress-test`, `test-guard`, `testing-handbook-generator`, `testrail`, `vibecode-production-qa-validator`

</details>

<details>
<summary><strong>Frontend, Mobile, Markstream &amp; UI/Docs</strong> (25 skills)</summary>

`apple-hig-expert`, `content-humanizer`, `demo-video`, `email-template-builder`, `landing`, `libreoffice`, `markdown-html-orchestrator`, `markstream-angular`, `markstream-custom-components`, `markstream-install`, `markstream-migration`, `markstream-nuxt`, `markstream-react`, `markstream-svelte`, `markstream-vue`, `markstream-vue2`, `markstream-vue2-cli`, `markstream-vue2-vite`, `md-document`, `md-review`, `md-slides`, `modellix`, `pptx-deck-creation`, `ui-design-system`, `uizze-ui-research`

</details>

<details>
<summary><strong>Workflow, n8n, Git, DevOps &amp; Databases</strong> (54 skills)</summary>

`anywrite`, `api-design-reviewer`, `apple-container`, `ci-cd-pipeline-builder`, `clean-code-guard`, `code-maturity-assessor`, `code-to-prd`, `code-tour`, `codebase-onboarding`, `database-designer`, `database-schema-designer`, `docs`, `docs-guard`, `feature-tracking`, `gh-cli`, `git-cleanup`, `git-worktree-manager`, `incident-commander`, `incident-response`, `karpathy-coder`, `lore`, `migration-architect`, `minimalist`, `modern-python`, `monorepo-navigator`, `n8n-agents`, `n8n-binary-and-data`, `n8n-code-tool`, `n8n-error-handling`, `n8n-multi-instance`, `n8n-subworkflows`, `observability-designer`, `ontoly-software-graph`, `performance-profiler`, `post-mortem`, `postgres-readonly-queries`, `postmortem`, `pr-review-expert`, `runbook-generator`, `rust-review`, `saas-scaffolder`, `slo-architect`, `sql-database-assistant`, `strict-api`, `stripe-integration-expert`, `tc-tracker`, `tech-debt-tracker`, `trailmark`, `trailmark-structural`, `trailmark-summary`, `using-n8n-mcp-skills`, `woo-guard`, `wp-guard`, `zero-hallucination-coder`

</details>

<details>
<summary><strong>AI Agents, MCP, Prompts &amp; Research</strong> (69 skills)</summary>

`adversarial-reviewer`, `agent-decision-receipts`, `agent-designer`, `agent-harness`, `agent-protocol`, `agent-workflow-designer`, `agenthub`, `ask-copilot`, `auto-research`, `autoresearch-agent`, `bdistill-behavioral-xray`, `c-level-agents`, `c-review`, `caio-review`, `cco-review`, `cdo-review`, `cfo-review`, `clinical-research`, `cmo-review`, `collab-proof`, `context-engine`, `cpo-review`, `cro-review`, `cross-eval`, `cto-review`, `designing-workflow-skills`, `ditto`, `eval`, `extract`, `gc-review`, `gemini-deep-research`, `graph-evolution`, `grok-build`, `knowledge-ops`, `litreview`, `llm-cost-optimizer`, `llm-wiki`, `market-research`, `marketing-context`, `mcp-server-builder`, `named-persona-adversarial-review`, `nika`, `nyx`, `optim-agent`, `product-decision-agent`, `product-research`, `promote`, `prompt-engineer-toolkit`, `prompt-governance`, `rag-architect`, `reflect`, `remember`, `research`, `research-finance`, `research-ops-skills`, `research-summarizer`, `review`, `sample-skill`, `self-eval`, `self-improving-agent`, `senior-prompt-engineer`, `syllabus`, `tech-stack-evaluator`, `universal-scraping-architect`, `ux-researcher-designer`, `vector-forge`, `vpe-review`, `workflow-builder`, `write-a-skill`

</details>

<details>
<summary><strong>Product, Growth, Marketing, Finance &amp; Executive</strong> (141 skills)</summary>

`ad-campaign-analyzer`, `aeo`, `agile-product-owner`, `ai-engineering-toolkit`, `andreessen`, `arquiteto-de-empresa`, `atlassian-admin`, `atlassian-templates`, `behuman`, `board`, `board-deck-builder`, `board-meeting`, `board-prep`, `boardroom`, `brief`, `business-growth-skills`, `business-operations-skills`, `c-level-skills`, `campaign-analytics`, `capture`, `caveman`, `challenge`, `change-management`, `changelog-generator`, `channel-economics`, `chief-of-staff`, `claude-coach`, `commercial-forecaster`, `commercial-policy`, `commercial-skills`, `company-os`, `competitive-intel`, `competitive-teardown`, `competitor-ad-intelligence`, `confluence-expert`, `content-production`, `contract-and-proposal-writer`, `crypto-protocol-diagram`, `cs-onboard`, `culture-architect`, `customer-success-manager`, `deal-desk`, `decide`, `decision-logger`, `diagramming-code`, `dimensional-analysis`, `dossier`, `engineering-advanced-skills`, `engineering-skills`, `epic-design`, `execute`, `executive-mentor`, `experiment-designer`, `feature-flags-architect`, `finance-skills`, `financial-analyst`, `founder-coach`, `founder-mode`, `freeze`, `genotoxic`, `google-workspace-cli`, `grants`, `hard-call`, `harness-writing`, `idea-autopsy`, `inbox-setup`, `inbox-triage`, `init`, `internal-narrative`, `interpreting-culture-index`, `interview-system-designer`, `intl-expansion`, `jira-expert`, `let-fate-decide`, `local-seo-manager`, `loop`, `ma-playbook`, `marketing-demand-acquisition`, `marketing-ops`, `marketing-skills`, `marketing-strategy-pmm`, `meeting-analyzer`, `merge`, `ms365-tenant-manager`, `office-hours`, `onboard`, `openclaw-github-repo-commander`, `org-health-diagnostic`, `partnerships-architect`, `pm-skills`, `pricing-strategist`, `process-mapper`, `procurement-optimizer`, `product-analytics`, `product-discovery`, `product-skills`, `product-strategist`, `pulse`, `quit-sponsor`, `ra-qm-skills`, `resume`, `revenue-operations`, `rfp-responder`, `roadmap-communicator`, `roast`, `run`, `saas-metrics-coach`, `sales-engineer`, `scenario-war-room`, `scrum-master`, `second-opinion`, `secure-workflow-guide`, `sendblue`, `senior-backend`, `senior-computer-vision`, `senior-data-engineer`, `senior-data-scientist`, `senior-devops`, `senior-ml-engineer`, `senior-pm`, `senior-qa`, `senior-secops`, `seo-drift`, `setup`, `social-media-analyzer`, `social-media-manager`, `spawn`, `spec-driven-workflow`, `spec-to-repo`, `squirrel`, `statistical-analyst`, `status`, `strategic-alignment`, `tdd-guide`, `team-communications`, `telegram-bot-messaging`, `vendor-management`, `video-content-strategist`, `warehouse`, `webinar-marketing`, `x-twitter-growth`

</details>

---

## 🛠️ Prerequisites, Security & Troubleshooting

### Required Runtimes

| Runner Used in Configs | Install Command / Source | Used By |
| :--- | :--- | :--- |
| **`npx` (Node.js 20+ recommended)** | https://nodejs.org/ | Playwright, Chrome DevTools, Context7, Codebase Memory, Repomix, shadcn/ui, Supabase (local), Notion (local), Sentry (local), Kubernetes MCP, Exa, Tavily, Firecrawl, Apify, DesktopCommander, Draw.io, Reverseport, Google Cloud MCP (`Node 20+`), MCP Inspector, TS Reference Servers, Godot MCP, GameMaker MCP, MCP Unity, REA, Decompile, Engineering Tools, Skills CLI |
| **`uvx` (`uv`)** | `curl -LsSf https://astral.sh/uv/install.sh \| sh` | ast-grep MCP, Semgrep MCP, MarkItDown, Basic Memory, Skyvern, Draw.io (Python), CoplayDev Unity-MCP, AWS Labs MCP (`awslabs/mcp`), Python Reference Servers (`fetch`, `git`, `time`), Trino MCP, FreeCAD MCP, AutoCAD MCP |
| **Python 3 / `pip` venv** | https://www.python.org/ | HexStrike AI, Frida MCP, Revula (non-Docker), JobSpy |
| **Docker** | https://docs.docker.com/get-docker/ | GitHub MCP Server (local), Postgres MCP Pro, Terraform MCP, Docker MCP Gateway, n8n MCP, Semgrep (Docker), MarkItDown (sandboxed), Revula (isolated) |
| **.NET 8 SDK** | https://dotnet.microsoft.com/ | IvanMurzak Unity-MCP / GameDev-MCP-Server (standalone), Official C# MCP SDK (`csharp-sdk`) |

### Security Checklist
1. **Never commit tokens** (`GITHUB_PERSONAL_ACCESS_TOKEN`, `SUPABASE_ACCESS_TOKEN`, `SENTRY_AUTH_TOKEN`, `NOTION_TOKEN`, `DATABASE_URI`, `EXA_API_KEY`, `TAVILY_API_KEY`, `TFE_TOKEN`, `FIRECRAWL_API_KEY`, `APIFY_TOKEN`, `SKYVERN_API_KEY`, `TRINO_PASSWORD`, Context Engineering keys, Netdata tokens) to Git. Add `.env*`, `mcp_config.json` (if containing keys), and local secrets to `.gitignore`.
2. **Isolate security & binary tools**: Run `hexstrike-ai`, `frida-mcp`, `revula`, `rea`, and `Decompile` inside isolated VMs/containers and only on authorized targets.
3. **Audit third-party Skills** before enabling them—especially skills with executable `scripts/` from large community repositories.
4. **Use least-privilege tokens**: Scope GitHub PATs and Netdata tokens (`scope:mcp`) strictly to what the agent needs.

### Common Troubleshooting
- **Legacy SSE vs. Streamable HTTP**: Modern clients like Antigravity require Streamable HTTP (`url` pointing to `/mcp`) rather than legacy `/sse`. For legacy SSE-only servers, wrap with `mcp-remote` over Stdio.
- **`uvx` / `npx` not found in GUI apps**: GUI clients (Claude Desktop, Cursor) may not load shell `PATH` from `~/.bashrc` or `~/.zshrc`. Use the absolute path to `npx` or `uvx` (find it with `which npx` / `which uvx`).
- **Windows `uvx` file locks**: Keep `uv` updated (`uv self update`) if Claude Desktop hits race conditions on Windows when spawning ephemeral environments.

---

<div align="center">

**[⬆ Back to Top](#-all-mcp-dev-programming)**

</div>
