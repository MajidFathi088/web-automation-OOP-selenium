# Web Automation OOP (Selenium + Tkinter GUI)

An object-oriented browser automation project built with **Python**, **Selenium**, and a **Tkinter** desktop interface. It wraps Chrome WebDriver actions into a reusable `WebAutomation` class to automate login, form submission, and file downloads on DemoQA.

## Features
- Modular `WebAutomation` class (`main.py`) encapsulating browser setup, explicit waits (`WebDriverWait`), login, form filling, file download, and cleanup
- Desktop GUI (`gui.py`) built with Tkinter for entering credentials and form fields without editing code
- Automatic download directory configuration pointing to the current working directory

## Project Structure
- `main.py` — `WebAutomation` class with Selenium automation methods (`login`, `fill_form`, `download`, `close`)
- `gui.py` — Tkinter GUI frontend connected to `WebAutomation`

## Setup & Usage
1. Install Selenium:
   ```bash
   pip install selenium
   ```
2. Launch the desktop GUI:
   ```bash
   python gui.py
   ```
   Or run the headless/scripted workflow directly via `python main.py`.
