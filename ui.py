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

def asset(name):
    base = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, "frozen", False) else __file__))
    return os.path.join(base, "assets", name)

class PrankUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-topmost", True)
        self.root.overrideredirect(True)
        self.root.configure(bg="black")
        self.popups = []
        self._scream_img = None
        self._boot()

    def _boot(self):
        # 1) скример
        self._show_screamer()
        # 2) bsod через 2 сек
        self.root.after(2000, self._bsod_cycle)
        # 3) спам ошибок через 3 сек
        self.root.after(3000, self._spam_cycle)

    def _show_screamer(self):
        try:
            p = asset("scare.bmp")
            if os.path.exists(p):
                self._scream_img = tk.PhotoImage(file=p)
                lbl = tk.Label(self.root, image=self._scream_img, bg="black")
                lbl.place(relx=0.5, rely=0.5, anchor="center")
        except Exception:
            pass
        wav = asset("scream.wav")
        if os.path.exists(wav):
            try:
                winsound.PlaySound(wav, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
            except Exception:
                pass

    def _bsod_cycle(self):
        color = random.choice([GREEN, RED])
        code = random.choice(CODES)
        top = tk.Toplevel(self.root)
        top.attributes("-fullscreen", True)
        top.attributes("-topmost", True)
        top.overrideredirect(True)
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
        self.root.after(delay, lambda: self._close_popup(top))
        self.root.after(delay + 200, self._bsod_cycle)

    def _spam_cycle(self):
        text = random.choice(ERRORS)
        top = tk.Toplevel(self.root)
        top.attributes("-topmost", True)
        top.title("System Error")
        top.configure(bg="#202020")
        top.geometry("420x140+%d+%d" % (random.randint(0, 1400), random.randint(0, 800)))
        tk.Label(top, text=text, font=("Consolas", 14),
                 fg="#ff4444", bg="#202020", wraplength=380).pack(pady=30)
        self.popups.append(top)
        self.root.after(1500, lambda: self._close_popup(top))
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
    PrankUI().run()
