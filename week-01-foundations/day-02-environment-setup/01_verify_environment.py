"""
Day 2 - Verify Python Development Environment
Program: Tata InnoVent - Week 1 Foundations

Uses only built-in Python standard library modules (sys, platform)
so no external installation is required.
"""

import platform
import sys

print("=== Python Environment Verification ===")
print("Python Version   :", sys.version.split()[0])
print("Full Version Info:", sys.version)
print("Executable Path  :", sys.executable)
print("Operating System :", platform.platform())
print("Architecture     :", platform.machine())
print("\nIf you can see this message, Python is working correctly!")
