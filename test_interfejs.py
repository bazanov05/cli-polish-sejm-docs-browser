from interfejs import InterfejsSejmowy
from pytest_mock import MockerFixture


def test_wyswietl_tabele_wynikow(mocker: MockerFixture):
    mocker_consola = mocker.patch("interfejs.Console")
    mocker_menadzer = mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    app.numer_strony = 1
    app.manager.daj_strone.return_value = [
        {"title": "Ustawa Testowa", "year": 2024, "status": "obowiązujący"}
    ]
    app._wyswietl_tabele_wynikow()
    app.manager.daj_strone.assert_called_once_with(1)
    mocker_menadzer.assert_called_once()
    mocker_consola.assert_called_once()
    app.console.print.assert_called_once()
