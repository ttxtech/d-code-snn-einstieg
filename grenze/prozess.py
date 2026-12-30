"""Adapter: Paketpruefung, Interpreterwechsel und Wache fuer den Elternprozess."""

import ctypes
import importlib.util
import multiprocessing
import os
import sys
import threading
import time
from pathlib import Path

PAKETE = ("torch", "torchvision", "snntorch")
_TRIED_ENV = "SNN_VERSUCHTE_INTERPRETER"
_KIND_ENV = "SNN_IM_KINDPROZESS"
_STILL_ACTIVE = 259
_PROCESS_QUERY_LIMITED_INFORMATION = 4096


def pakete_vorhanden():
    return all(importlib.util.find_spec(name) is not None for name in PAKETE)


def _normalisiert(pfad):
    return os.path.normcase(os.path.abspath(str(pfad)))


def _versuchte_interpreter():
    roh = os.environ.get(_TRIED_ENV, "")
    return {_normalisiert(teil) for teil in roh.split(os.pathsep) if teil}


def _kandidaten(versucht):
    pfade = []
    lokal = Path(__file__).resolve().parent.parent / ".venv" / "Scripts" / "python.exe"
    if lokal.is_file():
        pfade.append(lokal)
    for eintrag in os.environ.get("PATH", "").split(os.pathsep):
        if not eintrag:
            continue
        for name in ("python.exe", "python3.exe", "python"):
            pfad = Path(eintrag) / name
            if pfad.is_file():
                pfade.append(pfad)
    gefunden = []
    gesehen = set()
    for pfad in pfade:
        norm = _normalisiert(pfad)
        if norm in versucht or norm in gesehen:
            continue
        gesehen.add(norm)
        gefunden.append(str(pfad))
    return gefunden


def _standard_pfade(basis):
    pfade = [str(p) for p in sorted(basis.glob("python*.zip"))]
    pfade.extend([str(basis / "DLLs"), str(basis / "Lib"), str(basis)])
    return pfade


def _venv_basis(exe_ordner):
    if exe_ordner.name.lower() != "scripts":
        return None
    cfg = exe_ordner.parent / "pyvenv.cfg"
    if not cfg.is_file():
        return None
    try:
        inhalt = cfg.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return None
    for zeile in inhalt.splitlines():
        schluessel, trenner, wert = zeile.partition("=")
        if not trenner:
            continue
        if schluessel.strip().lower() != "home":
            continue
        if not wert.strip():
            continue
        return exe_ordner.parent, Path(wert.strip())
    return None


def _kind_sys_path(python):
    exe_ordner = Path(python).resolve().parent
    projekt = Path(__file__).resolve().parent.parent
    venv = _venv_basis(exe_ordner)
    basis = venv[1] if venv is not None else exe_ordner
    pfade = [str(projekt)]
    pfade.extend(_standard_pfade(basis))
    if venv is not None:
        wurzel = venv[0]
        pfade.extend([str(wurzel), str(wurzel / "Lib" / "site-packages")])
    pfade.append(str(basis / "Lib" / "site-packages"))
    return pfade


def starte_kindprozess(ziel, anzahl):
    versucht = _versuchte_interpreter()
    versucht.add(_normalisiert(sys.executable))
    os.environ[_TRIED_ENV] = os.pathsep.join(sorted(versucht))
    os.environ[_KIND_ENV] = "1"
    ctx = multiprocessing.get_context("spawn")
    letzter_fehler = None
    for python in _kandidaten(versucht):
        multiprocessing.set_executable(python)
        prozess = ctx.Process(target=ziel, args=(anzahl,))
        bisheriger_pfad = sys.path
        try:
            sys.path = _kind_sys_path(python)
            prozess.start()
        except (OSError, ValueError) as ausnahme:
            letzter_fehler = ausnahme
            sys.path = bisheriger_pfad
            continue
        sys.path = bisheriger_pfad
        prozess.join()
        code = prozess.exitcode
        if code is None:
            return 1
        return int(code)
    if letzter_fehler is not None:
        sys.stderr.write(
            f"Fehler: Der passende Python-Interpreter konnte nicht gestartet werden: {letzter_fehler}\n"
        )
        return 1
    sys.stderr.write(
        "Fehler: Die benoetigten Pakete torch, torchvision und snntorch sind nicht verfuegbar.\n"
    )
    return 1


def _eltern_lebt(eltern_id):
    if os.name != "nt":
        return os.getppid() == eltern_id
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.OpenProcess.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
    kernel32.OpenProcess.restype = ctypes.c_void_p
    kernel32.GetExitCodeProcess.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_ulong)]
    kernel32.GetExitCodeProcess.restype = ctypes.c_int
    kernel32.CloseHandle.argtypes = [ctypes.c_void_p]
    kernel32.CloseHandle.restype = ctypes.c_int
    handle = kernel32.OpenProcess(_PROCESS_QUERY_LIMITED_INFORMATION, 0, int(eltern_id))
    if not handle:
        return False
    code = ctypes.c_ulong(0)
    erfolg = kernel32.GetExitCodeProcess(handle, ctypes.byref(code))
    kernel32.CloseHandle(handle)
    return bool(erfolg) and code.value == _STILL_ACTIVE


def _wache(eltern_id):
    while True:
        time.sleep(0.2)
        if not _eltern_lebt(eltern_id):
            os._exit(3)


def starte_elternwache():
    if os.environ.get(_KIND_ENV) != "1":
        return None
    eltern_id = os.getppid()
    if not _eltern_lebt(eltern_id):
        os._exit(3)
    threading.Thread(target=_wache, args=(eltern_id,), daemon=True).start()
    return None
