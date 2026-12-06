"""Check repository invariants without executing future privacy implementations."""

from __future__ import annotations

import ast
import re
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parents[1]
IGNORED = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "dist",
    "build",
}
REQUIRED_DIRS = """
src/procognito/api/routes src/procognito/api/middleware src/procognito/api/schemas
src/procognito/core src/procognito/acquisition/pax_x src/procognito/acquisition/sec_x
src/procognito/engines/prism src/procognito/engines/aegis src/procognito/engines/sentinel
src/procognito/engines/veil src/procognito/engines/phantom src/procognito/compiler/apcc
src/procognito/adapters src/procognito/audit/evidencegraph src/procognito/security/lockdown
src/procognito/services policies/roles policies/tasks policies/sensitivity policies/masking
datasets/generators datasets/schemas datasets/synthetic datasets/ground_truth tests/unit
tests/integration tests/differential tests/security tests/property_based tests/fixtures
benchmarks/acquisition benchmarks/classification benchmarks/query_latency benchmarks/cross_database
infra/docker infra/vault infra/networking infra/certificates scripts frontend
docs/architecture docs/algorithms docs/threat_model docs/competitive_analysis docs/validation
docs/api docs/deployment assets/branding assets/diagrams assets/screenshots
.github/workflows .github/ISSUE_TEMPLATE
""".split()
REQUIRED_FILES = """
README.md AGENTS.md ARCHITECTURE.md SECURITY.md ROADMAP.md CONTRIBUTING.md CHANGELOG.md
pyproject.toml Makefile compose.yaml .env.example .gitignore .dockerignore
src/procognito/__init__.py src/procognito/main.py src/procognito/core/config.py
src/procognito/core/interfaces.py src/procognito/core/exceptions.py src/procognito/core/constants.py
""".split()
MODULES = {
    "acquisition/pax_x": "metadata sampling concurrency incremental",
    "acquisition/sec_x": "catalogue fingerprints coverage relationships",
    "engines/prism": "classifier detectors predicates routing validators",
    "engines/aegis": "authorization roles tasks record_scope",
    "engines/sentinel": "parser dependencies query_guard",
    "engines/veil": "redaction partial_mask hashing rewriting",
    "engines/phantom": "leakage_checks plan_validation output_validation",
    "compiler/apcc": "contracts capabilities compiler optimizer revalidation",
    "adapters": "base postgresql mysql connection_manager",
    "audit/evidencegraph": "graph events provenance replay integrity checkpoints",
    "security/lockdown": "credentials identity configuration drift revocation",
    "services": "discovery_service query_service verification_service",
}


def repository_files() -> list[Path]:
    return [
        path
        for path in ROOT.rglob("*")
        if path.is_file() and not any(part in IGNORED for part in path.relative_to(ROOT).parts)
    ]


def check() -> list[str]:
    errors: list[str] = []
    required = list(REQUIRED_FILES)
    for group, modules in MODULES.items():
        required.extend(f"src/procognito/{group}/{module}.py" for module in modules.split())
    for name in REQUIRED_DIRS + required:
        if not (ROOT / name).exists():
            errors.append(f"Missing required path: {name}")

    files = repository_files()
    markdown_count = 0
    mermaid_count = 0
    for path in files:
        if path.suffix not in {".py", ".md", ".toml", ".yaml", ".yml", ".json", ".txt", ".example"}:
            continue
        content = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT)
        if path.suffix == ".py":
            tree = ast.parse(content, filename=str(relative))
            # Core may use standard-library modules but cannot depend on sibling engines.
            if relative.parts[:3] == ("src", "procognito", "core"):
                for node in ast.walk(tree):
                    imports = (
                        [node.module or ""]
                        if isinstance(node, ast.ImportFrom)
                        else [alias.name for alias in node.names]
                        if isinstance(node, ast.Import)
                        else []
                    )
                    for module in imports:
                        if module.startswith("procognito.") and not module.startswith(
                            "procognito.core"
                        ):
                            errors.append(f"Core depends on concrete component: {relative}")
        if path.suffix in {".yaml", ".yml"}:
            yaml.safe_load(content)
        if path.suffix == ".toml":
            tomllib.loads(content)
        if path.suffix == ".md":
            markdown_count += 1
            mermaid_count += len(re.findall(r"(?m)^(?:~~~|`{3})mermaid\s*$", content))
            # Inline local target existence only; anchors/external HTTP are separate checks.
            for match in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", content):
                target = match.group(1).strip().split(" ", 1)[0].strip("<>")
                if not target or target.startswith(("#", "https://", "http://", "mailto:")):
                    continue
                local = unquote(target.split("#", 1)[0])
                if local and not (path.parent / local).resolve().exists():
                    errors.append(f"Broken local link in {relative}: {local}")
        # Only obvious material is scanned; arbitrary secrets cannot be inferred safely.
        markers = ("-----BEGIN " + "PRIVATE KEY-----", "-----BEGIN RSA " + "PRIVATE KEY-----")
        if any(marker in content for marker in markers):
            errors.append(f"Private-key marker: {relative}")
        if re.search(r"AKIA[A-Z0-9]{16}", content):
            errors.append(f"Possible AWS key: {relative}")
        if re.search(r"(?i)(?:postgres(?:ql)?|mysql)://[^\s:/]+:[^\s@]+@", content):
            errors.append(f"Possible credential-bearing DSN: {relative}")
    if mermaid_count != 6:
        errors.append(f"Expected six design diagrams, found {mermaid_count}")
    print(f"Checked {len(files)} files, {markdown_count} Markdown files, {mermaid_count} diagrams.")
    print("Local file links, syntax, boundary and obvious-secret checks only; see report limits.")
    return errors


if __name__ == "__main__":
    problems = check()
    for problem in problems:
        print(problem, file=sys.stderr)
    raise SystemExit(bool(problems))
