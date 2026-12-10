import pyautogui
import pyperclip
import time
from datetime import datetime

# ---------- Date and time (automatic) ----------
now = datetime.now()
timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
file_date = now.strftime("%Y-%m-%d")

print("Date and time:", timestamp)
print("File date:", file_date)

# ---------- Safety ----------
pyautogui.FAILSAFE = True   # emergency stop: move mouse to the top-left corner

print("Starting in 5 seconds... don't touch the mouse or keyboard")
time.sleep(5)

# ---------- Open Chrome with the weather page ----------
pyautogui.hotkey("win", "r")
time.sleep(1)
pyautogui.write("chrome https://www.google.com/search?q=weather+tirunelveli", interval=0.05)
pyautogui.press("enter")
time.sleep(8)   # wait for Chrome and the page to load

# ---------- Copy the weather sentence ----------
pyperclip.copy("")                       # clear old clipboard
pyautogui.tripleClick(312, 436)          # select the whole sentence
time.sleep(1)
pyautogui.hotkey("ctrl", "c")            # copy
time.sleep(1)

data = pyperclip.paste()
print("Copied data:", data)
pyautogui.alert("Copied: " + data)
# ---------- Open Excel ----------
pyautogui.press("win")
time.sleep(2)
pyautogui.write("excel", interval=0.1)
time.sleep(2)
pyautogui.press("enter")
time.sleep(15)                  # Excel is slow to open

pyautogui.hotkey("ctrl", "n")   # new blank workbook
time.sleep(4)

# ---------- Type the header row ----------
pyautogui.write("Date and Time")
pyautogui.press("tab")
pyautogui.write("Weather Data")
pyautogui.press("tab")
pyautogui.write("Comment")
pyautogui.press("enter")        # goes to the next row, column A

# ---------- Type the data row ----------
pyautogui.write(timestamp)
pyautogui.press("tab")
pyautogui.write(data)
pyautogui.press("tab")
pyautogui.write("Good for outdoor activities")
pyautogui.press("enter")
# ---------- Make columns wide ----------
pyautogui.hotkey("ctrl", "a")
pyautogui.press("alt")
pyautogui.press("h")
pyautogui.press("o")
pyautogui.press("i")
time.sleep(1)
pyautogui.hotkey("ctrl", "home")
time.sleep(1)

# ---------- Save Excel with today's date ----------
import os
excel_path = os.path.join(os.getcwd(), f"daily_report_{file_date}.xlsx")

pyautogui.press("f12")
time.sleep(3)
pyautogui.write(excel_path, interval=0.02)
pyautogui.press("enter")
time.sleep(3)

# ---------- Screenshot ----------
screenshot_path = os.path.join(os.getcwd(), f"screenshot_{file_date}.png")
pyautogui.screenshot(screenshot_path)

print("Excel saved:", excel_path)
print("Screenshot saved:", screenshot_path)