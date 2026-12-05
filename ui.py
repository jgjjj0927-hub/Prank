import tkinter as tk
import random
import os
import sys
import winsound

GREEN = "#00aa00"
RED = "#aa0000"
WHITE = "#ffffff"

CODES = [
    "CRITICAL_PROCESS_DIED",
    "SYSTEM_THREAD_EXCEPTION_NOT_HANDLED",
    "IRQL_NOT_LESS_OR_EQUAL",
    "PAGE_FAULT_IN_NONPAGED_AREA",
    "KERNEL_SECURITY_CHECK_FAILURE",
    "UNEXPECTED_STORE_EXCEPTION",
    "BAD_SYSTEM_CONFIG_INFO",
    "INACCESSIBLE_BOOT_DEVICE",
]

ERRORS = [
    "CRITICAL_ERROR_0x0000007B",
    "System32 not found",
    "Recovery failed. Retrying...",
    "MEMORY_MANAGEMENT",
    "KERNEL_DATA_INPAGE_ERROR",
    "HAL_INITIALIZATION_FAILED",
    "BOOT_DEVICE_INACCESSIBLE",
]

def module_path():
    try:
        import ctypes
        buf = ctypes.create_unicode_buffer(1024)
        ctypes.windll.kernel32.GetModuleFileNameW(None, buf, 1024)
        return buf.value
    except Exception:
        return ""

def asset(name):
    # fix: ищем в нескольких местах: рядом с exe, _internal, LOCALAPPDATA\PrankApp
    cands = []
    if getattr(sys, "frozen", False) or hasattr(sys, "__compiled__"):
        mp = module_path()
        if mp:
            d = os.path.dirname(os.path.abspath(mp))
            cands.append(os.path.join(d, "assets", name))
            cands.append(os.path.join(d, "_internal", "assets", name))
        cands.append(os.path.join(os.environ.get("LOCALAPPDATA", ""), "PrankApp", "assets", name))
        if sys.executable:
            cands.append(os.path.join(os.path.dirname(os.path.abspath(sys.executable)), "assets", name))
    else:
        cands.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", name))
    for c in cands:
        if c and os.path.exists(c):
            return c
    return cands[0] if cands else name

class PrankUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        w = self.root.winfo_screenwidth()
        h = self.root.winfo_screenheight()
        self.root.geometry(f"{w}x{h}+0+0")
        self.root.attributes("-topmost", True)
        self.root.configure(bg="black")
        self.screen_w = w
        self.screen_h = h
        self.popups = []
        self.scream_img = None
        self.sound_playing = False
        self.root.bind("<Escape>", lambda e: self.root.destroy())
        self._boot()

    def _boot(self):
        self._show_screamer()
        self.root.after(2000, self._bsod_cycle)
        self.root.after(3000, self._spam_cycle)

    def _show_screamer(self):
        try:
            p = asset("scare.bmp")
            if os.path.exists(p):
                self.scream_img = tk.PhotoImage(file=p)
                lbl = tk.Label(self.root, image=self.scream_img, bg="black")
                lbl.place(relx=0.5, rely=0.5, anchor="center")
        except Exception:
            pass
        wav = asset("scream.wav")
        if os.path.exists(wav):
            try:
                winsound.PlaySound(wav, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
                self.sound_playing = True
            except Exception:
                pass

    def _bsod_cycle(self):
        color = random.choice([GREEN, RED])
        code = random.choice(CODES)
        top = tk.Toplevel(self.root)
        top.overrideredirect(True)
        top.geometry(f"{self.screen_w}x{self.screen_h}+0+0")
        top.attributes("-topmost", True)
        top.configure(bg=color)
        f = tk.Frame(top, bg=color)
        f.pack(expand=True)
        tk.Label(f, text=":(", font=("Segoe UI", 120, "bold"),
                 fg=WHITE, bg=color).pack(pady=(0, 20))
        tk.Label(f, text="Your PC ran into a problem and needs to restart.\n"
                         "We're just collecting some error info.",
                 font=("Segoe UI", 22), fg=WHITE, bg=color, justify="left").pack(pady=20)
        tk.Label(f, text=f"Stop code: {code}\nWhat failed: {code.lower()}.sys",
                 font=("Consolas", 18), fg=WHITE, bg=color, justify="left").pack(pady=20)
        self.popups.append(top)
        delay = random.randint(3000, 6000)
        self.root.after(delay, lambda t=top: self._close_popup(t))
        self.root.after(delay + 200, self._bsod_cycle)

    def _spam_cycle(self):
        text = random.choice(ERRORS)
        top = tk.Toplevel(self.root)
        top.attributes("-topmost", True)
        top.title("System Error")
        top.configure(bg="#202020")
        x = random.randint(0, max(0, self.screen_w - 420))
        y = random.randint(0, max(0, self.screen_h - 140))
        top.geometry(f"420x140+{x}+{y}")
        tk.Label(top, text=text, font=("Consolas", 14),
                 fg="#ff4444", bg="#202020", wraplength=380).pack(pady=30)
        self.popups.append(top)
        self.root.after(1500, lambda t=top: self._close_popup(t))
        self.root.after(random.randint(300, 700), self._spam_cycle)

    def _close_popup(self, w):
        try:
            w.destroy()
        except Exception:
            pass
        if w in self.popups:
            self.popups.remove(w)

    def run(self):
        self.root.mainloop()

def run_recovery():
    try:
        PrankUI().run()
    except Exception:
        pass
