# F-NNN · Architektur

Das WIE, lesbar ohne Entwicklerwissen. Kein Code. Präzise genug, dass beim Bauen niemand raten muss.

## Teile und Zusammenhang

<!-- Was kommt neu dazu, was wird aus docs/ist-zustand.md wiederverwendet -->

## Datenmodell

| Tabelle / Sammlung | Feld | Art | Pflicht | Wer darf lesen | Wer darf ändern |
| --- | --- | --- | --- | --- | --- |

## Verhalten

Zustände, Abläufe und was im Fehlerfall passiert.

## Abdeckung der Anforderungen

Jede Anforderung der Spezifikation hat hier eine Zeile.

| Anforderung | Wodurch erfüllt |
| --- | --- |

## TTX Codex: je Teil, wie er erfüllt ist

Pflicht (TTX Codex, `$DSH_HOME/TTX-CODEX.md`): Jeder Codex-Teil bekommt eine Zeile.

| Codex-Teil | Erfüllung |
| --- | --- |
| 0 Rollen | ... |
| 1 Kit | ... |
| 2 Sprache und Werkzeuge | Rust + P-HEX + Single Binary für TTXTech-Produkte; Abweichung nur mit Begründung |
| 3 P-HEX-Zelle | ... |
| 4 radix-101 | ... |
| 5 Geometrie, Algebra, Frequenz, Modelle | ... |
| 6 Bausteine | siehe Baustein-Tabelle |
| 7 Code-Karte | ... |

## Baustein-Tabelle (Codex Teil 6/7)

Jeder Block aus Codex 6.2 mit Entscheidung, Begründung und geplanter Messung. Ohne diese Tabelle ist die Architektur nicht bestanden.

| Baustein | Entscheidung (genutzt / nicht genutzt / später prüfen) | Begründung und Messung |
| --- | --- | --- |
| Rust, std, `forbid(unsafe_code)` | ... | ... |
| P-HEX-Zelle | ... | ... |
| Single binary | ... | ... |
| radix-101 / millirail | ... | ... |
| Frequenz und Phase | ... | ... |
| Latenz τ | ... | ... |
| Born-Kopf ℂP¹⁰⁰ | ... | ... |
| Clifford-Rotor | ... | ... |
| Fibonacci-Gitter | ... | ... |
| p-adische ℚ₁₀₁ | ... | ... |
| Topologische Datenanalyse | ... | ... |
| Mamba-3 | ... | ... |
| BitLinear / Quantisierung | ... | ... |
| Pathway-Lernen | ... | ... |
| Memory recall/consolidate | ... | ... |

## Entscheidungen

| Entscheidung | Alternativen | Begründung |
| --- | --- | --- |

## Was nur der Mensch tun kann

| Was | Wo | Welcher Wert |
| --- | --- | --- |

## Freigabe

Frage an den Menschen: Ist diese Architektur so freigegeben?
