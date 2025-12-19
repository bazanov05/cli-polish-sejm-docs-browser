from obsluga_plikow import zapisz_plik
import pytest
from pytest_mock import MockerFixture


def test_zapisz_plik_happy_path(mocker: MockerFixture):
    mocker_otwarcie = mocker.patch("builtins.open", mocker.mock_open())
    sciezka = "/katalog/plik.pdf"
    dane = b'bajty pliku'
    zapisz_plik(sciezka, dane)
    mocker_otwarcie .assert_called_once_with(sciezka, 'wb')
    mocker_otwarcie().write.assert_called_once_with(dane)


def test_zapisz_plik_pusta_sciezka():
    dane = b'bajty pliku'
    with pytest.raises(ValueError):
        zapisz_plik("", dane)
