from obsluga_plikow import zapisz_plik, otworz_plik
import pytest
from pytest_mock import MockerFixture


def test_zapisz_plik_happy_path(mocker: MockerFixture):
    mocker_otwarcie = mocker.patch("builtins.open", mocker.mock_open())
    sciezka = "/katalog/plik.pdf"
    dane = b'bajty pliku'
    mocker.patch("obsluga_plikow.os.path.exists", return_value=True)
    spodziewana_sciezka = zapisz_plik(sciezka, dane)
    mocker_otwarcie.assert_called_once_with(sciezka, 'wb')
    assert spodziewana_sciezka == sciezka
    mocker_otwarcie().write.assert_called_once_with(dane)


def test_zapisz_plik_folder_nie_istnieje(mocker: MockerFixture):
    mocker_otwarcie = mocker.patch("builtins.open", mocker.mock_open())
    sciezka = "/katalog/plik.pdf"
    dane = b'bajty pliku'
    mocker.patch("obsluga_plikow.os.path.exists", return_value=False)
    mock_makedirs = mocker.patch("obsluga_plikow.os.makedirs", return_value=True)
    spodziewana_sciezka = zapisz_plik(sciezka, dane)
    mocker_otwarcie.assert_called_once_with(sciezka, 'wb')
    mock_makedirs.assert_called_once_with("/katalog")
    mocker_otwarcie().write.assert_called_once_with(dane)
    assert spodziewana_sciezka == sciezka


def test_zapisz_plik_nie_udalo_sie_stworzyc_folderu(mocker: MockerFixture):
    sciezka = "/katalog/plik.pdf"
    dane = b'bajty pliku'
    mocker.patch("obsluga_plikow.os.path.exists", return_value=False)
    with pytest.raises(ValueError):
        mocker.patch("obsluga_plikow.os.makedirs", side_effect=OSError)
        zapisz_plik(sciezka, dane)


def test_zapisz_plik_pusta_sciezka():
    dane = b'bajty pliku'
    with pytest.raises(ValueError):
        zapisz_plik("", dane)


def test_zapisz_plik_nie_udalo_sie_utworzyc_pliku(mocker: MockerFixture):
    mocker.patch("obsluga_plikow.os.path.exists", return_value=True)
    mocker.patch("builtins.open", side_effect=OSError)
    dane = b'bajty pliku'
    sciezka = "/katalog/plik.pdf"
    with pytest.raises(ValueError):
        zapisz_plik(sciezka, dane)


def test_otworz_plik_happy_path_windows(mocker: MockerFixture):
    sciezka = "/katalog/plik.pdf"
    mocker.patch("obsluga_plikow.platform.system", return_value="Windows")
    mocker.patch("obsluga_plikow.os.path.exists", return_value=True)
    mocker.patch("obsluga_plikow.os.path.abspath", return_value=sciezka)
    mock_startfile = mocker.patch("obsluga_plikow.os.startfile", create=True)
    otworz_plik(sciezka)
    mock_startfile.assert_called_once_with(sciezka)


def test_otworz_plik_happy_path_linux(mocker: MockerFixture):
    sciezka = "/katalog/plik.pdf"
    mocker.patch("obsluga_plikow.platform.system", return_value="Linux")
    mocker.patch("obsluga_plikow.os.path.exists", return_value=True)
    mocker.patch("obsluga_plikow.os.path.abspath", return_value=sciezka)
    mock_call = mocker.patch("obsluga_plikow.subprocess.call")
    otworz_plik(sciezka)
    mock_call.assert_called_once_with(('xdg-open', sciezka))


def test_otworz_plik_happy_path_mac_os(mocker: MockerFixture):
    sciezka = "/katalog/plik.pdf"
    mocker.patch("obsluga_plikow.platform.system", return_value="Darwin")
    mocker.patch("obsluga_plikow.os.path.exists", return_value=True)
    mocker.patch("obsluga_plikow.os.path.abspath", return_value=sciezka)
    mock_call = mocker.patch("obsluga_plikow.subprocess.call")
    otworz_plik(sciezka)
    mock_call.assert_called_once_with(('open', sciezka))


def test_otworz_plik_nieoblugiwane_os(mocker: MockerFixture):
    sciezka = "/katalog/plik.pdf"
    mocker.patch("obsluga_plikow.platform.system", return_value="TempleOS")
    mocker.patch("obsluga_plikow.os.path.exists", return_value=True)
    mocker.patch("obsluga_plikow.os.path.abspath", return_value=sciezka)
    with pytest.raises(ValueError):
        otworz_plik(sciezka)


def test_otworz_plik_sciezka_nie_istnieje(mocker: MockerFixture):
    sciezka = "/katalog/plik.pdf"
    mocker.patch("obsluga_plikow.os.path.exists", return_value=False)
    with pytest.raises(ValueError):
        otworz_plik(sciezka)


def test_otworz_plik_awaria_aplikacji(mocker: MockerFixture):
    sciezka = "/katalog/plik.pdf"
    mocker.patch("obsluga_plikow.platform.system", return_value="Linux")
    mocker.patch("obsluga_plikow.os.path.exists", return_value=True)
    mocker.patch("obsluga_plikow.os.path.abspath", return_value=sciezka)
    mocker.patch("obsluga_plikow.subprocess.call", side_effect=OSError)
    with pytest.raises(ValueError):
        otworz_plik(sciezka)
