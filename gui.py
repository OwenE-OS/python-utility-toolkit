import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import platform
import os
import shutil
import secrets
import string
import ipaddress
import re
from collections import Counter
from pathlib import Path
from datetime import datetime

BG = "#0b1220"
PANEL = "#111c2e"
PANEL_ALT = "#17243a"
TEXT = "#e8eef8"
MUTED = "#9aabc2"
ACCENT = "#35a8ff"
GREEN = "#37c991"
BORDER = "#263750"

class ToolkitApp:
    def __init__(self, root):
        self.root = root
        root.title("Python Utility Toolkit")
        root.geometry("1100x720")
        root.minsize(900, 620)
        root.configure(bg=BG)

        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("TCombobox", fieldbackground=PANEL_ALT, background=PANEL_ALT,
                             foreground=TEXT, arrowcolor=TEXT)
        self.page = None
        self.nav_buttons = {}
        self.build_shell()
        self.show_page("Overview")

    def build_shell(self):
        header = tk.Frame(self.root, bg=BG, padx=28, pady=22)
        header.pack(fill="x")
        tk.Label(header, text="PYTHON UTILITY TOOLKIT", bg=BG, fg=TEXT,
                 font=("Segoe UI", 19, "bold")).pack(side="left")
        tk.Label(header, text="DESKTOP EDITION  /  v1.1", bg=BG, fg=ACCENT,
                 font=("Consolas", 10, "bold")).pack(side="right")

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        self.sidebar = tk.Frame(body, bg=PANEL, width=220, highlightbackground=BORDER,
                                highlightthickness=1)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text="WORKSPACE", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=20, pady=(24, 12))

        for name in ["Overview", "Password Generator", "File Organiser",
                     "System Information", "Text Analyser", "IP Analyser", "About"]:
            button = tk.Button(self.sidebar, text=name, anchor="w", padx=18, pady=12,
                               relief="flat", bd=0, bg=PANEL, fg=TEXT,
                               activebackground=PANEL_ALT, activeforeground=ACCENT,
                               font=("Segoe UI", 10), command=lambda n=name: self.show_page(n))
            button.pack(fill="x", padx=8, pady=2)
            self.nav_buttons[name] = button

        tk.Label(self.sidebar, text="AI-ASSISTED PROJECT", bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(side="bottom", anchor="w", padx=18, pady=18)

        self.content = tk.Frame(body, bg=BG)
        self.content.pack(side="left", fill="both", expand=True, padx=(22, 0))

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def heading(self, title, subtitle):
        tk.Label(self.content, text=title, bg=BG, fg=TEXT,
                 font=("Segoe UI", 23, "bold")).pack(anchor="w", pady=(8, 4))
        tk.Label(self.content, text=subtitle, bg=BG, fg=MUTED,
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 22))

    def card(self, parent=None):
        frame = tk.Frame(parent or self.content, bg=PANEL, padx=20, pady=18,
                         highlightbackground=BORDER, highlightthickness=1)
        return frame

    def label(self, parent, text, size=10, color=TEXT, bold=False):
        return tk.Label(parent, text=text, bg=parent.cget("bg"), fg=color,
                        font=("Segoe UI", size, "bold" if bold else "normal"))

    def button(self, parent, text, command, primary=True):
        return tk.Button(parent, text=text, command=command, relief="flat", bd=0,
                         padx=16, pady=10, cursor="hand2",
                         bg=ACCENT if primary else PANEL_ALT,
                         fg="#06111f" if primary else TEXT,
                         activebackground="#67bdff", activeforeground="#06111f",
                         font=("Segoe UI", 10, "bold"))

    def entry(self, parent, width=42):
        return tk.Entry(parent, width=width, bg=PANEL_ALT, fg=TEXT, insertbackground=TEXT,
                        relief="flat", highlightthickness=1, highlightbackground=BORDER,
                        highlightcolor=ACCENT, font=("Consolas", 11))

    def show_page(self, name):
        for nav_name, button in self.nav_buttons.items():
            button.configure(bg=PANEL_ALT if nav_name == name else PANEL,
                             fg=ACCENT if nav_name == name else TEXT)
        self.clear_content()
        self.page = name
        pages = {
            "Overview": self.page_overview,
            "Password Generator": self.page_password,
            "File Organiser": self.page_organiser,
            "System Information": self.page_system,
            "Text Analyser": self.page_text,
            "IP Analyser": self.page_ip,
            "About": self.page_about,
        }
        pages[name]()

    def page_overview(self):
        self.heading("Overview", "Your everyday tools, gathered in one workspace.")
        grid = tk.Frame(self.content, bg=BG)
        grid.pack(fill="x")
        cards = [
            ("05", "UTILITY MODULES", "Available tools"),
            (platform.system(), "OPERATING SYSTEM", "This computer"),
            (platform.python_version(), "PYTHON VERSION", "Runtime detected"),
        ]
        for value, title, sub in cards:
            c = self.card(grid)
            c.pack(side="left", fill="both", expand=True, padx=(0, 12))
            self.label(c, title, 8, MUTED, True).pack(anchor="w")
            self.label(c, value, 21, ACCENT, True).pack(anchor="w", pady=8)
            self.label(c, sub, 9, MUTED).pack(anchor="w")

        welcome = self.card()
        welcome.pack(fill="x", pady=18)
        self.label(welcome, "Welcome back", 16, TEXT, True).pack(anchor="w")
        self.label(welcome, "Select a tool from the left navigation to get started.",
                   10, MUTED).pack(anchor="w", pady=(8, 18))
        self.button(welcome, "Generate a password", lambda: self.show_page("Password Generator")).pack(anchor="w")

        recent = self.card()
        recent.pack(fill="both", expand=True)
        self.label(recent, "PROJECT DETAILS", 9, MUTED, True).pack(anchor="w")
        self.label(recent, "Python Utility Toolkit", 15, TEXT, True).pack(anchor="w", pady=(10, 4))
        self.label(recent, "A cross-platform collection of practical utilities built with Python and Tkinter.",
                   10, MUTED).pack(anchor="w")

    def page_password(self):
        self.heading("Password Generator", "Create a strong random password using Python's secrets module.")
        c = self.card()
        c.pack(fill="x")
        self.label(c, "PASSWORD LENGTH", 9, MUTED, True).pack(anchor="w")
        length = tk.StringVar(value="20")
        ttk.Spinbox(c, from_=8, to=128, textvariable=length, width=10).pack(anchor="w", pady=(8, 18))
        result = self.entry(c, 55)
        result.pack(anchor="w", pady=(0, 14))
        result.configure(state="readonly")
        def generate():
            try:
                n = int(length.get())
                if not 8 <= n <= 128:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Invalid length", "Choose a length between 8 and 128.")
                return
            alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
            password = "".join(secrets.choice(alphabet) for _ in range(n))
            result.configure(state="normal")
            result.delete(0, "end")
            result.insert(0, password)
            result.configure(state="readonly")
        def copy():
            value = result.get()
            if value:
                self.root.clipboard_clear()
                self.root.clipboard_append(value)
                messagebox.showinfo("Copied", "Password copied to clipboard.")
        row = tk.Frame(c, bg=PANEL)
        row.pack(anchor="w")
        self.button(row, "Generate password", generate).pack(side="left", padx=(0, 8))
        self.button(row, "Copy to clipboard", copy, False).pack(side="left")

    def page_organiser(self):
        self.heading("File Organiser", "Sort files into categories. Review the plan before anything moves.")
        c = self.card()
        c.pack(fill="x")
        self.label(c, "FOLDER", 9, MUTED, True).pack(anchor="w")
        row = tk.Frame(c, bg=PANEL)
        row.pack(fill="x", pady=(8, 14))
        path_var = tk.StringVar()
        path_entry = self.entry(row, 55)
        path_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        def browse():
            selected = filedialog.askdirectory()
            if selected:
                path_var.set(selected)
                path_entry.delete(0, "end")
                path_entry.insert(0, selected)
        self.button(row, "Browse", browse, False).pack(side="left")
        output = tk.Text(c, height=12, bg=PANEL_ALT, fg=TEXT, insertbackground=TEXT,
                         relief="flat", font=("Consolas", 9), wrap="word")
        output.pack(fill="x", pady=(0, 14))
        def preview():
            folder = Path(path_entry.get()).expanduser()
            output.delete("1.0", "end")
            if not folder.is_dir():
                output.insert("end", "Choose an existing folder first.")
                return
            categories = {
                "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"},
                "Documents": {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt"},
                "Videos": {".mp4", ".mov", ".avi", ".mkv", ".webm"},
                "Audio": {".mp3", ".wav", ".flac", ".m4a", ".ogg"},
                "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
            }
            plan = []
            for item in folder.iterdir():
                if item.is_file():
                    category = next((cat for cat, exts in categories.items()
                                     if item.suffix.lower() in exts), "Other")
                    dest = folder / category / item.name
                    if not dest.exists():
                        plan.append((item, dest))
            self.organiser_plan = plan
            if not plan:
                output.insert("end", "No files need organising.")
            else:
                output.insert("end", f"Preview: {len(plan)} file(s) will be moved.\\n\\n")
                for src, dest in plan:
                    output.insert("end", f"{src.name}  ->  {dest.parent.name}/\\n")
        def execute():
            plan = getattr(self, "organiser_plan", [])
            if not plan:
                messagebox.showinfo("Nothing to do", "Preview a folder first.")
                return
            if not messagebox.askyesno("Confirm file moves",
                                       f"Move {len(plan)} file(s) into category folders?"):
                return
            moved = 0
            for src, dest in plan:
                dest.parent.mkdir(exist_ok=True)
                if not dest.exists() and src.exists():
                    shutil.move(str(src), str(dest))
                    moved += 1
            output.insert("end", f"\\nCompleted: moved {moved} file(s).")
            self.organiser_plan = []
        actions = tk.Frame(c, bg=PANEL)
        actions.pack(anchor="w")
        self.button(actions, "Preview organisation", preview).pack(side="left", padx=(0, 8))
        self.button(actions, "Confirm and organise", execute, False).pack(side="left")

    def page_system(self):
        self.heading("System Information", "A snapshot of this computer and its available storage.")
        c = self.card()
        c.pack(fill="x")
        lines = [
            ("Operating system", f"{platform.system()} {platform.release()}"),
            ("Architecture", platform.machine()),
            ("Processor", platform.processor() or "Not reported"),
            ("Logical CPU cores", str(os.cpu_count() or "Unknown")),
            ("Python version", platform.python_version()),
            ("Home directory", str(Path.home())),
            ("Local time", datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")),
        ]
        disk = shutil.disk_usage(Path.home())
        gib = 1024 ** 3
        lines += [("Home disk total", f"{disk.total/gib:.2f} GB"),
                  ("Home disk used", f"{disk.used/gib:.2f} GB"),
                  ("Home disk free", f"{disk.free/gib:.2f} GB")]
        for key, value in lines:
            line = tk.Frame(c, bg=PANEL)
            line.pack(fill="x", pady=7)
            self.label(line, key, 10, MUTED).pack(side="left")
            self.label(line, value, 10, TEXT, True).pack(side="right")

    def page_text(self):
        self.heading("Text Analyser", "Analyse word counts, characters, sentences and frequent words.")
        c = self.card()
        c.pack(fill="both", expand=True)
        text_box = tk.Text(c, height=12, bg=PANEL_ALT, fg=TEXT, insertbackground=TEXT,
                           relief="flat", font=("Consolas", 10), wrap="word")
        text_box.pack(fill="both", expand=True, pady=(0, 14))
        result = self.label(c, "Results will appear here.", 10, MUTED)
        result.pack(anchor="w", pady=(0, 12))
        def analyse():
            text = text_box.get("1.0", "end-1c")
            words = re.findall(r"\\b[\\w'-]+\\b", text, flags=re.UNICODE)
            sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
            common = Counter(w.casefold() for w in words).most_common(5)
            summary = (f"Words: {len(words)}   Characters: {len(text)}   "
                       f"Non-whitespace: {sum(not ch.isspace() for ch in text)}   "
                       f"Lines: {len(text.splitlines())}   Sentences (approx.): {len(sentences)}")
            if common:
                summary += "   Top words: " + ", ".join(f"{w} ({n})" for w, n in common)
            result.configure(text=summary, wraplength=690, justify="left")
        self.button(c, "Analyse text", analyse).pack(anchor="w")

    def page_ip(self):
        self.heading("IP Address Analyser", "Validate an IPv4 or IPv6 address and inspect its properties locally.")
        c = self.card()
        c.pack(fill="x")
        self.label(c, "IP ADDRESS", 9, MUTED, True).pack(anchor="w")
        entry = self.entry(c, 35)
        entry.insert(0, "192.168.1.1")
        entry.pack(anchor="w", pady=(8, 14))
        output = self.label(c, "", 11, TEXT)
        output.pack(anchor="w", pady=(8, 0))
        def analyse():
            try:
                ip = ipaddress.ip_address(entry.get().strip())
            except ValueError:
                output.configure(text="Invalid IPv4 or IPv6 address.", fg="#ff7b85")
                return
            output.configure(
                text=(f"Address: {ip}\\nVersion: IPv{ip.version}\\nPrivate: {ip.is_private}\\n"
                      f"Global: {ip.is_global}\\nLoopback: {ip.is_loopback}\\n"
                      f"Multicast: {ip.is_multicast}\\nReserved: {ip.is_reserved}"),
                fg=TEXT, justify="left"
            )
        self.button(c, "Analyse address", analyse).pack(anchor="w")

    def page_about(self):
        self.heading("About", "Project information and development transparency.")
        c = self.card()
        c.pack(fill="x")
        self.label(c, "Python Utility Toolkit", 17, TEXT, True).pack(anchor="w")
        self.label(c, "A practical desktop collection of Python utilities built with Tkinter.",
                   10, MUTED).pack(anchor="w", pady=(8, 18))
        self.label(c, "DEVELOPMENT TRANSPARENCY", 9, ACCENT, True).pack(anchor="w")
        disclosure = ("This project was developed with AI assistance using a vibe-coding workflow. "
                      "AI tools helped generate and structure parts of the code and documentation. "
                      "The project owner directs the work and is responsible for reviewing, testing, "
                      "understanding and maintaining the code. AI-generated code can contain mistakes; "
                      "review it before use.")
        self.label(c, disclosure, 10, TEXT).pack(anchor="w", pady=(8, 16))
        self.label(c, "Built by Owen Ellison  |  Open-source learning project",
                   9, MUTED).pack(anchor="w")

def run_app():
    root = tk.Tk()
    ToolkitApp(root)
    root.mainloop()

if __name__ == "__main__":
    run_app()
