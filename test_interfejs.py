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


def test_do_zaladuj_happy_path(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    args = "DU 2023"
    app.do_zaladuj(args)
    app.manager.zaladuj_dane.assert_called_once_with("DU", 2023)
    app.console.status.assert_called_once()
    assert app.prompt == "(DU/2023) > "
    assert app.numer_strony == 1


def test_do_zaladuj_za_malo_argumentow(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    args = "DU"
    app.do_zaladuj(args)
    app.console.print.assert_called_once()
    app.manager.zaladuj_dane.assert_not_called()


def test_do_zaladuj_niepoprawny_rok(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    args = "DU rok"
    app.do_zaladuj(args)
    app.console.print.assert_called_once()
    app.manager.zaladuj_dane.assert_not_called()


def test_do_zaladuj_awaria_sieci(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    args = "DU 2023"
    app.manager.zaladuj_dane.side_effect = ConnectionError
    app.do_zaladuj(args)
    app.console.print.assert_called_once()
    assert app.prompt == "(Sejm) > "


def test_do_szukaj(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    fraza = "podatek"
    app.do_szukaj(fraza)
    app.manager.przefiltruj_dane.assert_called_once_with(fraza)
    assert app.numer_strony == 1
    app.console.print.assert_called_once()


def test_do_nastepna_happy_path(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    app.manager.daj_strone.return_value = [
        {'title': 'Akt Testowy', 'year': 2024, 'status': 'obowiązujący'}
    ]
    app.do_nastepna("")
    assert app.numer_strony == 2
    app.manager.daj_strone.assert_called_with(2)


def test_daj_nastepna_ostatnia_strona(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    app.manager.daj_strone.return_value = []
    app.do_nastepna("")
    assert app.numer_strony == 1
    assert app.manager.daj_strone.call_count == 1
    app.console.print.assert_called_once()


def test_do_poprzednia_happy_path(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    app.numer_strony = 7
    app.manager.daj_strone.return_value = [
        {'title': 'Akt', 'year': 2023, 'status': 'ok'}
        ]
    app.do_poprzednia("")
    assert app.numer_strony == 6
    app.manager.daj_strone.assert_called_once_with(6)


def test_do_poprzednia_pierwsza_strona(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    app.numer_strony = 1
    app.do_poprzednia("")
    assert app.numer_strony == 1
    app.console.print.assert_called_once()
    app.manager.daj_strone.assert_not_called()


def test_do_otworz_happy_path(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    app.do_otworz('12')
    app.manager.pobierz_i_otworz_plik.assert_called_once_with(12)
    app.console.print.assert_called_once()


def test_do_otworz_bledny_indeks(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    app.do_otworz('dwa')
    app.manager.pobierz_i_otworz_plik.assert_not_called()
    assert app.console.print.call_count == 2


def test_do_otworz_wykroczono_poza_zakres(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    app.manager.pobierz_i_otworz_plik.side_effect = IndexError
    app.do_otworz("9999")
    app.manager.pobierz_i_otworz_plik.assert_called_once_with(9999)
    assert app.console.print.call_count == 2


def test_do_wyjdz(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    flaga = app.do_wyjdz("")
    assert flaga
    app.console.print.assert_called_once()


def test_default(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    komenda = "Nieznana komenda"
    app.default(komenda)
    assert app.console.print.call_count == 2


def test_do_obowiazujace(mocker: MockerFixture):
    mocker.patch("interfejs.Console")
    mocker.patch("interfejs.MenadzerAktow")
    app = InterfejsSejmowy()
    app.do_obowiazujace("")
    app.manager.filtruj_tylko_obowiazujace.assert_called_once()
    assert app.numer_strony == 1
    app.console.print.assert_called()
