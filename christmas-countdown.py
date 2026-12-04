
# ==================================================
# 🎄 CHRISTMAS COUNTDOWN
# An animated countdown to Christmas Day.
# ==================================================


# --------------------
# IMPORTS
# --------------------

import time
import sys
import shutil
from datetime import date


# --------------------
# DISPLAY FORMATTING
# --------------------

def center_text(text):
    """Center text based on terminal window width."""
    width = shutil.get_terminal_size().columns
    print(text.center(width))


# --------------------
# ANIMATION FUNCTIONS
# --------------------

def type_text(text, speed=0.04):
    """Type text one character at a time, starting at the center."""
    width = shutil.get_terminal_size().columns
    padding = max(0, (width - len(text)) // 2)

    # Print centering spaces instantly
    sys.stdout.write(" " * padding)
    sys.stdout.flush()

    # Animate only the actual text
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)

    print()


# --------------------
# COUNTDOWN CALCULATION
# --------------------

today = date.today()
christmas = date(2026, 12, 25)

days = (christmas - today).days

# Calculate countdown progress (0-100%)
progress = max(0, min(100, int((25 - days) / 25 * 100)))


# --------------------
# COUNTDOWN DISPLAY
# --------------------

print()

type_text("❄️  ✨  ❄️", 0.08)
type_text("🎄 CHRISTMAS COUNTDOWN 🎄", 0.07)
type_text("━━━━━━━━━━━━━━━━━━━━━━━━", 0.02)

print()

type_text(f"🎁 {days} DAYS LEFT 🎁", 0.06)

print()

type_text("December Magic", 0.06)
type_text(f"{progress}% complete", 0.06)

print()


# --------------------
# ANIMATED PROGRESS BAR
# --------------------

bar_width = 25

# Animate the bar from empty to the current progress
filled = progress // 4

for i in range(filled + 1):
    bar = "█" * i + "░" * (bar_width - i)
    bar_display = f"[{bar}]"

    width = shutil.get_terminal_size().columns

    sys.stdout.write("\r" + bar_display.center(width))
    sys.stdout.flush()

    time.sleep(0.08)

print("\n")


# --------------------
# CHRISTMAS FINALE
# --------------------

type_text("Making spirits bright... ☃️", 0.06)
type_text("━━━━━━━━━━━━━━━━━━━━━━━━", 0.02)
type_text("❤️ MERRY CHRISTMAS ❤️", 0.07)

print()


# --------------------
# EXIT
# --------------------

input("Press ENTER to close... ")
