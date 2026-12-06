# Foundation checks

Run check_foundation.py from the repository root. It checks required paths, import boundary
direction, Python syntax, TOML/YAML parsing, local Markdown file targets, six Mermaid blocks,
and a bounded set of accidental-secret patterns. It is not a complete secret scanner,
Markdown renderer or Mermaid parser. Actual Mermaid syntax is checked separately.

check_re2_rules.py compiles proposed rule candidates using the genuine RE2 engine after
installing the rules extra. It never falls back to Python re and is not a classifier.
The rule file is a disabled design fixture; syntax compatibility does not establish recall.

No script provisions a database, generates credentials or contacts production systems.
