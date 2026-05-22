from api_client import pobierz_liste_aktow
from api_client import pobierz_plik_aktu
import pytest
from pytest_mock import MockerFixture


def test_pobierz_liste_aktow_happy_path(mocker: MockerFixture):
    udawana_odpowiedz = mocker.Mock()
    udawana_odpowiedz.status_code = 200
    udawana_odpowiedz.json.return_value = [{
        "title": "Testowa Ustawa",
        "pos": 1
        }]
    mocker.patch("api_client.requests.get", return_value=udawana_odpowiedz)
    wynik = pobierz_liste_aktow("DU", 2020)
    assert len(wynik) == 1
    assert wynik[0]['title'] == 'Testowa Ustawa'
    assert wynik[0]['pos'] == 1


def test_pobierz_liste_aktow_prawnych_bledny_kod_wydawnictwa(mocker):
    with pytest.raises(ValueError):
        pobierz_liste_aktow("MM", 2001)


def test_pobierz_liste_aktow_prawnych_bledny_rok(mocker: MockerFixture):
    with pytest.raises(ValueError):
        pobierz_liste_aktow("DU", 1917)


def test_pobierz_liste_aktow_prawnych_kod_malymi_literami(mocker):
    udawana_odpowiedz = mocker.Mock()
    udawana_odpowiedz.status_code = 200
    udawana_odpowiedz.json.return_value = [{
        "title": "Testowa Ustawa",
        "pos": 1
        }]
    mocker.patch("api_client.requests.get", return_value=udawana_odpowiedz)
    wynik = pobierz_liste_aktow("du", 2020)
    assert len(wynik) == 1
    assert wynik[0]['title'] == 'Testowa Ustawa'
    assert wynik[0]['pos'] == 1


def test_pobierz_liste_aktow_prawnych_blad_400(mocker):
    udawana_odpowiedz = mocker.Mock()
    udawana_odpowiedz.status_code = 400
    mocker.patch("api_client.requests.get", return_value=udawana_odpowiedz)
    with pytest.raises(ValueError):
        pobierz_liste_aktow("DU", 2020)


def test_pobierz_plik_aktu_happy_path(mocker):
    udawana_odpowiedz = mocker.Mock()
    udawana_odpowiedz.status_code = 200
    oczekiwane_bajty = b"bajty pliku"
    udawana_odpowiedz.content = oczekiwane_bajty
    mocker.patch("api_client.requests.get", return_value=udawana_odpowiedz)
    wynik = pobierz_plik_aktu("DU", 2020, 1)
    assert wynik == oczekiwane_bajty


def test_pobierz_plik_aktu_brak_pliku_404_nie_tworzy_pliku(mocker):
    udawana_odpowiedz = mocker.Mock()
    udawana_odpowiedz.status_code = 404
    mocker.patch("api_client.requests.get", return_value=udawana_odpowiedz)
    with pytest.raises(ValueError):
        pobierz_plik_aktu("DU", 2020, 99999)


def test_pobierz_plik_aktu_niepoprawna_pozycja():
    with pytest.raises(ValueError):
        pobierz_plik_aktu("DU", 2020, -5)

    with pytest.raises(ValueError):
        pobierz_plik_aktu("DU", 2020, 0)