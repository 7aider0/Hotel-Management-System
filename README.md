# Hotel Management System

Setup and installation guide (Windows).

## Contents

1. [Clone the repository](#1-clone-the-repository)
2. [Create the virtual environment](#2-create-the-virtual-environment)
3. [Install the dependencies](#3-install-the-dependencies)
4. [Configure Supabase](#4-configure-supabase)
5. [Generate the interface files](#5-generate-the-interface-files)
6. [Run the application](#6-run-the-application)
7. [Team workflow](#7-team-workflow)

---

## 1. Clone the repository

```bash
git clone https://github.com/7aider0/Hotel-Management-System.git
cd Hotel-Management-System
```

Then open the project folder in PyCharm. Run all the commands below from the project root.

## 2. Create the virtual environment

`.venv` is not included in the repository, so each developer creates their own.

```bash
python -m venv .venv
.venv\Scripts\activate
```

## 3. Install the dependencies

```bash
pip install -r requirements.txt
```

This installs PySide6, face_recognition, OpenCV and the other libraries.

> **Note:** If `face_recognition` or `dlib` fails to install, additional Windows setup may be required.

## 4. Configure Supabase

The `.env` file is not included in the repository for security reasons.

1. Copy the example file:

   ```bash
   copy .env.example .env
   ```

2. Open `.env` and add the credentials shared with the team:

   ```env
   SUPABASE_URL=your_supabase_url
   SUPABASE_KEY=your_publishable_key
   ```

> **Warning:** Never commit `.env` or expose secret/service-role keys.

## 5. Generate the interface files

Keep the virtual environment activated.

### 5.1 UI files (`.ui` to Python)

```bash
pyside6-uic --from-imports UI/main_window/MainWindow.ui -o UI/main_window/MainWindow_UI.py
pyside6-uic --from-imports UI/pages/Home/HomePage.ui -o UI/pages/Home/HomePage_UI.py
pyside6-uic --from-imports UI/pages/Reservations/ReservationsPage.ui -o UI/pages/Reservations/ReservationsPage_UI.py
pyside6-uic --from-imports UI/pages/ClientSearch/ClientSearchPage.ui -o UI/pages/ClientSearch/ClientSearchPage_UI.py
pyside6-uic --from-imports UI/pages/Guests/GuestsPage.ui -o UI/pages/Guests/GuestsPage_UI.py
pyside6-uic --from-imports UI/pages/CheckIn/CheckInPage.ui -o UI/pages/CheckIn/CheckInPage_UI.py
pyside6-uic --from-imports UI/pages/Reports/ReportsPage.ui -o UI/pages/Reports/ReportsPage_UI.py
pyside6-uic --from-imports UI/pages/Settings/SettingsPage.ui -o UI/pages/Settings/SettingsPage_UI.py
```

### 5.2 Resource files (`.qrc` to Python)

```bash
pyside6-rcc UI/main_window/MainWindow_Resources.qrc -o UI/main_window/MainWindow_Resources_rc.py
pyside6-rcc UI/pages/Home/HomePage_Resources.qrc -o UI/pages/Home/HomePage_Resources_rc.py
pyside6-rcc UI/pages/Reservations/ReservationsPage_Resources.qrc -o UI/pages/Reservations/ReservationsPage_Resources_rc.py
pyside6-rcc UI/pages/ClientSearch/ClientSearchPage_Resources.qrc -o UI/pages/ClientSearch/ClientSearchPage_Resources_rc.py
pyside6-rcc UI/pages/Guests/GuestsPage_Resources.qrc -o UI/pages/Guests/GuestsPage_Resources_rc.py
pyside6-rcc UI/pages/CheckIn/CheckInPage_Resources.qrc -o UI/pages/CheckIn/CheckInPage_Resources_rc.py
pyside6-rcc UI/pages/Reports/ReportsPage_Resources.qrc -o UI/pages/Reports/ReportsPage_Resources_rc.py
pyside6-rcc UI/pages/Settings/SettingsPage_Resources.qrc -o UI/pages/Settings/SettingsPage_Resources_rc.py
```

> **Important:** Do not edit the generated `*_UI.py` or `*_Resources_rc.py` files by hand. Edit the `.ui` or `.qrc` file, then regenerate.

## 6. Run the application

Run the project's entry-point file from PyCharm. For example, if it is `main.py`:

```bash
python main.py
```

## 7. Team workflow

- Activate `.venv` before installing libraries or running the project.
- Pull the latest changes before starting work:

  ```bash
  git pull origin main
  ```

- Work on your assigned files or a feature branch to avoid conflicts.
- Commit and push your changes regularly.
- Never upload `.venv` or `.env` to GitHub.

**Happy coding!**
