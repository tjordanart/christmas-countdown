import time
import sys
from datetime import date


# Types text one character at a time to create a typing animation
def type_text(text, speed=0.04):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()


# Calculate the number of days remaining until Christmas
today = date.today()
christmas = date(2026, 12, 25)

days = (christmas - today).days

# Calculate countdown progress as a percentage (0-100)
# The countdown starts on December 1 and ends on Christmas Day
progress = max(0, min(100, int((25 - days) / 25 * 100)))


# Display the animated Christmas countdown header
print()

type_text("       ❄️  ✨  ❄️", 0.08)
type_text("   🎄 CHRISTMAS COUNTDOWN 🎄", 0.07)
type_text("   ━━━━━━━━━━━━━━━━━━━━━", 0.02)

print()

# Display the number of days remaining
type_text(f"       🎁 {days} DAYS LEFT 🎁", 0.06)

print()

# Display the countdown progress percentage
type_text("       December Magic", 0.06)
type_text(f"       {progress}% complete", 0.06)

print()


# Animate the progress bar by filling it one character at a time
sys.stdout.write("   [")
sys.stdout.flush()

filled = progress // 4

for i in range(25):
    # Filled sections represent completed progress
    if i < filled:
        sys.stdout.write("█")
    else:
        # Empty sections represent remaining progress
        sys.stdout.write("░")

    sys.stdout.flush()
    time.sleep(0.08)

sys.stdout.write("]")
print()
print()


# Display the closing Christmas messages
type_text("   Making spirits bright... ☃️", 0.06)
type_text("   ━━━━━━━━━━━━━━━━━━━━━", 0.02)
type_text("       ❤️ MERRY CHRISTMAS ❤️", 0.07)

print()

# Keep the console window open until the user presses Enter
input("   Press ENTER to close... ")