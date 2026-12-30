"""Kennzahlen sammeln und ergebnisse.json atomar schreiben."""

import json

from grenze.dateisystem import atomar_ersetzen


def schreibe_ergebnis_atomar(pfad, ergebnis):
    inhalt = json.dumps(ergebnis, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    atomar_ersetzen(pfad, inhalt)


def lade_bisheriges_ergebnis(pfad):
    """Liest die vorhandene Ergebnisdatei; fehlt sie oder ist sie unbrauchbar, gibt es None."""
    try:
        with open(pfad, encoding="utf-8") as datei:
            inhalt = datei.read()
    except (OSError, ValueError):
        return None
    try:
        daten = json.loads(inhalt)
    except ValueError:
        return None
    if not isinstance(daten, dict):
        return None
    return daten


def formatiere_zusammenfassung(ergebnis):
    snn = ergebnis["snn"]
    ann = ergebnis["ann"]
    zeilen = [
        "Zusammenfassung des Laufs",
        f"Trainingsbilder: {snn['trainingsbilder']} | Testbilder: {snn['testbilder']} "
        "(identische Daten fuer SNN und ANN)",
        "",
        "| Modell          | Genauigkeit | Aufwandswert                  | Trainingszeit |",
        "| --------------- | ----------- | ----------------------------- | ------------- |",
        f"| SNN (gepulst)   | {snn['genauigkeit']:.4f}      | {snn['spikes']} Spikes        | {snn['trainingszeit_s']:.3f} s       |",
        f"| ANN (klassisch) | {ann['genauigkeit']:.4f}      | {ann['rechenoperationen']} Rechenoperationen | {ann['trainingszeit_s']:.3f} s       |",
        "",
        "Ergebnisdatei: ergebnisse.json",
    ]
    return "\n".join(zeilen)
