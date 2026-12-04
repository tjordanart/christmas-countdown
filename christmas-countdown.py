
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
    """Display text one character at a time."""
    width = shutil.get_terminal_size().columns
    centered_text = text.center(width)

    for char in centered_text:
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
filled = progress // 4

for i in range(bar_width + 1):
    bar = "█" * i + "░" * (bar_width - i)

    # Center and animate the progress bar
    bar_display = f"[{bar}]"
    sys.stdout.write("\r" + bar_display.center(
        shutil.get_terminal_size().columns
    ))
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
