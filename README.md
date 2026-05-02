# ⚡ Daily Workout App — Windows Desktop

A translucent, always-on-top workout tracker with a system tray icon.

---

## Features
- 🪟 **Translucent floating window** — sits on your desktop, out of the way
- 🖱️ **Click to focus** — opacity increases when you hover
- 📌 **Always on top** — never buried behind other windows
- ✅ **Check off exercises** as you complete them
- 📊 **Progress bar** tracks completion
- 🗂️ **System tray icon** — hide/show the window from the taskbar tray
- 📅 **Auto-loads today's workout** (Monday–Sunday schedule)
- 🖱️ **Draggable** — move it anywhere on screen

---

## Setup (First Time)

### Step 1 — Install Python
Download Python 3.10+ from https://www.python.org/downloads/
✅ Check "Add Python to PATH" during install.

### Step 2 — Install dependencies
Open a Command Prompt in this folder and run:

```
pip install -r requirements.txt
```

### Step 3 — Run the app
```
python workout_app.py
```

---

## Run on Windows Startup (Optional)

To launch automatically when you log in:

1. Press `Win + R`, type `shell:startup`, press Enter
2. Create a shortcut to `workout_app.py` in that folder
   - Right-click → New → Shortcut
   - Target: `pythonw.exe "C:\path\to\workout_app.py"`
   - (`pythonw` runs without a console window)

---

## Usage

| Action | How |
|---|---|
| Move window | Click & drag the header bar |
| Check exercise | Click anywhere on the exercise row |
| Hide window | Click ✕ in the top-right |
| Show window | Double-click the tray icon |
| Quit | Right-click tray icon → Quit |
| Reset today | Click "↺ Reset Today" at the bottom |

---

## Workout Schedule

| Day | Focus |
|---|---|
| Monday | 💪 Upper Body Power |
| Tuesday | 🦵 Lower Body Burn |
| Wednesday | 🔥 Core & Cardio |
| Thursday | 🏋️ Full Body Strength |
| Friday | ⚡ HIIT Blast |
| Saturday | 🧘 Mobility & Stretch |
| Sunday | ☀️ Active Rest Day |

---

## Customizing Workouts

Open `workout_app.py` in any text editor and find the `WORKOUTS` dictionary near the top. You can edit exercise names, reps, or add entirely new days.

---

## Troubleshooting

**Tray icon not showing?**
Run: `pip install pystray Pillow`

**Window not appearing?**
Check that Python is installed and run: `python --version`

**"Module not found" error?**
Run: `pip install -r requirements.txt`
