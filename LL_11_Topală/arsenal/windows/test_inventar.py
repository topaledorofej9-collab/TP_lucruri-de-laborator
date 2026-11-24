"""Teste pentru clasele Proces si Eveniment din inventar.py (Lucrarea B4)."""

import pytest
from arsenal.windows.inventar import Proces, Eveniment


# ---------------------------------------------------------------------------
# Teste pentru Proces.e_suspect()
# ---------------------------------------------------------------------------

def test_proces_din_temp_e_suspect():
    p = Proces(1, "x.exe", "ana", "C:\\Users\\ana\\AppData\\Local\\Temp\\x.exe")
    assert p.e_suspect() is True


def test_proces_din_roaming_e_suspect():
    p = Proces(2, "svch0st.exe", "ana", "C:\\Users\\ana\\AppData\\Roaming\\svch0st.exe")
    assert p.e_suspect() is True


def test_proces_din_windows_nu_e_suspect():
    p = Proces(3, "svchost.exe", "SYSTEM", "C:\\Windows\\System32\\svchost.exe")
    assert p.e_suspect() is False


def test_proces_din_program_files_nu_e_suspect():
    p = Proces(4, "chrome.exe", "ana", "C:\\Program Files\\Google\\Chrome\\chrome.exe")
    assert p.e_suspect() is False


# ---------------------------------------------------------------------------
# Teste pentru Eveniment.e_suspect()
# ---------------------------------------------------------------------------

def test_eveniment_id_suspect_4625():
    e = Eveniment(4625, "warning", "Security", "administrator", "An account failed to log on")
    assert e.e_suspect() is True


def test_eveniment_id_suspect_1102():
    e = Eveniment(1102, "critical", "Security", "administrator", "The audit log was cleared")
    assert e.e_suspect() is True


def test_eveniment_id_suspect_7045():
    e = Eveniment(7045, "warning", "System", "SYSTEM", "A service was installed: WinUpdateSvc")
    assert e.e_suspect() is True


def test_eveniment_nivel_critical_e_suspect():
    e = Eveniment(9999, "critical", "Security", "admin", "Ceva critic")
    assert e.e_suspect() is True


def test_eveniment_info_id_obisnuit_nu_e_suspect():
    e = Eveniment(4624, "info", "Security", "ana", "An account was successfully logged on")
    assert e.e_suspect() is False


def test_eveniment_info_id_obisnuit_4672_nu_e_suspect():
    e = Eveniment(4672, "info", "Security", "ana", "Special privileges assigned to new logon")
    assert e.e_suspect() is False
