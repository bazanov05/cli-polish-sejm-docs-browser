from api_client import pobierz_liste_aktow, pobierz_plik_aktu
from api_client import pobierz_dane_aktu
from obsluga_plikow import zapisz_plik, otworz_plik
from logika_aktow import MenedzerAktow
from pytest_mock import MockerFixture
import pytest


def test_przefiltruj_dane_happy_path():
    manager = MenedzerAktow()
    manager.wszystkie_akty = [
        {"title": "Ustawa o podatku dochodowym", "pos": 1},
        {"title": "Kodeks karny", "pos": 2},
        {"title": "Ustawa o lasach", "pos": 3}
    ]
    klucz = "lasach"
    manager.przefiltruj_dane(klucz)
    assert len(manager.przefiltrowane_akty) == 1
    assert manager.przefiltrowane_akty[0] == {"title": "Ustawa o lasach", "pos": 3}
