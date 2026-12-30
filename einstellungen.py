"""Platzhalter fuer einstellungen; die Umsetzung folgt im Bau."""


def __getattr__(name):
    raise NotImplementedError(f"einstellungen.{name} ist noch nicht umgesetzt.")
