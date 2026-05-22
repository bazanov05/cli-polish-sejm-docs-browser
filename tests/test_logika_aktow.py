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


def test_filtruj_tylko_obowiazujace_happy_path():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = [
        {"title": "A", "status": "obowiązujący"},
        {"title": "Kodeks karny", "status": "Nieznany"},
        {"title": "Ustawa o lasach", "status": "Uchylony"}
    ]
    manager.filtruj_tylko_obowiazujace()
    assert len(manager.przefiltrowane_akty) == 1
    assert manager.przefiltrowane_akty[0] == {"title": "A", "status": "obowiązujący"}


def test_filtruj_tylko_obowiazujace_brak_obowiaz_aktow():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = [
        {"title": "Ustawa o lasach", "status": "Uchylony"}
    ]
    manager.filtruj_tylko_obowiazujace()
    assert len(manager.przefiltrowane_akty) == 0


def test_filtruj_tylko_obowiazujace_rozne_wielkosci_liter():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = [
        {"title": "Akt A", "status": "Obowiązujący"},
        {"title": "Akt B", "status": "OBOWIĄZUJĄCY"},
        {"title": "Akt C", "status": "obowiązujący"}
    ]
    manager.filtruj_tylko_obowiazujace()
    assert len(manager.przefiltrowane_akty) == 3


def test_filtruj_tylko_obowiazujace_brak_klucza_status():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = [
        {"title": "Akt bez statusu", "year": 1920},
        {"title": "Akt poprawny", "status": "obowiązujący"}
    ]
    manager.filtruj_tylko_obowiazujace()
    assert len(manager.przefiltrowane_akty) == 1
    assert manager.przefiltrowane_akty[0]["title"] == "Akt poprawny"


def test_daj_strone_happy_path():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = list(range(25))
    strona_2 = manager.daj_strone(2)
    assert len(strona_2) == 10
    assert strona_2[-1] == 19
    assert strona_2[0] == 10


def test_daj_strone_urwany_koniec():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = list(range(25))
    strona_3 = manager.daj_strone(3)
    assert len(strona_3) == 5
    assert strona_3[0] == 20
    assert strona_3[-1] == 24


def test_daj_strone_za_duzy_numer_strony():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = list(range(25))
    strona = manager.daj_strone(100)
    assert len(strona) == 0


def test_daj_strone_inny_rozmiar_strony():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = list(range(25))
    strona_3 = manager.daj_strone(3, 5)
    assert len(strona_3) == 5
    assert strona_3[0] == 10
    assert strona_3[-1] == 14


def test_daj_strone_na_pustej_liscie():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = []
    strona = manager.daj_strone(1)
    assert len(strona) == 0
    assert strona == []


def test_daj_strone_pierwsza():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = list(range(25))
    strona_1 = manager.daj_strone(1)
    assert strona_1[0] == 0
    assert len(strona_1) == 10


def test_daj_strone_podano_strone_nr_0():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = list(range(25))
    with pytest.raises(ValueError):
        manager.daj_strone(0)


def test_daj_strone_podano_strone_ujemna():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = list(range(25))
    with pytest.raises(ValueError):
        manager.daj_strone(-45)


def test_pobierz_i_otworz_plik(mocker: MockerFixture):
    manager = MenadzerAktow()
    manager.obecny_kod = "DU"
    manager.przefiltrowane_akty = [
        {"year": 2024, "pos": 100, "title": "Ustawa Testowa"}
    ]
    mock_pobierz = mocker.patch(
        "logika_aktow.pobierz_plik_aktu", return_value=b'bajty_pliku'
        )
    mock_zapisz = mocker.patch(
        "logika_aktow.zapisz_plik", return_value="C:/fake/DU_2024_100.pdf"
        )
    mock_otworz = mocker.patch("logika_aktow.otworz_plik")
    manager.pobierz_i_otworz_plik(1)
    mock_pobierz.assert_called_once_with("DU", 2024, 100)
    mock_zapisz.assert_called_once_with(
        "DU_2024_100.pdf", b'bajty_pliku'
        )
    mock_otworz.assert_called_once()


def test_pobierz_i_otworz_plik_zly_indeks():
    manager = MenadzerAktow()
    manager.przefiltrowane_akty = [{"title": "Akt 1"}]
    with pytest.raises(IndexError):
        manager.pobierz_i_otworz_plik(5)
