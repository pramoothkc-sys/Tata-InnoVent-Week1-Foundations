# Development Environment Report – Day 2

Recorded from real verification checks on the local Windows machine.

| Tool / Component | Verified Value | Status |
|---|---|---|
| Operating System | Windows 11 (`Windows-11-10.0.26300-SP0`) | Verified |
| Python Version | `3.14.4` (`tags/v3.14.4:23116f9`, 64-bit) | Verified |
| Python Executable | `C:\Users\PRAMOOTH K C\AppData\Local\Programs\Python\Python314\python.exe` | Verified |
| Git Version | `git version 2.55.0.windows.4` | Verified |
| Code Editor | Visual Studio Code | Installed (shortcut present) |
| GitHub Repository | `https://github.com/pramoothkc-sys/Tata-InnoVent-Week1-Foundations` | Connected (`origin/main`) |

## Commands Used for Verification

```powershell
# Verify Python directly
& "C:\Users\PRAMOOTH K C\AppData\Local\Programs\Python\Python314\python.exe" --version

# Verify Git
git --version

# Check installed Python details via script
& "C:\Users\PRAMOOTH K C\AppData\Local\Programs\Python\Python314\python.exe" week-01-foundations/day-02-environment-setup/01_verify_environment.py
```

## Important Troubleshooting Note (Windows `python` Alias)

During verification, running `python --version` in the terminal resolved to:

```text
C:\Users\PRAMOOTH K C\AppData\Local\Microsoft\WindowsApps\python.exe
```

while `py --version` reported `No installed Python found!`. The actual working Python interpreter is installed at:

```text
C:\Users\PRAMOOTH K C\AppData\Local\Programs\Python\Python314\python.exe
```

### How to Fix (Optional, Student Action)

1. Press **Win + R**, type `sysdm.cpl`, go to **Advanced → Environment Variables**.
2. Under **User variables**, edit `Path` and add:
   - `C:\Users\PRAMOOTH K C\AppData\Local\Programs\Python\Python314\`
   - `C:\Users\PRAMOOTH K C\AppData\Local\Programs\Python\Python314\Scripts\`
3. Move them above `%USERPROFILE%\AppData\Local\Microsoft\WindowsApps`, or turn off the `python.exe` / `python3.exe` **App Execution Aliases** in Windows Settings.
4. Restart the terminal and verify `python --version` prints `Python 3.14.4`.

## Screenshot Checklist (`evidence/day-02/`)

- [ ] Terminal screenshot showing `python --version`
- [ ] Terminal screenshot showing `git --version`
- [ ] Screenshot showing `01_verify_environment.py` and `02_hello_innovent.py` running in VS Code / terminal
