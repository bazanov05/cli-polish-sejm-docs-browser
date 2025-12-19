from api_client import pobierz_liste_aktow, pobierz_dane_aktu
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


def test_pobierz_dane_aktu_happy_path(mocker):
    udawane_dane = mocker.Mock()
    udawane_dane.status_code = 200
    udawane_dane.json.return_value = {
        "title": "Testowa Ustawa",
        "status": "nieaktywny",
        "announcementDate": "2019-12-23"}
    mocker.patch("api_client.requests.get", return_value=udawane_dane)
    slownik_z_danymi = pobierz_dane_aktu("DU", 2020, 10)
    assert slownik_z_danymi['tytuł'] == "Testowa Ustawa"
    assert slownik_z_danymi['data wydania'] == "2019-12-23"
    assert slownik_z_danymi["status"] == 'nieaktywny'


def test_pobierz_dane_aktu_ujemna_pozycja_aktu(mocker):
    with pytest.raises(ValueError):
        pobierz_dane_aktu("DU", 2020, -10)


def test_pobierz_dane_aktu_zerowa_pozycja_aktu(mocker):
    with pytest.raises(ValueError):
        pobierz_dane_aktu("DU", 2020, 0)


def test_pobierz_dane_aktu_brak_zasobu_404(mocker):
    udawane_dane = mocker.Mock()
    udawane_dane.status_code = 404
    mocker.patch("api_client.requests.get", return_value=udawane_dane)
    with pytest.raises(ValueError, match="Nie znaleziono zasobu"):
        pobierz_dane_aktu("DU", 2020, 9999)


def test_pobierz_plik_aktu_happy_path(mocker):
    udawana_odpowiedz = mocker.Mock()
    udawana_odpowiedz.status_code = 200
    udawana_odpowiedz.content = b"bajty pliku"
    mocker.patch("api_client.requests.get", return_value=udawana_odpowiedz)
    udawane_otwarcie = mocker.patch("builtins.open", mocker.mock_open())
    sciezka_zapisu = "moj_folder/ustawa.pdf"
    wynik = pobierz_plik_aktu("DU", 2020, 1, sciezka_zapisu)
    assert wynik == sciezka_zapisu
    udawane_otwarcie.assert_called_once_with(sciezka_zapisu, "wb")


def test_pobierz_plik_aktu_brak_pliku_404_nie_tworzy_pliku(mocker):
    udawana_odpowiedz = mocker.Mock()
    udawana_odpowiedz.status_code = 404
    mocker.patch("api_client.requests.get", return_value=udawana_odpowiedz)
    with pytest.raises(ValueError):
        pobierz_plik_aktu("DU", 2020, 1, "nieistniejacy.pdf")
