# Przeglądarka Aktów Prawnych (API Sejmu RP)

## 1. Dane autora

* **Imię i nazwisko:** Aliaksei Baranau
* **Numer albumu:** 347864
* **Przedmiot:** Podstawy Informatyki i Programowania

---

## 2. Cel i opis projektu

Celem projektu jest stworzenie aplikacji konsolowej (CLI) umożliwiającej przeglądanie aktów prawnych publikowanych przez Sejm Rzeczypospolitej Polskiej z wykorzystaniem publicznego API dostępnego pod adresem: https://api.sejm.gov.pl/eli_pl.html.

Aplikacja rozwiązuje problem ręcznego przeszukiwania stron internetowych, oferując czytelny interfejs tekstowy z obsługą kolorów (biblioteka `rich`) oraz spójną i przejrzystą prezentację danych.

### Główne funkcjonalności aplikacji

* **Pobieranie danych:** ładowanie list aktów z wybranego roku i wydawnictwa (Dziennik Ustaw lub Monitor Polski).
* **Wyszukiwanie i filtrowanie:** filtrowanie aktów po frazie w tytule oraz możliwość wyświetlenia wyłącznie aktów obowiązujących.
* **Prezentacja danych:** wyświetlanie sformatowanych tabel z metadanymi (tytuł, rok, status).
* **Obsługa plików PDF:** automatyczne pobieranie i otwieranie treści aktu w domyślnej aplikacji systemowej (Windows, Linux, macOS).
* **Stronicowanie:** nawigacja pomiędzy stronami wyników.

---

## 3. Struktura projektu i opis klas

Projekt został podzielony na logiczne moduły zgodnie z zasadami programowania obiektowego i separacji odpowiedzialności.

### `InterfejsSejmowy` (`interfejs.py`)

Klasa odpowiedzialna za warstwę prezentacji (UI). Dziedziczy po `cmd.Cmd`. Odpowiada za:

* interpretację poleceń wpisywanych przez użytkownika,
* wyświetlanie wyników w formie tabel przy użyciu biblioteki `rich`,
* obsługę komunikatów informacyjnych i błędów.

### `MenadzerAktow` (`logika_aktow.py`)

Klasa realizująca logikę biznesową aplikacji. Jej zadania to:

* przechowywanie stanu aplikacji (pełna i przefiltrowana lista aktów),
* filtrowanie aktów po tytule i statusie obowiązywania,
* obsługa stronicowania wyników,
* inicjowanie pobierania i otwierania plików PDF.

### `api_client.py`

Moduł odpowiedzialny za komunikację z API Sejmu RP. Zawiera funkcje realizujące:

* walidację danych wejściowych (kod wydawnictwa, rok, pozycja aktu),
* wysyłanie zapytań HTTP,
* pobieranie danych JSON oraz binarnych plików PDF.

### `obsluga_plikow.py`

Moduł pomocniczy do operacji wejścia/wyjścia:

* zapisywanie pobranych plików PDF na dysku lokalnym,
* otwieranie plików w domyślnej aplikacji systemowej z uwzględnieniem różnych systemów operacyjnych.

### `main.py`

Punkt wejścia do programu, odpowiedzialny za inicjalizację aplikacji i uruchomienie pętli głównej interfejsu.

---

## 4. Instrukcja użytkownika

### Instalacja i uruchomienie

1. Utwórz i aktywuj środowisko wirtualne:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Zainstaluj zależności:

```bash
pip install -r requirements.txt
```

3. Uruchom aplikację:

```bash
python main.py
```

### Dostępne komendy

Po uruchomieniu programu w trybie interaktywnym dostępne są następujące polecenia:

* `zaladuj <KOD> <ROK>` – pobiera bazę aktów (np. `zaladuj DU 2023`),
* `szukaj <FRAZA>` – filtruje listę aktów po tytule (puste wywołanie resetuje filtr),
* `obowiazujace` – wyświetla wyłącznie akty obowiązujące,
* `nastepna` / `poprzednia` – nawigacja pomiędzy stronami wyników,
* `otworz <NUMER>` – pobiera i otwiera PDF wybranego aktu,
* `wyjdz` – kończy działanie programu,
* `help` – wyświetla pomoc.

---

## 5. Część refleksyjna

### Zakres wykonanych prac

Zrealizowano wszystkie założone funkcjonalności projektu, w tym stabilną integrację z API Sejmu RP, filtrowanie i stronicowanie wyników oraz obsługę pobierania i otwierania plików PDF. Szczególną uwagę poświęcono czytelnej architekturze oraz odporności aplikacji na błędy wejścia/wyjścia.

### Napotkane trudności

Największym wyzwaniem technicznym okazało się testowanie aplikacji, w szczególności elementów odpowiedzialnych za komunikację z zewnętrznym API oraz operacje na plikach i integrację z systemem operacyjnym. Bezpośrednie testowanie takich fragmentów kodu prowadziłoby do zależności od dostępności sieci, API Sejmu oraz środowiska systemowego.

### Zastosowane rozwiązania

W celu rozwiązania tego problemu sięgnięto po bibliotekę pytest wraz z mechanizmem pytest-mock, który umożliwił mockowanie zapytań HTTP oraz wybranych funkcji systemowych. Pozwoliło to na tworzenie deterministycznych i powtarzalnych testów jednostkowych, niezależnych od czynników zewnętrznych.

### Możliwe kierunki rozwoju

W przyszłości projekt mógłby zostać rozszerzony o:

* mechanizm cache’owania danych (lokalne zapisywanie pobranych roczników),
* interfejs graficzny (GUI),
* bardziej zaawansowane opcje sortowania wyników.
