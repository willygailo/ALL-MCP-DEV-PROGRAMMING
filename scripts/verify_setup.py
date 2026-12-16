#!/usr/bin/env python3
"""
Post-Install Auto-Audit & Health Gate for ALL-MCP-DEV-PROGRAMMING.

Strictly read-only validator for MCP server configs, Agent Skills (SKILL.md),
and Plugin bundles across AI coding platforms. Designed so AI agents can run it
immediately after setup, surgically fix ONLY reported errors, re-run until
0 errors remain, and report: "ALL MCP, Plugins & Skills: GOOD".

Zero external dependencies (Python 3.10+ standard library only).
Never prints secret values or modifies any files.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import platform as py_platform
import re
import shutil
import sys
from dataclasses import asdict, dataclass, field
from typing import Any

try:
    import tomllib  # Python 3.11+
except ModuleNotFoundError:  # pragma: no cover
    tomllib = None  # type: ignore[assignment]


SUPPORTED_PLATFORMS = (
    "antigravity",
    "vscode",
    "vscode-insiders",
    "cursor",
    "claude-code",
    "claude-desktop",
    "windsurf",
    "gemini-cli",
    "codex",
    "cline-roo",
    "opencode",
)

PLACEHOLDER_PATTERNS = (
    re.compile(r"YOUR_[A-Z0-9_]+"),
    re.compile(r"^fc-YOUR_", re.I),
    re.compile(r"^sbp_your_", re.I),
    re.compile(r"^sntryu_your_", re.I),
    re.compile(r"^your[-_]", re.I),
    re.compile(r"^<YOUR_", re.I),
    re.compile(r"^REPLACE_ME", re.I),
    re.compile(r"^CHANGEME", re.I),
)

LOCAL_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


@dataclass
class Issue:
    severity: str  # "error" | "warning"
    platform: str
    component: str  # "mcp" | "plugin" | "skill"
    code: str
    path: str
    message: str
    suggested_fix: str


@dataclass
class AuditReport:
    platforms_checked: list[str] = field(default_factory=list)
    scope: str = "both"
    mcp_files_checked: int = 0
    mcp_servers_checked: int = 0
    plugins_checked: int = 0
    skills_checked: int = 0
    errors: list[Issue] = field(default_factory=list)
    warnings: list[Issue] = field(default_factory=list)

    def add_error(
        self,
        platform: str,
        component: str,
        code: str,
        path: pathlib.Path | str,
        message: str,
        suggested_fix: str,
    ) -> None:
        self.errors.append(
            Issue("error", platform, component, code, str(path), message, suggested_fix)
        )

    def add_warning(
        self,
        platform: str,
        component: str,
        code: str,
        path: pathlib.Path | str,
        message: str,
        suggested_fix: str,
    ) -> None:
        self.warnings.append(
            Issue(
                "warning", platform, component, code, str(path), message, suggested_fix
            )
        )

    @property
    def status(self) -> str:
        if self.errors:
            return "FIX_REQUIRED"
        if self.warnings:
            return "GOOD_WITH_WARNINGS"
        return "GOOD"

    @property
    def banner(self) -> str:
        if self.errors:
            return (
                f"FIX REQUIRED: {len(self.errors)} error(s) found — "
                "surgically fix ONLY the listed error(s) and re-run verify_setup.py"
            )
        if self.warnings:
            return (
                f"ALL MCP, Plugins & Skills: GOOD "
                f"(Action Needed: {len(self.warnings)} warning(s) such as OAuth/API keys)"
            )
        return "ALL MCP, Plugins & Skills: GOOD"


def _vscode_user_dir(home: pathlib.Path, insiders: bool) -> pathlib.Path:
    app = "Code - Insiders" if insiders else "Code"
    sys_name = py_platform.system().lower()
    if sys_name == "darwin":
        return home / "Library" / "Application Support" / app / "User"
    if sys_name == "windows":
        appdata = os.environ.get("APPDATA")
        base = pathlib.Path(appdata) if appdata else home / "AppData" / "Roaming"
        return base / app / "User"
    return home / ".config" / app / "User"


def _claude_desktop_config(home: pathlib.Path) -> pathlib.Path:
    sys_name = py_platform.system().lower()
    if sys_name == "darwin":
        return (
            home
            / "Library"
            / "Application Support"
            / "Claude"
            / "claude_desktop_config.json"
        )
    if sys_name == "windows":
        appdata = os.environ.get("APPDATA")
        base = pathlib.Path(appdata) if appdata else home / "AppData" / "Roaming"
        return base / "Claude" / "claude_desktop_config.json"
    return home / ".config" / "Claude" / "claude_desktop_config.json"


def _platform_targets(
    plat: str, home: pathlib.Path, workspace: pathlib.Path, scope: str
) -> dict[str, list[Any]]:
    include_global = scope in ("global", "both")
    include_ws = scope in ("workspace", "both")

    mcp_files: list[tuple[pathlib.Path, str]] = []  # (path, expected_format)
    skill_dirs: list[pathlib.Path] = []
    plugin_roots: list[tuple[pathlib.Path, str]] = []  # (path, mode: "dir"|"manifest")

    if plat == "antigravity":
        if include_global:
            mcp_files.append((home / ".gemini" / "config" / "mcp_config.json", "mcpServers"))
            skill_dirs.append(home / ".gemini" / "config" / "skills")
            plugin_roots.append((home / ".gemini" / "config" / "plugins", "dir"))
        if include_ws:
            skill_dirs.append(workspace / ".agents" / "skills")
            plugin_roots.append((workspace / ".agents" / "plugins", "dir"))
    elif plat in ("vscode", "vscode-insiders"):
        insiders = plat == "vscode-insiders"
        if include_global:
            mcp_files.append((_vscode_user_dir(home, insiders) / "mcp.json", "vscode"))
            skill_dirs.append(home / ".copilot" / "skills")
        if include_ws:
            mcp_files.append((workspace / ".vscode" / "mcp.json", "vscode"))
            mcp_files.append((workspace / ".mcp.json", "mcpServers"))
            skill_dirs.append(workspace / ".github" / "skills")
            plugin_roots.append((workspace / ".github" / "plugin" / "plugin.json", "manifest"))
    elif plat == "cursor":
        if include_global:
            mcp_files.append((home / ".cursor" / "mcp.json", "mcpServers"))
            skill_dirs.append(home / ".cursor" / "skills")
        if include_ws:
            mcp_files.append((workspace / ".cursor" / "mcp.json", "mcpServers"))
            mcp_files.append((workspace / ".mcp.json", "mcpServers"))
            skill_dirs.append(workspace / ".cursor" / "skills")
            plugin_roots.append((workspace / ".cursor-plugin" / "plugin.json", "manifest"))
    elif plat == "claude-code":
        if include_global:
            mcp_files.append((home / ".claude.json", "mcpServers_optional"))
            skill_dirs.append(home / ".claude" / "skills")
        if include_ws:
            mcp_files.append((workspace / ".mcp.json", "mcpServers"))
            skill_dirs.append(workspace / ".claude" / "skills")
            plugin_roots.append((workspace / ".claude-plugin" / "plugin.json", "manifest"))
    elif plat == "claude-desktop":
        if include_global:
            mcp_files.append((_claude_desktop_config(home), "mcpServers"))
    elif plat == "windsurf":
        if include_global:
            mcp_files.append((home / ".codeium" / "windsurf" / "mcp_config.json", "mcpServers"))
            skill_dirs.append(home / ".codeium" / "windsurf" / "skills")
        if include_ws:
            mcp_files.append((workspace / ".windsurf" / "mcp_config.json", "mcpServers"))
            skill_dirs.append(workspace / ".windsurf" / "skills")
    elif plat == "gemini-cli":
        if include_global:
            mcp_files.append((home / ".gemini" / "settings.json", "mcpServers_optional"))
        if include_ws:
            mcp_files.append((workspace / ".gemini" / "settings.json", "mcpServers_optional"))
            skill_dirs.append(workspace / ".agents" / "skills")
            plugin_roots.append((workspace / "gemini-extension.json", "manifest"))
    elif plat == "codex":
        if include_global:
            mcp_files.append((home / ".codex" / "config.toml", "codex_toml"))
            skill_dirs.append(home / ".codex" / "skills")
        if include_ws:
            mcp_files.append((workspace / ".codex" / "config.toml", "codex_toml"))
            skill_dirs.append(workspace / ".codex" / "skills")
    elif plat == "cline-roo":
        if include_global:
            skill_dirs.append(home / ".roo" / "skills")
        if include_ws:
            mcp_files.append((workspace / ".roo" / "mcp.json", "mcpServers"))
            skill_dirs.append(workspace / ".roo" / "skills")
    elif plat == "opencode":
        if include_global:
            mcp_files.append((home / ".config" / "opencode" / "opencode.json", "opencode"))
            skill_dirs.append(home / ".config" / "opencode" / "skills")
        if include_ws:
            mcp_files.append((workspace / "opencode.json", "opencode"))
            skill_dirs.append(workspace / ".agents" / "skills")

    return {
        "mcp_files": mcp_files,
        "skill_dirs": skill_dirs,
        "plugin_roots": plugin_roots,
    }


def _looks_like_placeholder(val: str) -> bool:
    s = val.strip()
    if not s:
        return True
    if s.startswith("${") and s.endswith("}"):
        return False  # Safe env/input reference like ${input:...} or ${env:...}
    return any(p.search(s) for p in PLACEHOLDER_PATTERNS)


def _check_server_entry(
    report: AuditReport,
    plat: str,
    cfg_path: pathlib.Path,
    name: str,
    cfg: Any,
    schema_mode: str,
) -> None:
    report.mcp_servers_checked += 1
    if not isinstance(cfg, dict):
        report.add_error(
            plat,
            "mcp",
            "MCP_INVALID_SERVER_ENTRY",
            cfg_path,
            f"Server '{name}' must be an object/table, got {type(cfg).__name__}.",
            f"Replace '{name}' with a valid server object containing 'command'+'args' or 'url'.",
        )
        return

    cmd = cfg.get("command")
    url = cfg.get("url") or cfg.get("serverUrl")
    srv_type = cfg.get("type")

    # OpenCode allows "command": ["npx", ...] as a list
    if schema_mode == "opencode" and isinstance(cmd, list):
        if not cmd or not all(isinstance(x, str) for x in cmd):
            report.add_error(
                plat,
                "mcp",
                "MCP_INVALID_COMMAND",
                cfg_path,
                f"OpenCode server '{name}' has an invalid 'command' list.",
                f"Set 'command' for '{name}' to a non-empty list of strings.",
            )
            return
        cmd_bin = cmd[0]
        args = cmd[1:]
    else:
        cmd_bin = cmd
        args = cfg.get("args")

    if schema_mode == "vscode" and not srv_type:
        report.add_error(
            plat,
            "mcp",
            "MCP_VSCODE_MISSING_TYPE",
            cfg_path,
            f"VS Code server '{name}' is missing required '\"type\": \"stdio\"' or '\"type\": \"http\"'.",
            f"Add '\"type\": \"stdio\"' (if using command) or '\"type\": \"http\"' (if using url) to server '{name}'.",
        )

    if not cmd_bin and not url:
        report.add_error(
            plat,
            "mcp",
            "MCP_INCOMPLETE_SERVER",
            cfg_path,
            f"Server '{name}' defines neither 'command' (stdio) nor 'url' (HTTP).",
            f"Add a valid 'command' + 'args' or Streamable HTTP 'url' to server '{name}', or remove the broken entry.",
        )
        return

    if cmd_bin:
        if not isinstance(cmd_bin, str):
            report.add_error(
                plat,
                "mcp",
                "MCP_INVALID_COMMAND",
                cfg_path,
                f"Server '{name}' has a non-string 'command'.",
                f"Set 'command' for '{name}' to an executable string (e.g., 'npx', 'uvx', 'docker').",
            )
        else:
            expanded = os.path.expanduser(cmd_bin)
            found = (
                os.path.isfile(expanded) and os.access(expanded, os.X_OK)
                if os.path.sep in expanded
                else shutil.which(expanded) is not None
            )
            if not found:
                report.add_error(
                    plat,
                    "mcp",
                    "MCP_MISSING_BINARY",
                    cfg_path,
                    f"Server '{name}' requires binary '{cmd_bin}', which was not found on PATH.",
                    f"Install '{cmd_bin}' or replace it with its absolute executable path in server '{name}'.",
                )

        if args is not None and (
            not isinstance(args, list) or not all(isinstance(a, str) for a in args)
        ):
            report.add_error(
                plat,
                "mcp",
                "MCP_INVALID_ARGS",
                cfg_path,
                f"Server '{name}' has invalid 'args' (must be an array of strings).",
                f"Fix 'args' for server '{name}' to be a JSON/TOML array of strings.",
            )

    if url:
        if not isinstance(url, str) or not re.match(r"^https?://", url):
            report.add_error(
                plat,
                "mcp",
                "MCP_INVALID_URL",
                cfg_path,
                f"Server '{name}' has an invalid HTTP URL.",
                f"Set 'url' for server '{name}' to a valid http:// or https:// endpoint.",
            )
        elif url.rstrip("/").endswith("/sse"):
            report.add_warning(
                plat,
                "mcp",
                "MCP_LEGACY_SSE_URL",
                cfg_path,
                f"Server '{name}' points to a legacy '/sse' endpoint.",
                f"Prefer Streamable HTTP ('/mcp') or bridge via 'npx mcp-remote' if your client rejects legacy SSE.",
            )

    # Check env and headers for unconfigured placeholders (NEVER log actual values)
    for field_name in ("env", "headers"):
        mapping = cfg.get(field_name)
        if isinstance(mapping, dict):
            for k, v in mapping.items():
                if isinstance(v, str) and _looks_like_placeholder(v):
                    report.add_warning(
                        plat,
                        "mcp",
                        "MCP_PLACEHOLDER_SECRET",
                        cfg_path,
                        f"Server '{name}' has placeholder/empty value for {field_name} key '{k}'.",
                        f"Provide your real credential for '{k}' (or VS Code '${{input:...}}') when ready to use '{name}'.",
                    )


def _validate_mcp_file(
    report: AuditReport,
    plat: str,
    cfg_path: pathlib.Path,
    schema_mode: str,
    seen_server_names: dict[str, pathlib.Path] | None = None,
) -> None:
    if not cfg_path.is_file():
        return
    report.mcp_files_checked += 1

    try:
        raw = cfg_path.read_text(encoding="utf-8")
    except OSError as exc:
        report.add_error(
            plat,
            "mcp",
            "MCP_UNREADABLE_FILE",
            cfg_path,
            f"Cannot read MCP config file: {exc}",
            "Check file permissions on the MCP configuration file.",
        )
        return

    if schema_mode == "codex_toml":
        if tomllib is None:
            report.add_warning(
                plat,
                "mcp",
                "TOML_PARSER_UNAVAILABLE",
                cfg_path,
                "Python < 3.11 lacks stdlib tomllib; skipping TOML syntax parse.",
                "Run with Python 3.11+ to validate Codex TOML configs.",
            )
            return
        try:
            data = tomllib.loads(raw) if raw.strip() else {}
        except Exception as exc:
            report.add_error(
                plat,
                "mcp",
                "MCP_INVALID_TOML",
                cfg_path,
                f"Invalid TOML syntax: {exc}",
                "Fix the TOML syntax error in config.toml without overwriting valid sections.",
            )
            return
        servers = data.get("mcp_servers", {})
        if not isinstance(servers, dict):
            report.add_error(
                plat,
                "mcp",
                "MCP_WRONG_SCHEMA",
                cfg_path,
                "'mcp_servers' in Codex config.toml must be a TOML table.",
                "Define servers under [mcp_servers.<name>] tables.",
            )
            return
    else:
        try:
            data = json.loads(raw) if raw.strip() else {}
        except json.JSONDecodeError as exc:
            report.add_error(
                plat,
                "mcp",
                "MCP_INVALID_JSON",
                cfg_path,
                f"Invalid JSON syntax at line {exc.lineno}, col {exc.colno}: {exc.msg}",
                "Repair only the broken JSON syntax (restore from .bak if needed) while keeping existing servers intact.",
            )
            return

        if not isinstance(data, dict):
            report.add_error(
                plat,
                "mcp",
                "MCP_INVALID_ROOT",
                cfg_path,
                "Root JSON value must be an object.",
                "Wrap MCP server entries in a top-level JSON object.",
            )
            return

        if schema_mode == "vscode":
            if "servers" not in data and "mcpServers" in data:
                report.add_error(
                    plat,
                    "mcp",
                    "MCP_WRONG_ROOT_KEY",
                    cfg_path,
                    "VS Code mcp.json uses top-level key '\"servers\"', but found '\"mcpServers\"'.",
                    "Rename top-level '\"mcpServers\"' to '\"servers\"' and ensure each entry includes '\"type\"'.",
                )
                return
            servers = data.get("servers", {})
        elif schema_mode == "opencode":
            if "mcp" not in data and "mcpServers" in data:
                report.add_error(
                    plat,
                    "mcp",
                    "MCP_WRONG_ROOT_KEY",
                    cfg_path,
                    "OpenCode config uses top-level key '\"mcp\"', but found '\"mcpServers\"'.",
                    "Move server entries under top-level '\"mcp\"' for OpenCode.",
                )
                return
            servers = data.get("mcp", {})
        else:
            if "mcpServers" not in data and "servers" in data and schema_mode == "mcpServers":
                report.add_error(
                    plat,
                    "mcp",
                    "MCP_WRONG_ROOT_KEY",
                    cfg_path,
                    "Expected top-level key '\"mcpServers\"', but found '\"servers\"'.",
                    "Rename top-level '\"servers\"' to '\"mcpServers\"' for this platform.",
                )
                return
            servers = data.get("mcpServers", {})

        if not isinstance(servers, dict):
            report.add_error(
                plat,
                "mcp",
                "MCP_WRONG_SCHEMA",
                cfg_path,
                "MCP servers container must be a JSON object mapping server names to configs.",
                "Fix the servers container to be a JSON object.",
            )
            return

    for srv_name, srv_cfg in servers.items():
        if seen_server_names is not None:
            if srv_name in seen_server_names and seen_server_names[srv_name] != cfg_path:
                report.add_error(
                    plat,
                    "plugin",
                    "PLUGIN_MCP_NAME_COLLISION",
                    cfg_path,
                    f"Duplicate MCP server name '{srv_name}' collides with {seen_server_names[srv_name]}.",
                    f"Prefix server '{srv_name}' with its plugin name (e.g., '<plugin>-{srv_name}').",
                )
            else:
                seen_server_names[srv_name] = cfg_path
        _check_server_entry(report, plat, cfg_path, srv_name, srv_cfg, schema_mode)


def _parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str]:
    """Minimal zero-dependency YAML frontmatter parser for SKILL.md."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, text

    meta: dict[str, str] = {}
    current_key: str | None = None
    block_lines: list[str] = []

    def _flush() -> None:
        nonlocal current_key, block_lines
        if current_key is not None:
            meta[current_key] = " ".join(x.strip() for x in block_lines if x.strip()).strip()
            current_key = None
            block_lines = []

    for line in lines[1:end_idx]:
        if current_key is not None and (line.startswith(" ") or line.startswith("\t") or not line.strip()):
            block_lines.append(line)
            continue
        _flush()
        if ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            key = k.strip()
            val = v.strip()
            if val in (">", ">-", "|", "|-", ""):
                current_key = key
                block_lines = []
            else:
                meta[key] = val.strip("\"'")
    _flush()
    body = "\n".join(lines[end_idx + 1 :]).strip()
    return meta, body


def _validate_skill_dir(report: AuditReport, plat: str, skill_dir: pathlib.Path) -> None:
    if not skill_dir.is_dir() or skill_dir.name.startswith("."):
        return
    report.skills_checked += 1
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        report.add_error(
            plat,
            "skill",
            "SKILL_MISSING_FILE",
            skill_dir,
            f"Skill folder '{skill_dir.name}' is missing required 'SKILL.md'.",
            f"Create a valid 'SKILL.md' inside '{skill_dir}' or remove the incomplete folder.",
        )
        return

    try:
        content = skill_md.read_text(encoding="utf-8")
    except OSError as exc:
        report.add_error(
            plat,
            "skill",
            "SKILL_UNREADABLE",
            skill_md,
            f"Cannot read SKILL.md: {exc}",
            "Check file permissions/encoding on SKILL.md.",
        )
        return

    meta, body = _parse_frontmatter(content)
    if meta is None:
        report.add_error(
            plat,
            "skill",
            "SKILL_MISSING_FRONTMATTER",
            skill_md,
            "SKILL.md is missing valid YAML frontmatter delimited by '---'.",
            "Add YAML frontmatter with 'name' and 'description' at the top of SKILL.md.",
        )
        return

    if not meta.get("name"):
        report.add_error(
            plat,
            "skill",
            "SKILL_MISSING_NAME",
            skill_md,
            "SKILL.md frontmatter is missing required 'name' field.",
            f"Add 'name: {skill_dir.name}' to SKILL.md frontmatter.",
        )
    if not meta.get("description"):
        report.add_error(
            plat,
            "skill",
            "SKILL_MISSING_DESCRIPTION",
            skill_md,
            "SKILL.md frontmatter is missing required 'description' field.",
            "Add a clear 'description' explaining what the skill does and when to trigger it.",
        )
    if not body:
        report.add_error(
            plat,
            "skill",
            "SKILL_EMPTY_BODY",
            skill_md,
            "SKILL.md has no instruction body after frontmatter.",
            "Add actionable markdown instructions after the closing '---' delimiter.",
        )

    # Check relative local links (e.g., ./scripts/helper.py or references/doc.md)
    for target in LOCAL_LINK_RE.findall(body):
        clean = target.split("#", 1)[0].split("?", 1)[0].strip()
        if not clean or re.match(r"^(https?://|mailto:|file://|/|#)", clean):
            continue
        if clean.startswith("./") or clean.startswith("../") or "/" in clean:
            resolved = (skill_dir / clean).resolve()
            if not resolved.exists():
                report.add_error(
                    plat,
                    "skill",
                    "SKILL_BROKEN_LOCAL_LINK",
                    skill_md,
                    f"Referenced local file '{clean}' does not exist.",
                    f"Restore/copy the missing file '{clean}' into '{skill_dir}' or fix the broken link in SKILL.md.",
                )


def _validate_skills_container(
    report: AuditReport, plat: str, container: pathlib.Path
) -> None:
    if not container.is_dir():
        return
    for child in sorted(container.iterdir()):
        if child.is_dir():
            _validate_skill_dir(report, plat, child)


def _validate_plugin_manifest(
    report: AuditReport,
    plat: str,
    manifest_path: pathlib.Path,
    plugin_root: pathlib.Path,
    seen_server_names: dict[str, pathlib.Path],
) -> None:
    report.plugins_checked += 1
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        report.add_error(
            plat,
            "plugin",
            "PLUGIN_INVALID_JSON",
            manifest_path,
            f"Invalid plugin manifest JSON: {exc}",
            f"Repair the JSON syntax in '{manifest_path}'.",
        )
        return

    if not isinstance(data, dict):
        report.add_error(
            plat,
            "plugin",
            "PLUGIN_INVALID_ROOT",
            manifest_path,
            "Plugin manifest root must be a JSON object.",
            f"Format '{manifest_path}' as a JSON object with 'name' and 'description'.",
        )
        return

    for req in ("name", "description"):
        if not data.get(req):
            report.add_error(
                plat,
                "plugin",
                "PLUGIN_MISSING_FIELD",
                manifest_path,
                f"Plugin manifest is missing required field '{req}'.",
                f"Add a non-empty '{req}' field to '{manifest_path}'.",
            )

    # Validate bundled MCP configs, hooks, and skills inside plugin root
    for mcp_name in ("mcp_config.json", ".mcp.json"):
        mcp_candidate = plugin_root / mcp_name
        if mcp_candidate.is_file():
            _validate_mcp_file(report, plat, mcp_candidate, "mcpServers", seen_server_names)

    hooks_file = plugin_root / "hooks.json"
    if hooks_file.is_file():
        try:
            json.loads(hooks_file.read_text(encoding="utf-8"))
        except Exception as exc:
            report.add_error(
                plat,
                "plugin",
                "PLUGIN_INVALID_HOOKS_JSON",
                hooks_file,
                f"Invalid hooks.json syntax: {exc}",
                f"Fix the JSON syntax error in '{hooks_file}'.",
            )

    _validate_skills_container(report, plat, plugin_root / "skills")


def _validate_antigravity_pointers(
    report: AuditReport, workspace: pathlib.Path, seen_server_names: dict[str, pathlib.Path]
) -> None:
    agents_dir = workspace / ".agents"
    skills_ptr = agents_dir / "skills.json"
    if skills_ptr.is_file():
        try:
            data = json.loads(skills_ptr.read_text(encoding="utf-8"))
            for entry in data.get("entries", []):
                rel = entry.get("path") if isinstance(entry, dict) else None
                if rel:
                    target = (workspace / rel).resolve()
                    if not target.exists():
                        report.add_error(
                            "antigravity",
                            "skill",
                            "SKILLS_POINTER_MISSING_PATH",
                            skills_ptr,
                            f"skills.json references missing path '{rel}'.",
                            f"Create/clone '{rel}' or update the path entry in '{skills_ptr}'.",
                        )
                    else:
                        _validate_skills_container(report, "antigravity", target)
        except Exception as exc:
            report.add_error(
                "antigravity",
                "skill",
                "SKILLS_POINTER_INVALID_JSON",
                skills_ptr,
                f"Invalid .agents/skills.json: {exc}",
                "Fix the JSON syntax in .agents/skills.json.",
            )

    plugins_ptr = agents_dir / "plugins.json"
    if plugins_ptr.is_file():
        try:
            data = json.loads(plugins_ptr.read_text(encoding="utf-8"))
            for entry in data.get("entries", []):
                rel = entry.get("path") if isinstance(entry, dict) else None
                if rel:
                    target = (workspace / rel).resolve()
                    if not target.exists():
                        report.add_error(
                            "antigravity",
                            "plugin",
                            "PLUGINS_POINTER_MISSING_PATH",
                            plugins_ptr,
                            f"plugins.json references missing path '{rel}'.",
                            f"Create '{rel}' or fix the path entry in '{plugins_ptr}'.",
                        )
                    elif target.is_dir():
                        for child in sorted(target.iterdir()):
                            if child.is_dir() and (child / "plugin.json").is_file():
                                _validate_plugin_manifest(
                                    report, "antigravity", child / "plugin.json", child, seen_server_names
                                )
        except Exception as exc:
            report.add_error(
                "antigravity",
                "plugin",
                "PLUGINS_POINTER_INVALID_JSON",
                plugins_ptr,
                f"Invalid .agents/plugins.json: {exc}",
                "Fix the JSON syntax in .agents/plugins.json.",
            )


def run_audit(
    platforms: list[str], scope: str, home: pathlib.Path, workspace: pathlib.Path
) -> AuditReport:
    report = AuditReport(platforms_checked=platforms, scope=scope)
    checked_mcp: set[tuple[str, pathlib.Path]] = set()
    checked_skills: set[tuple[str, pathlib.Path]] = set()

    for plat in platforms:
        targets = _platform_targets(plat, home, workspace, scope)
        seen_server_names: dict[str, pathlib.Path] = {}

        for cfg_path, mode in targets["mcp_files"]:
            key = (plat, cfg_path.resolve())
            if key not in checked_mcp:
                checked_mcp.add(key)
                _validate_mcp_file(report, plat, cfg_path, mode, seen_server_names)

        for sdir in targets["skill_dirs"]:
            key = (plat, sdir.resolve())
            if key not in checked_skills:
                checked_skills.add(key)
                _validate_skills_container(report, plat, sdir)

        for proot, mode in targets["plugin_roots"]:
            if mode == "manifest":
                if proot.is_file():
                    _validate_plugin_manifest(
                        report, plat, proot, proot.parent.parent if proot.parent.name in ("plugin", ".claude-plugin", ".cursor-plugin") else proot.parent, seen_server_names
                    )
            elif proot.is_dir():
                for child in sorted(proot.iterdir()):
                    if not child.is_dir() or child.name.startswith("."):
                        continue
                    manifest = child / "plugin.json"
                    if not manifest.is_file():
                        report.add_error(
                            plat,
                            "plugin",
                            "PLUGIN_MISSING_MANIFEST",
                            child,
                            f"Plugin directory '{child.name}' is missing 'plugin.json'.",
                            f"Create a valid 'plugin.json' inside '{child}' or remove the incomplete plugin directory.",
                        )
                    else:
                        _validate_plugin_manifest(
                            report, plat, manifest, child, seen_server_names
                        )

        if plat == "antigravity" and scope in ("workspace", "both"):
            _validate_antigravity_pointers(report, workspace, seen_server_names)

    return report


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Read-only post-install health checker for MCP servers, Plugins, and Agent Skills."
    )
    parser.add_argument(
        "--platform",
        default="all",
        help=(
            "Comma-separated platform slug(s) or 'all'. Supported: "
            + ", ".join(SUPPORTED_PLATFORMS)
        ),
    )
    parser.add_argument(
        "--scope",
        choices=("global", "workspace", "both"),
        default="both",
        help="Check global configs, workspace configs, or both (default: both).",
    )
    parser.add_argument(
        "--workspace",
        default=".",
        help="Workspace/project root directory (default: current directory).",
    )
    parser.add_argument(
        "--home",
        default=str(pathlib.Path.home()),
        help="User home directory override (default: ~).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit machine-readable JSON output for AI agents.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])
    if args.platform.strip().lower() == "all":
        platforms = list(SUPPORTED_PLATFORMS)
    else:
        platforms = [p.strip().lower() for p in args.platform.split(",") if p.strip()]
        invalid = [p for p in platforms if p not in SUPPORTED_PLATFORMS]
        if invalid:
            print(
                f"Error: unsupported platform(s): {', '.join(invalid)}. "
                f"Choose from: {', '.join(SUPPORTED_PLATFORMS)} or 'all'.",
                file=sys.stderr,
            )
            return 2

    home = pathlib.Path(args.home).expanduser().resolve()
    workspace = pathlib.Path(args.workspace).expanduser().resolve()
    report = run_audit(platforms, args.scope, home, workspace)

    if args.as_json:
        payload = {
            "status": report.status,
            "banner": report.banner,
            "platforms_checked": report.platforms_checked,
            "scope": report.scope,
            "summary": {
                "mcp_files_checked": report.mcp_files_checked,
                "mcp_servers_checked": report.mcp_servers_checked,
                "plugins_checked": report.plugins_checked,
                "skills_checked": report.skills_checked,
                "error_count": len(report.errors),
                "warning_count": len(report.warnings),
            },
            "errors": [asdict(e) for e in report.errors],
            "warnings": [asdict(w) for w in report.warnings],
        }
        print(json.dumps(payload, indent=2))
    else:
        print("=" * 72)
        print("ALL-MCP-DEV-PROGRAMMING — POST-INSTALL AUTO-AUDIT REPORT")
        print("=" * 72)
        print(f"Platforms : {', '.join(report.platforms_checked)}")
        print(f"Scope     : {report.scope}")
        print(
            f"Checked   : {report.mcp_files_checked} MCP config(s), "
            f"{report.mcp_servers_checked} server(s), "
            f"{report.plugins_checked} plugin(s), "
            f"{report.skills_checked} skill(s)"
        )
        if report.errors:
            print("\nERRORS (Surgically fix ONLY these items):")
            for i, err in enumerate(report.errors, 1):
                print(f"  {i}. [{err.platform}/{err.component}] {err.code} @ {err.path}")
                print(f"     Detail: {err.message}")
                print(f"     Fix   : {err.suggested_fix}")
        if report.warnings:
            print("\nWARNINGS (Pending user credentials / optional improvements):")
            for i, warn in enumerate(report.warnings, 1):
                print(f"  {i}. [{warn.platform}/{warn.component}] {warn.code} @ {warn.path}")
                print(f"     Detail: {warn.message}")
                print(f"     Note  : {warn.suggested_fix}")
        print("\n" + "-" * 72)
        print(report.banner)
        print("-" * 72)

    return 1 if report.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
