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
BG_SIDEBAR = "#f4f6f8"
BG_CONTENT = "#ffffff"
TEXT = "#111827"
MUTED = "#6b7280"


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("🐄 Multi-Livestock Management System")
        self.geometry("1400x820")
        self.minsize(1100, 700)

        # Grid layout: sidebar + content
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ---------- Sidebar ----------
        self.sidebar = ctk.CTkFrame(self, width=230, corner_radius=0,
                                    fg_color=BG_SIDEBAR)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(20, weight=1)

        # Logo / title
        logo = ctk.CTkLabel(self.sidebar, text="🐄  Livestock",
                            font=("Segoe UI", 22, "bold"),
                            text_color=ACCENT)
        logo.grid(row=0, column=0, padx=20, pady=(24, 4), sticky="w")

        subtitle = ctk.CTkLabel(self.sidebar, text="Management System",
                                font=("Segoe UI", 12),
                                text_color=MUTED)
        subtitle.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="w")

        # Menu items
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
                text_color=TEXT,
                hover_color="#e2e8f0",
                font=("Segoe UI", 13),
                command=lambda l=label, F=Frame: self.show_page(l, F)
            )
            btn.grid(row=i, column=0, padx=12, pady=2, sticky="ew")
            self.buttons[label] = btn

        # Footer
        footer = ctk.CTkLabel(self.sidebar, text="v1.0 • © Livestock",
                              font=("Segoe UI", 10),
                              text_color=MUTED)
        footer.grid(row=21, column=0, padx=20, pady=12, sticky="w")

        # ---------- Content Area ----------
        self.content = ctk.CTkFrame(self, corner_radius=0, fg_color=BG_CONTENT)
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.grid_rowconfigure(1, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        # Top bar
        topbar = ctk.CTkFrame(self.content, height=60, corner_radius=0,
                              fg_color="#ffffff")
        topbar.grid(row=0, column=0, sticky="ew")
        topbar.grid_propagate(False)

        self.page_title = ctk.CTkLabel(topbar, text="Dashboard",
                                       font=("Segoe UI", 20, "bold"),
                                       text_color=TEXT)
        self.page_title.pack(side="left", padx=24, pady=16)

        # Dark/light toggle
        theme_switch = ctk.CTkSwitch(topbar, text="🌙",
                                     command=self.toggle_theme,
                                     font=("Segoe UI", 14))
        theme_switch.pack(side="right", padx=20)

        # Page holder
        self.page_holder = ctk.CTkFrame(self.content, corner_radius=0,
                                        fg_color=BG_CONTENT)
        self.page_holder.grid(row=1, column=0, sticky="nsew")
        self.page_holder.grid_rowconfigure(0, weight=1)
        self.page_holder.grid_columnconfigure(0, weight=1)

        # Initial page
        self.show_page("📊  Dashboard", DashboardFrame)

    # ---------- Page switch ----------
    def show_page(self, label, Frame):
        # Clear old content
        for w in self.page_holder.winfo_children():
            w.destroy()

        # Create page
        page = Frame(self.page_holder)
        page.grid(row=0, column=0, sticky="nsew")

        # Update active button
        for name, btn in self.buttons.items():
            if name == label:
                btn.configure(fg_color=ACCENT, text_color="white",
                              hover_color=ACCENT_HOVER)
            else:
                btn.configure(fg_color="transparent", text_color=TEXT,
                              hover_color="#e2e8f0")

        # Update title
        clean_name = label.split("  ", 1)[-1]
        self.page_title.configure(text=clean_name)

    # ---------- Theme toggle ----------
    def toggle_theme(self):
        current = ctk.get_appearance_mode()
        if current == "Light":
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")


if __name__ == "__main__":
    App().mainloop()