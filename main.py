import customtkinter as ctk
from modules.dashboard import DashboardFrame
from modules.animals import AnimalsFrame
from modules.health import HealthFrame
from modules.vaccination import VaccinationFrame
from modules.feeding import FeedingFrame
from modules.breeding import BreedingFrame
from modules.production import ProductionFrame
from modules.inventory import InventoryFrame
from modules.sales import SalesFrame
from modules.purchase import PurchaseFrame
from modules.finance import FinanceFrame
from modules.reports import ReportsFrame

# ---------- Theme ----------
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

ACCENT = "#1f6aa5"
ACCENT_HOVER = "#144870"
GRADIENT_TOP = "#1e3a8a"
BG_SIDEBAR = "#1e293b"
BG_SIDEBAR_HOVER = "#334155"
BG_CONTENT = "#f8fafc"
TEXT = "#0f172a"
SIDEBAR_TEXT = "#e2e8f0"
MUTED = "#64748b"


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("🐄 Multi-Livestock Management System")
        self.geometry("1400x820")
        self.minsize(1100, 700)
        self.withdraw()

        self.current_user = None
        self.current_role = None
        self._is_fullscreen = False

        self.bind("<F11>", lambda e: self.toggle_fullscreen())
        self.bind("<Escape>", lambda e: self.exit_fullscreen())

        self.after(100, self.show_login)

    # ---------- Fullscreen ----------
    def toggle_fullscreen(self):
        self._is_fullscreen = not self._is_fullscreen
        self.attributes("-fullscreen", self._is_fullscreen)
        if hasattr(self, "fs_btn"):
            self.fs_btn.configure(
                text="🗗  Exit Fullscreen" if self._is_fullscreen
                else "⛶  Fullscreen"
            )

    def exit_fullscreen(self):
        if self._is_fullscreen:
            self._is_fullscreen = False
            self.attributes("-fullscreen", False)
            if hasattr(self, "fs_btn"):
                self.fs_btn.configure(text="⛶  Fullscreen")

    def enter_fullscreen(self):
        self._is_fullscreen = True
        self.attributes("-fullscreen", True)
        if hasattr(self, "fs_btn"):
            self.fs_btn.configure(text="🗗  Exit Fullscreen")

    # ---------- Login ----------
    def show_login(self):
        from modules.auth import AuthWindow
        AuthWindow(self, on_success=self.on_login_success)

    def on_login_success(self, username, role):
        self.current_user = username
        self.current_role = role
        self.deiconify()
        self.setup_ui()
        self.after(100, self.enter_fullscreen)   # ← অটো ফুলস্ক্রিন

    # ---------- Setup ----------
    def setup_ui(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ---------- Sidebar ----------
        self.sidebar = ctk.CTkFrame(self, width=240, corner_radius=0,
                                    fg_color=BG_SIDEBAR)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(20, weight=1)

        ctk.CTkLabel(self.sidebar, text="🐄  Livestock",
                     font=("Segoe UI", 22, "bold"),
                     text_color="#60a5fa").grid(
            row=0, column=0, padx=20, pady=(24, 4), sticky="w"
        )
        ctk.CTkLabel(self.sidebar, text="Management System",
                     font=("Segoe UI", 12),
                     text_color=SIDEBAR_TEXT).grid(
            row=1, column=0, padx=20, pady=(0, 20), sticky="w"
        )

        self.menu_items = [
            ("📊  Dashboard", DashboardFrame),
            ("🐄  Animals", AnimalsFrame),
            ("🩺  Health", HealthFrame),
            ("💉  Vaccination", VaccinationFrame),
            ("🌾  Feeding", FeedingFrame),
            ("🧬  Breeding", BreedingFrame),
            ("🥛  Production", ProductionFrame),
            ("📦  Inventory", InventoryFrame),
            ("💵  Sales", SalesFrame),
            ("🛒  Purchase", PurchaseFrame),
            ("💰  Finance", FinanceFrame),
            ("📈  Reports", ReportsFrame),
        ]

        self.buttons = {}
        for i, (label, Frame) in enumerate(self.menu_items, start=2):
            btn = ctk.CTkButton(
                self.sidebar, text=label, anchor="w",
                height=40, corner_radius=8,
                fg_color="transparent",
                text_color=SIDEBAR_TEXT,
                hover_color=BG_SIDEBAR_HOVER,
                font=("Segoe UI", 13),
                command=lambda l=label, F=Frame: self.show_page(l, F)
            )
            btn.grid(row=i, column=0, padx=12, pady=2, sticky="ew")
            self.buttons[label] = btn

        ctk.CTkLabel(
            self.sidebar,
            text=f"👤 {self.current_user}\n   ({self.current_role})",
            font=("Segoe UI", 11),
            text_color="#94a3b8",
            justify="left"
        ).grid(row=19, column=0, padx=20, pady=(10, 4), sticky="w")

        ctk.CTkButton(
            self.sidebar, text="🚪 Logout", height=32, anchor="w",
            fg_color="transparent", text_color="#f87171",
            hover_color="#7f1d1d",
            font=("Segoe UI", 12),
            command=self.logout
        ).grid(row=20, column=0, padx=12, pady=(0, 4), sticky="ew")

        ctk.CTkLabel(self.sidebar, text="v1.0 • © Livestock",
                     font=("Segoe UI", 10),
                     text_color="#64748b").grid(
            row=21, column=0, padx=20, pady=12, sticky="w"
        )

        # ---------- Content ----------
        self.content = ctk.CTkFrame(self, corner_radius=0,
                                    fg_color=BG_CONTENT)
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.grid_rowconfigure(1, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        topbar = ctk.CTkFrame(self.content, height=60, corner_radius=0,
                              fg_color="#ffffff")
        topbar.grid(row=0, column=0, sticky="ew")
        topbar.grid_propagate(False)

        self.page_title = ctk.CTkLabel(topbar, text="Dashboard",
                                       font=("Segoe UI", 20, "bold"),
                                       text_color=TEXT)
        self.page_title.pack(side="left", padx=24, pady=16)

        self.fs_btn = ctk.CTkButton(
            topbar, text="⛶  Fullscreen", width=140, height=32,
            fg_color="transparent", text_color=TEXT,
            hover_color="#e2e8f0",
            font=("Segoe UI", 12),
            command=self.toggle_fullscreen
        )
        self.fs_btn.pack(side="right", padx=(0, 6))

        ctk.CTkSwitch(topbar, text="🌙",
                      command=self.toggle_theme,
                      font=("Segoe UI", 14)).pack(side="right", padx=20)

        self.page_holder = ctk.CTkFrame(self.content, corner_radius=0,
                                        fg_color=BG_CONTENT)
        self.page_holder.grid(row=1, column=0, sticky="nsew")
        self.page_holder.grid_rowconfigure(0, weight=1)
        self.page_holder.grid_columnconfigure(0, weight=1)

        self.show_page("📊  Dashboard", DashboardFrame)

    # ---------- Page switch ----------
    def show_page(self, label, Frame):
        for w in self.page_holder.winfo_children():
            w.destroy()

        page = Frame(self.page_holder)
        page.grid(row=0, column=0, sticky="nsew")

        for name, btn in self.buttons.items():
            if name == label:
                btn.configure(fg_color=ACCENT, text_color="white",
                              hover_color=ACCENT_HOVER)
            else:
                btn.configure(fg_color="transparent",
                              text_color=SIDEBAR_TEXT,
                              hover_color=BG_SIDEBAR_HOVER)

        self.page_title.configure(text=label.split("  ", 1)[-1])

    # ---------- Theme ----------
    def toggle_theme(self):
        ctk.set_appearance_mode(
            "dark" if ctk.get_appearance_mode() == "Light" else "light"
        )

    # ---------- Logout ----------
    def logout(self):
        for w in self.winfo_children():
            w.destroy()
        self.current_user = None
        self.current_role = None
        self._is_fullscreen = False
        self.attributes("-fullscreen", False)
        self.withdraw()
        self.after(100, self.show_login)


if __name__ == "__main__":
    App().mainloop()