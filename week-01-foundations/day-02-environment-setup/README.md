# Day 2 – Environment Setup

## 🎯 Objective

Verify Python and Git installations, practice creating and running `.py` files from the terminal, and document the local development environment accurately.

## 📂 Files in This Folder

| File | Description |
|---|---|
| `environment_report.md` | Accurate record of the verified Python, Git, OS, and editor setup, including a PATH troubleshooting note. |
| `01_verify_environment.py` | Displays Python version, executable path, and operating system details using Python's built-in `sys` and `platform` modules. |
| `02_hello_innovent.py` | Simple first Python script to confirm creating and running a `.py` file works properly. |

## ▶️ How to Run

From the repository root (`Tata-InnoVent-Week1-Foundations`):

```bash
python --version
git --version
python week-01-foundations/day-02-environment-setup/01_verify_environment.py
python week-01-foundations/day-02-environment-setup/02_hello_innovent.py
```

If `python` opens the Microsoft Store or fails to run on Windows, invoke the verified Python 3.14 executable directly:

```powershell
& "C:\Users\PRAMOOTH K C\AppData\Local\Programs\Python\Python314\python.exe" week-01-foundations/day-02-environment-setup/01_verify_environment.py
```

## 🛠️ Creating and Running a Python File (Quick Steps)

1. Open Visual Studio Code (or any text editor) and open the repository folder.
2. Create a new file ending in `.py` (for example, `02_hello_innovent.py`).
3. Write a simple Python statement like `print("Hello, Tata InnoVent!")` and save the file (`Ctrl + S`).
4. Open a terminal (`Ctrl + `` ` in VS Code).
5. Run `python filename.py` (or the full Python executable path above).
6. Save genuine screenshots of `python --version`, `git --version`, and your running script in `week-01-foundations/evidence/day-02/`.
