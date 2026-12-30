"""Startbefehl: Eingabe pruefen, beide Netze trainieren, Kennzahlen ausgeben."""

import sys

from einstellungen import (
    ERGEBNISDATEI,
    MAX_TRAININGSBILDER,
    STARTWERT,
    STANDARD_TRAININGSBILDER,
    TESTBILDER,
)
from grenze.dateisystem import ergebnisdatei_pfad
from grenze.prozess import pakete_vorhanden, starte_elternwache, starte_kindprozess


def pruefe_eingabe(argumente):
    if len(argumente) > 1:
        raise ValueError("Fehler: Es wird hoechstens eine Anzahl von Trainingsbildern erwartet.")
    if not argumente:
        return STANDARD_TRAININGSBILDER
    roh = argumente[0]
    try:
        wert = int(roh)
    except ValueError as fehler:
        raise ValueError(
            f'Fehler: "{roh}" ist keine ganze Zahl. Bitte eine ganze Zahl groesser als null angeben (mindestens 1).'
        ) from fehler
    if wert <= 0:
        raise ValueError(
            "Fehler: Die Anzahl der Trainingsbilder muss groesser als null sein (mindestens 1)."
        )
    if wert > MAX_TRAININGSBILDER:
        raise ValueError(
            f"Fehler: Die Anzahl der Trainingsbilder darf hoechstens {MAX_TRAININGSBILDER} betragen."
        )
    return wert


def _gleiche_einstellungen(bisher, ergebnis):
    if not isinstance(bisher, dict):
        return False
    for name in ("snn", "ann"):
        alt = bisher.get(name)
        neu = ergebnis[name]
        if not isinstance(alt, dict):
            return False
        for feld in ("trainingsbilder", "testbilder"):
            if alt.get(feld) != neu.get(feld):
                return False
        zeit = alt.get("trainingszeit_s")
        if isinstance(zeit, bool) or not isinstance(zeit, (int, float)) or zeit < 0:
            return False
    return True


def _uebernehme_bisherige_zeiten(bisher, ergebnis):
    """Haelt die gemessene Trainingszeit bei unveraenderten Einstellungen stabil."""
    if not _gleiche_einstellungen(bisher, ergebnis):
        return
    for name in ("snn", "ann"):
        ergebnis[name]["trainingszeit_s"] = bisher[name]["trainingszeit_s"]


def fuehre_aus(anzahl):
    import torch

    from ann import trainiere_und_werte_aus as trainiere_ann
    from auswertung import (
        formatiere_zusammenfassung,
        lade_bisheriges_ergebnis,
        schreibe_ergebnis_atomar,
    )
    from daten import lade_datensatz
    from snn import trainiere_und_werte_aus as trainiere_snn

    torch.set_num_threads(1)
    try:
        datensatz = lade_datensatz(anzahl, TESTBILDER, STARTWERT)
    except OSError as fehler:
        sys.stderr.write(f"Fehler: {fehler}\n")
        return 1
    ergebnis = {
        "snn": trainiere_snn(datensatz),
        "ann": trainiere_ann(datensatz),
    }
    ziel = ergebnisdatei_pfad(ERGEBNISDATEI)
    _uebernehme_bisherige_zeiten(lade_bisheriges_ergebnis(ziel), ergebnis)
    try:
        schreibe_ergebnis_atomar(ziel, ergebnis)
    except OSError as fehler:
        sys.stderr.write(f"Fehler: Die Ergebnisdatei konnte nicht geschrieben werden: {fehler}\n")
        return 1
    print(formatiere_zusammenfassung(ergebnis))
    return 0


def _kind_arbeite(anzahl):
    if not pakete_vorhanden():
        raise SystemExit(starte_kindprozess(_kind_arbeite, anzahl))
    starte_elternwache()
    raise SystemExit(fuehre_aus(anzahl))


def main():
    try:
        anzahl = pruefe_eingabe(sys.argv[1:])
    except ValueError as fehler:
        sys.stderr.write(f"{fehler}\n")
        return 1
    if not pakete_vorhanden():
        return starte_kindprozess(_kind_arbeite, anzahl)
    return fuehre_aus(anzahl)


if __name__ == "__main__":
    sys.exit(main())
