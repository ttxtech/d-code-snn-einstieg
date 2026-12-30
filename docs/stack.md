# Stack und Befehle

Der vorhandene Stack wird respektiert. Das Kit setzt keinen eigenen durch.

## Womit gebaut wird

- Sprache: Python 3.13
- Rahmen: snnTorch (Leaky Integrate-and-Fire-Neuronen) auf PyTorch; der Adapter lädt die MNIST-IDX-Rohdaten, daten.py parst sie mit torch; klassisches ANN mit ReLU als Vergleich
- Werkzeuge: virtuelle Umgebung (venv); Pakete torch, snntorch, hypothesis, pytest

## Prüfungen (Gates)

| Zweck | Befehl | Erfolg |
| --- | --- | --- |
| Tests | `python -m unittest discover -s tests -v` | Anzahl gelaufener Tests > 0 |
| Linter | gibt es nicht: kein Linter im Projekt eingerichtet | – |
| Format | gibt es nicht: kein Formatierer im Projekt eingerichtet | – |
| Build | gibt es nicht: Python wird direkt ausgeführt, kein Übersetzungsbefehl | – |

## Befehle / Prüfwerkzeuge

| Werkzeug | Fassung | Prüfbefehl |
| --- | --- | --- |
| gitleaks | `gitleaks version` | `gitleaks detect --source . --no-banner --redact --exit-code 1` |
| semgrep | `semgrep --version` | `semgrep scan --quiet --error --config auto .` |
| trivy | `trivy --version` | `trivy fs --quiet --scanners vuln --exit-code 1 .` |
| osv-scanner | `osv-scanner --version` | `osv-scanner scan source -r .` |
| syft | `syft version` | `syft dir:. --quiet` |
| grype | `grype version` | `grype dir:. --fail-on high` |
| cargo-deny | gibt es nicht: kein Rust-Teil im Projekt | – |
| cargo-audit | gibt es nicht: kein Rust-Teil im Projekt | – |
| bandit | `bandit --version` | `bandit -q -r . -x ./.venv,./venv,./node_modules,./.git,./build,./dist` |
| pip-audit | `pip-audit --version` | `pip-audit` |

## Erlaubte Ausnahmen bei Checks

Nur mit dem Ja des Menschen, jede mit Begründung.

| Check und Regel | Wo | Begründung |
| --- | --- | --- |

## Gilt für diesen Stack immer

Regeln, die jede Architektur einhalten muss, damit sie nicht jedes Mal neu hergeleitet werden.

## Stolpersteine dieses Stacks

## Zerstörerische Befehle dieses Stacks

Jeder Eintrag hier gehört auch als Zeile in `.kit/leitplanken-projekt.txt`.

## Ausnahme direkter Windows-Zugang

- Nur die Adapter-Zelle `grenze/` kapselt Dateisystem, Prozessstart und Windows-Aufrufe für den Startbefehl.
