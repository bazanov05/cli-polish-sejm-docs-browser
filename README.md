# Legal Acts Browser (Polish Sejm API)

## 1. Author Information

* **Full name:** Aliaksei Baranau
* **Course:** Fundamentals of Computer Science and Programming

---

## 2. Project Goal and Description

The goal of this project is to create a command-line (CLI) application for browsing legal acts published by the Polish Sejm (Parliament) using the public API available at: https://api.sejm.gov.pl/eli_pl.html.

The application solves the problem of manually searching through websites by offering a readable text-based interface with color support (via the `rich` library) and a consistent, clear presentation of data.

### Core Features

* **Data fetching:** loading lists of legal acts for a selected year and journal (Journal of Laws or Monitor Polski).
* **Search and filtering:** filtering acts by a phrase in the title, with the option to display only currently binding acts.
* **Data presentation:** displaying formatted tables with metadata (title, year, status).
* **PDF handling:** automatic downloading and opening of act content in the system's default application (Windows, Linux, macOS).
* **Pagination:** navigation between pages of results.

---

## 3. Project Structure and Class Descriptions

The project is divided into logical modules following the principles of object-oriented programming and separation of concerns.

### `InterfejsSejmowy` (`interfejs.py`)

Class responsible for the presentation layer (UI). Inherits from `cmd.Cmd`. Responsibilities:

* interpreting commands entered by the user,
* displaying results in table format using the `rich` library,
* handling informational messages and errors.

### `MenadzerAktow` (`logika_aktow.py`)

Class implementing the business logic of the application. Responsibilities:

* storing application state (full and filtered list of acts),
* filtering acts by title and binding status,
* managing result pagination,
* initiating PDF file download and opening.

### `api_client.py`

Module responsible for communication with the Polish Sejm API. Contains functions for:

* validating input data (journal code, year, act position),
* sending HTTP requests,
* fetching JSON data and binary PDF files.

### `obsluga_plikow.py`

Helper module for input/output operations:

* saving downloaded PDF files to local disk,
* opening files in the system's default application, with support for different operating systems.

### `main.py`

Application entry point, responsible for initializing the application and starting the main interface loop.

---

## 4. User Guide

### Installation and Setup

1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python main.py
```

### Available Commands

Once the program is running in interactive mode, the following commands are available:

* `zaladuj <CODE> <YEAR>` – fetches the act database (e.g. `zaladuj DU 2023`),
* `szukaj <PHRASE>` – filters the list of acts by title (empty call resets the filter),
* `obowiazujace` – displays only currently binding acts,
* `nastepna` / `poprzednia` – navigate between pages of results,
* `otworz <NUMBER>` – downloads and opens the PDF of the selected act,
* `wyjdz` – exits the program,
* `help` – displays help.

---

## 5. Reflections

### Scope of Work Completed

All planned project features were implemented, including stable integration with the Polish Sejm API, filtering and pagination of results, and support for downloading and opening PDF files. Particular attention was paid to a clean architecture and robustness against input/output errors.

### Challenges Encountered

The biggest technical challenge was testing the application, particularly the components responsible for communication with the external API and operations involving files and OS integration. Directly testing such code sections would create dependencies on network availability, the Sejm API, and the system environment.

### Solutions Applied

To address this, the `pytest` library was used together with the `pytest-mock` mechanism, which enabled mocking of HTTP requests and selected system functions. This allowed the creation of deterministic and repeatable unit tests, independent of external factors.

### Possible Future Improvements

In the future, the project could be extended with:

* a caching mechanism (locally saving downloaded yearly datasets),
* a graphical user interface (GUI),
* more advanced result sorting options.