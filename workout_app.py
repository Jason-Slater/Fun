import tkinter as tk
from tkinter import font as tkfont
import threading
import datetime
import webbrowser

try:
    import pystray
    from PIL import Image, ImageDraw
    TRAY_AVAILABLE = True
except ImportError:
    TRAY_AVAILABLE = False

# ── Exercise Data ─────────────────────────────────────────────────────────────
# Each exercise: (Name, Detail, YouTube/URL link)

DAILY_CARDIO = [
    ("Elliptical",   "20 min · moderate pace",  "https://www.youtube.com/watch?v=7FVtYVFnAMY"),
    ("Stair Master", "20 flights · steady climb","https://www.youtube.com/watch?v=LKn_MQ7RJCE"),
]

WORKOUTS = {
    "Monday": {
        "label": "Upper Body Power", "emoji": "💪", "color": "#FF6B6B",
        "exercises": [
            ("Push-Ups",       "3 × 15 reps",      "https://www.youtube.com/watch?v=IODxDxX7oi4"),
            ("Dumbbell Rows",  "3 × 12 reps each", "https://www.youtube.com/watch?v=roCP6wCXPqo"),
            ("Shoulder Press", "3 × 10 reps",      "https://www.youtube.com/watch?v=qEwKCR5JCog"),
            ("Bicep Curls",    "3 × 12 reps",      "https://www.youtube.com/watch?v=ykJmrZ5v0Oo"),
            ("Tricep Dips",    "3 × 15 reps",      "https://www.youtube.com/watch?v=0326dy_-CzM"),
            ("Plank",          "3 × 45 sec",        "https://www.youtube.com/watch?v=ASdvN_XEl_c"),
        ]
    },
    "Tuesday": {
        "label": "Lower Body Burn", "emoji": "🦵", "color": "#4ECDC4",
        "exercises": [
            ("Squats",        "4 × 15 reps",      "https://www.youtube.com/watch?v=aclHkVaku9U"),
            ("Lunges",        "3 × 12 reps each", "https://www.youtube.com/watch?v=QOVaHwm-Q6U"),
            ("Glute Bridges", "3 × 20 reps",      "https://www.youtube.com/watch?v=OUgsJ8-Vi0E"),
            ("Calf Raises",   "3 × 20 reps",      "https://www.youtube.com/watch?v=-M4-G8p1fCI"),
            ("Wall Sit",      "3 × 45 sec",        "https://www.youtube.com/watch?v=y-wV4Venusw"),
            ("Jump Squats",   "3 × 10 reps",      "https://www.youtube.com/watch?v=CVaEhXotL7M"),
        ]
    },
    "Wednesday": {
        "label": "Core & Cardio", "emoji": "🔥", "color": "#FFE66D",
        "exercises": [
            ("Jumping Jacks",    "3 × 40 reps", "https://www.youtube.com/watch?v=iSSAk4XCsRA"),
            ("Mountain Climbers","3 × 30 sec",  "https://www.youtube.com/watch?v=nmwgirgXLYM"),
            ("Crunches",         "3 × 20 reps", "https://www.youtube.com/watch?v=Xyd_fa5zoEU"),
            ("Bicycle Kicks",    "3 × 20 reps", "https://www.youtube.com/watch?v=9FGilxCbdz8"),
            ("Burpees",          "3 × 10 reps", "https://www.youtube.com/watch?v=dZgVxmf6jkA"),
            ("Russian Twists",   "3 × 20 reps", "https://www.youtube.com/watch?v=wkD8rjkodUI"),
        ]
    },
    "Thursday": {
        "label": "Full Body Strength", "emoji": "🏋️", "color": "#A29BFE",
        "exercises": [
            ("Deadlifts (RDL)", "4 × 10 reps",     "https://www.youtube.com/watch?v=op9kVnSso6Q"),
            ("Bent-Over Rows",  "3 × 12 reps",     "https://www.youtube.com/watch?v=6TSP1TRMUzs"),
            ("Chest Press",     "3 × 12 reps",     "https://www.youtube.com/watch?v=rT7DgCr-3pg"),
            ("Goblet Squat",    "3 × 15 reps",     "https://www.youtube.com/watch?v=MeIiIdhvXT4"),
            ("Side Plank",      "3 × 30 sec each", "https://www.youtube.com/watch?v=K2KACpntCFM"),
            ("Superman Hold",   "3 × 15 reps",     "https://www.youtube.com/watch?v=z6PJMT2y8GQ"),
        ]
    },
    "Friday": {
        "label": "HIIT Blast", "emoji": "⚡", "color": "#FD79A8",
        "exercises": [
            ("High Knees",          "4 × 30 sec", "https://www.youtube.com/watch?v=ZZZoCNMU48U"),
            ("Push-Up to T",        "3 × 10 reps","https://www.youtube.com/watch?v=N-8TkBARBLM"),
            ("Squat Jumps",         "4 × 12 reps","https://www.youtube.com/watch?v=CVaEhXotL7M"),
            ("Plank Jacks",         "3 × 20 reps","https://www.youtube.com/watch?v=5_OBR0p2yOs"),
            ("Speed Skaters",       "3 × 20 reps","https://www.youtube.com/watch?v=NKL4gSf4sW4"),
            ("Burpee to Tuck Jump", "3 × 8 reps", "https://www.youtube.com/watch?v=dZgVxmf6jkA"),
        ]
    },
    "Saturday": {
        "label": "Mobility & Stretch", "emoji": "🧘", "color": "#55EFC4",
        "exercises": [
            ("Hip Flexor Stretch", "2 × 60 sec each", "https://www.youtube.com/watch?v=YQmpO9VT2X4"),
            ("Downward Dog",       "2 × 45 sec",       "https://www.youtube.com/watch?v=EC7RGJ975iM"),
            ("Pigeon Pose",        "2 × 60 sec each", "https://www.youtube.com/watch?v=XG-z63XkGq0"),
            ("Cat-Cow Stretch",    "2 × 10 reps",      "https://www.youtube.com/watch?v=kqnua4rHVVA"),
            ("Thoracic Rotation",  "2 × 10 each",      "https://www.youtube.com/watch?v=2_aCYREfaXE"),
            ("Child's Pose",       "2 × 60 sec",       "https://www.youtube.com/watch?v=eqVMAPM00DM"),
        ]
    },
    "Sunday": {
        "label": "Active Rest Day", "emoji": "☀️", "color": "#FDCB6E",
        "exercises": [
            ("10-min Walk",      "1 × easy pace", "https://www.youtube.com/watch?v=PNbg40i3xEM"),
            ("Neck Rolls",       "2 × 10 each",   "https://www.youtube.com/watch?v=xhMTX6QSqwA"),
            ("Shoulder Circles", "2 × 10 each",   "https://www.youtube.com/watch?v=5oBTVxqvQtY"),
            ("Leg Swings",       "2 × 15 each",   "https://www.youtube.com/watch?v=K1f-Ik2_FbQ"),
            ("Deep Breathing",   "5 × 5 breaths", "https://www.youtube.com/watch?v=tybOi4hjZFQ"),
            ("Foam Rolling",     "1 × 5 minutes", "https://www.youtube.com/watch?v=ckO-X-A7SoQ"),
        ]
    },
}

# ── App ───────────────────────────────────────────────────────────────────────

class WorkoutApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Daily Workout")
        self.is_visible = True
        self.check_vars = []
        self.tray_icon  = None
        self._accent    = "#FF6B6B"
        self._total     = 0

        self._setup_window()
        self._build_ui()
        self._setup_drag()

        if TRAY_AVAILABLE:
            self._setup_tray()

        self.root.bind("<Enter>", self._on_enter)
        self.root.bind("<Leave>", self._on_leave)

    # ── Window ────────────────────────────────────────────────────────────────

    def _setup_window(self):
        w, h = 360, 630
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x  = sw - w - 30
        y  = max((sh - h) // 2, 30)
        self.root.geometry(f"{w}x{h}+{x}+{y}")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.82)
        self.root.configure(bg="#0d0d0d")
        self.root.resizable(False, False)

    def _on_enter(self, e):
        self.root.attributes("-alpha", 0.97)

    def _on_leave(self, e):
        self.root.attributes("-alpha", 0.82)

    # ── Drag ──────────────────────────────────────────────────────────────────

    def _setup_drag(self):
        self._drag_x = 0
        self._drag_y = 0

    def _start_drag(self, e):
        self._drag_x = e.x
        self._drag_y = e.y

    def _do_drag(self, e):
        dx = e.x - self._drag_x
        dy = e.y - self._drag_y
        self.root.geometry(f"+{self.root.winfo_x()+dx}+{self.root.winfo_y()+dy}")

    # ── UI ────────────────────────────────────────────────────────────────────

    def _build_ui(self):
        today  = datetime.datetime.now().strftime("%A")
        data   = WORKOUTS.get(today, WORKOUTS["Monday"])
        accent = data["color"]
        self._accent = accent

        all_exercises  = DAILY_CARDIO + list(data["exercises"])
        self._total    = len(all_exercises)

        # Fonts
        f_title   = tkfont.Font(family="Segoe UI", size=11, weight="bold")
        f_day     = tkfont.Font(family="Segoe UI", size=17, weight="bold")
        f_sublbl  = tkfont.Font(family="Segoe UI", size=9)
        f_section = tkfont.Font(family="Segoe UI", size=8,  weight="bold")
        f_name    = tkfont.Font(family="Segoe UI", size=10, weight="bold")
        f_detail  = tkfont.Font(family="Segoe UI", size=9)
        f_link    = tkfont.Font(family="Segoe UI", size=8,  underline=True)
        f_btn     = tkfont.Font(family="Segoe UI", size=8)
        f_prog    = tkfont.Font(family="Segoe UI", size=9)

        # ── Header (draggable) ────────────────────────────────────────────────
        header = tk.Frame(self.root, bg="#161616", height=44)
        header.pack(fill="x")
        header.pack_propagate(False)
        header.bind("<ButtonPress-1>", self._start_drag)
        header.bind("<B1-Motion>",     self._do_drag)

        tk.Label(header, text="⚡ DAILY WORKOUT", font=f_title,
                 fg=accent, bg="#161616").place(x=14, y=12)

        close_btn = tk.Label(header, text="✕", font=f_btn,
                             fg="#555", bg="#161616", cursor="hand2")
        close_btn.place(relx=1.0, x=-14, y=14, anchor="ne")
        close_btn.bind("<Button-1>", lambda e: self._hide_window())
        close_btn.bind("<Enter>",    lambda e: close_btn.config(fg="#ff4444"))
        close_btn.bind("<Leave>",    lambda e: close_btn.config(fg="#555"))

        tk.Frame(self.root, bg=accent, height=2).pack(fill="x")

        # ── Day card ──────────────────────────────────────────────────────────
        day_frame = tk.Frame(self.root, bg="#111111", pady=8)
        day_frame.pack(fill="x", padx=14, pady=(10, 0))

        tk.Label(day_frame, text=f"{data['emoji']}  {today.upper()}",
                 font=f_day, fg="#ffffff", bg="#111111").pack(anchor="w", padx=10)
        tk.Label(day_frame, text=data["label"],
                 font=f_sublbl, fg=accent, bg="#111111").pack(anchor="w", padx=10, pady=(0, 2))

        # ── Progress bar ──────────────────────────────────────────────────────
        prog_outer = tk.Frame(self.root, bg="#0d0d0d")
        prog_outer.pack(fill="x", padx=14, pady=(8, 2))

        self.prog_label = tk.Label(prog_outer,
                                   text=f"0 / {self._total} done",
                                   font=f_prog, fg="#888", bg="#0d0d0d")
        self.prog_label.pack(anchor="w")

        self.canvas_prog = tk.Canvas(prog_outer, height=5,
                                     bg="#222", highlightthickness=0)
        self.canvas_prog.pack(fill="x", pady=(3, 0))

        # ── Scrollable list ───────────────────────────────────────────────────
        scroll_container = tk.Frame(self.root, bg="#0d0d0d")
        scroll_container.pack(fill="both", expand=True, padx=14, pady=6)

        canvas = tk.Canvas(scroll_container, bg="#0d0d0d",
                           highlightthickness=0, bd=0)
        scrollbar = tk.Scrollbar(scroll_container, orient="vertical",
                                 command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        list_frame = tk.Frame(canvas, bg="#0d0d0d")
        cw = canvas.create_window((0, 0), window=list_frame, anchor="nw")

        def _on_list_configure(e):
            canvas.configure(scrollregion=canvas.bbox("all"))

        def _on_canvas_configure(e):
            canvas.itemconfig(cw, width=e.width)

        list_frame.bind("<Configure>", _on_list_configure)
        canvas.bind("<Configure>",     _on_canvas_configure)
        canvas.bind_all("<MouseWheel>",
                        lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

        self.check_vars = []

        # ── Helper: section label ─────────────────────────────────────────────
        def add_section(text, color):
            fr = tk.Frame(list_frame, bg="#0d0d0d")
            fr.pack(fill="x", pady=(10, 2))
            tk.Label(fr, text=text, font=f_section,
                     fg=color, bg="#0d0d0d").pack(anchor="w", padx=2)
            tk.Frame(list_frame, bg=color, height=1).pack(fill="x", padx=2)

        # ── Helper: exercise row ──────────────────────────────────────────────
        def add_exercise(name, detail, url, acc):
            var = tk.BooleanVar()
            self.check_vars.append(var)

            row = tk.Frame(list_frame, bg="#111111", pady=6, padx=10,
                           cursor="hand2")
            row.pack(fill="x", pady=2)

            # Checkbox
            cb = tk.Canvas(row, width=20, height=20,
                           bg="#111111", highlightthickness=0)
            cb.pack(side="left", padx=(0, 8), anchor="n", pady=2)
            self._draw_check(cb, False, acc)

            # Text block
            tf = tk.Frame(row, bg="#111111")
            tf.pack(side="left", fill="x", expand=True)

            nl = tk.Label(tf, text=name, font=f_name,
                          fg="#eeeeee", bg="#111111", anchor="w")
            nl.pack(fill="x")

            dl = tk.Label(tf, text=detail, font=f_detail,
                          fg="#666666", bg="#111111", anchor="w")
            dl.pack(fill="x")

            ll = tk.Label(tf, text="▶  Watch how-to", font=f_link,
                          fg="#3a8fbf", bg="#111111", anchor="w",
                          cursor="hand2")
            ll.pack(fill="x")
            ll.bind("<Button-1>", lambda e, u=url: webbrowser.open(u))
            ll.bind("<Enter>", lambda e: ll.config(fg=acc))
            ll.bind("<Leave>", lambda e: ll.config(fg="#3a8fbf"))

            # Toggle (skip if click was on the link label)
            def make_toggle(v=var, canvas=cb, acc_=acc,
                            nl_=nl, dl_=dl, ll_=ll, rf=row, tf_=tf):
                def toggle(e=None):
                    v.set(not v.get())
                    done = v.get()
                    self._draw_check(canvas, done, acc_)
                    sf = tkfont.Font(family="Segoe UI", size=10,
                                     weight="bold", overstrike=done)
                    nl_.config(fg="#444" if done else "#eeeeee", font=sf)
                    dl_.config(fg="#333" if done else "#666666")
                    bg = "#0a1a0a" if done else "#111111"
                    for w in [rf, tf_, nl_, dl_, canvas]:
                        w.config(bg=bg)
                    ll_.config(bg=bg)
                    self._update_progress()
                return toggle

            fn = make_toggle()
            for widget in [row, cb, tf, nl, dl]:
                widget.bind("<Button-1>", fn)
            # Note: ll (link label) is intentionally excluded so click opens browser

        # ── Populate sections ─────────────────────────────────────────────────
        add_section("🏃  DAILY CARDIO  (every day)", "#aaaaaa")
        for name, detail, url in DAILY_CARDIO:
            add_exercise(name, detail, url, "#aaaaaa")

        add_section(f"💥  TODAY · {data['label'].upper()}", accent)
        for name, detail, url in data["exercises"]:
            add_exercise(name, detail, url, accent)

        # ── Reset button ──────────────────────────────────────────────────────
        reset_btn = tk.Label(self.root, text="↺  Reset Today",
                             font=f_btn, fg="#444", bg="#0d0d0d",
                             cursor="hand2")
        reset_btn.pack(pady=(0, 8))
        reset_btn.bind("<Button-1>", lambda e: self._reset())
        reset_btn.bind("<Enter>",    lambda e: reset_btn.config(fg=accent))
        reset_btn.bind("<Leave>",    lambda e: reset_btn.config(fg="#444"))

        self._update_progress()

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _draw_check(self, canvas, done, accent):
        canvas.delete("all")
        if done:
            canvas.create_oval(1, 1, 19, 19, fill=accent, outline=accent)
            canvas.create_text(10, 10, text="✓", fill="#000",
                               font=("Segoe UI", 10, "bold"))
        else:
            canvas.create_oval(1, 1, 19, 19, fill="", outline="#444", width=2)

    def _update_progress(self):
        done  = sum(v.get() for v in self.check_vars)
        total = self._total
        msg   = f"{done} / {total} done"
        if done == total and total > 0:
            msg += "  🎉 Crushed it!"
        self.prog_label.config(text=msg)
        w = self.canvas_prog.winfo_width() or 300
        self.canvas_prog.delete("all")
        self.canvas_prog.create_rectangle(0, 0, w, 5, fill="#222", outline="")
        if total and done:
            bar_w = int(w * done / total)
            self.canvas_prog.create_rectangle(0, 0, bar_w, 5,
                                              fill=self._accent, outline="")

    def _reset(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.check_vars = []
        self._build_ui()

    # ── Visibility ────────────────────────────────────────────────────────────

    def _hide_window(self):
        self.root.withdraw()
        self.is_visible = False

    def _show_window(self):
        self.root.deiconify()
        self.root.lift()
        self.root.attributes("-topmost", True)
        self.is_visible = True

    def _toggle_window(self):
        if self.is_visible:
            self._hide_window()
        else:
            self._show_window()

    # ── System Tray ───────────────────────────────────────────────────────────

    def _make_tray_icon_image(self):
        size = 64
        img  = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d    = ImageDraw.Draw(img)
        d.ellipse([0, 0, size-1, size-1], fill=(30, 30, 30, 220))
        pts = [(12,18),(20,46),(32,28),(44,46),(52,18),
               (46,18),(36,38),(32,28),(28,38),(18,18)]
        d.polygon(pts, fill=(255, 107, 107, 255))
        return img

    def _setup_tray(self):
        img  = self._make_tray_icon_image()
        menu = pystray.Menu(
            pystray.MenuItem("Show / Hide",
                             lambda: self.root.after(0, self._toggle_window),
                             default=True),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Quit", self._quit_app),
        )
        self.tray_icon = pystray.Icon("workout_app", img, "Daily Workout", menu)
        threading.Thread(target=self.tray_icon.run, daemon=True).start()

    def _quit_app(self):
        if self.tray_icon:
            self.tray_icon.stop()
        self.root.after(0, self.root.destroy)

    # ── Run ───────────────────────────────────────────────────────────────────

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = WorkoutApp()
    app.run()
