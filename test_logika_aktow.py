from api_client import pobierz_liste_aktow, pobierz_plik_aktu
from api_client import pobierz_dane_aktu
from obsluga_plikow import zapisz_plik, otworz_plik
from logika_aktow import MenadzerAktow
from pytest_mock import MockerFixture
import pytest


def test_przefiltruj_dane_happy_path():
    manager = MenadzerAktow()
    manager.wszystkie_akty = [
        {"title": "Ustawa o podatku dochodowym", "pos": 1},
        {"title": "Kodeks karny", "pos": 2},
        {"title": "Ustawa o lasach", "pos": 3}
    ]
    klucz = "lasach"
    manager.przefiltruj_dane(klucz)
    assert len(manager.przefiltrowane_akty) == 1
    assert manager.przefiltrowane_akty[0] == {"title": "Ustawa o lasach", "pos": 3}


def test_przefiltruj_dane_podano_pusty_klucz():
    manager = MenadzerAktow()
    manager.wszystkie_akty = [
        {"title": "Ustawa o podatku dochodowym", "pos": 1},
        {"title": "Kodeks karny", "pos": 2},
        {"title": "Ustawa o lasach", "pos": 3}
    ]
    klucz = ""
    manager.przefiltruj_dane(klucz)
    assert len(manager.przefiltrowane_akty) == 3
    assert manager.przefiltrowane_akty == manager.wszystkie_akty


def test_przefiltruj_dane_nie_znaleziono_klucza():
    manager = MenadzerAktow()
    manager.wszystkie_akty = [
        {"title": "Ustawa o podatku dochodowym", "pos": 1},
        {"title": "Kodeks karny", "pos": 2},
        {"title": "Ustawa o lasach", "pos": 3}
    ]
    klucz = "prawo"
    manager.przefiltruj_dane(klucz)
    assert len(manager.przefiltrowane_akty) == 0


def test_przefiltruj_dane_podano_klucz_z_wielkiej_litery():
    manager = MenadzerAktow()
    manager.wszystkie_akty = [
        {"title": "Ustawa o podatku dochodowym", "pos": 1},
        {"title": "Kodeks karny", "pos": 2},
        {"title": "Ustawa o lasach", "pos": 3}
    ]
    klucz = "Lasach"
    manager.przefiltruj_dane(klucz)
    assert len(manager.przefiltrowane_akty) == 1
    assert manager.przefiltrowane_akty[0] == {"title": "Ustawa o lasach", "pos": 3}


def test_przefiltruj_dane_tytul_w_bazie_z_wielkiej_litery():
    manager = MenadzerAktow()
    manager.wszystkie_akty = [
        {"title": "USTAWA O VAT", "pos": 1}
    ]
    klucz = "vat"
    manager.przefiltruj_dane(klucz)
    assert len(manager.przefiltrowane_akty) == 1
    assert manager.przefiltrowane_akty[0]["title"] == "USTAWA O VAT"