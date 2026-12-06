import customtkinter as ctk
from database import execute
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from datetime import date, datetime

# ---------- Theme ----------
ACCENT = "#1f6aa5"
ACCENT_HOVER = "#144870"
BG_CARD = "#f8fafc"
BORDER = "#e5e7eb"
TEXT = "#111827"
MUTED = "#6b7280"
GREEN = "#16a34a"
RED = "#dc2626"
BLUE = "#1565c0"


class DashboardFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")

        # ---------- Header ----------
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(14, 4))
        ctk.CTkLabel(header, text="📊 Dashboard",
                     font=("Segoe UI", 22, "bold"),
                     text_color=TEXT).pack(side="left")

        ctk.CTkButton(header, text="🔄 Refresh", width=110,
                      fg_color=ACCENT, hover_color=ACCENT_HOVER,
                      command=self.refresh).pack(side="right")

        self.date_label = ctk.CTkLabel(
            header,
            text=date.today().strftime("%A, %d %B %Y"),
            font=("Segoe UI", 12), text_color=MUTED
        )
        self.date_label.pack(side="right", padx=12)

        # ---------- Stat cards row ----------
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.pack(fill="x", padx=20, pady=8)

        # ---------- Middle: charts + side panel ----------
        middle = ctk.CTkFrame(self, fg_color="transparent")
        middle.pack(fill="both", expand=True, padx=20, pady=8)
        middle.grid_columnconfigure(0, weight=2)
        middle.grid_columnconfigure(1, weight=1)
        middle.grid_rowconfigure(0, weight=1)

        # Charts container
        self.charts_frame = ctk.CTkFrame(middle, fg_color="white",
                                         corner_radius=12,
                                         border_width=1, border_color=BORDER)
        self.charts_frame.grid(row=0, column=0, sticky="nsew",
                               padx=(0, 8), pady=4)
        self.charts_frame.grid_columnconfigure(0, weight=1)
        self.charts_frame.grid_rowconfigure(0, weight=1)
        self.charts_frame.grid_rowconfigure(1, weight=1)

        # Side panel container
        side = ctk.CTkFrame(middle, fg_color="transparent")
        side.grid(row=0, column=1, sticky="nsew", padx=(8, 0), pady=4)
        side.grid_rowconfigure(0, weight=1)
        side.grid_rowconfigure(1, weight=1)
        side.grid_columnconfigure(0, weight=1)

        # Recent activity
        self.activity_frame = ctk.CTkFrame(side, fg_color="white",
                                           corner_radius=12,
                                           border_width=1, border_color=BORDER)
        self.activity_frame.grid(row=0, column=0, sticky="nsew", pady=(0, 6))

        # Due vaccinations
        self.due_frame = ctk.CTkFrame(side, fg_color="white",
                                      corner_radius=12,
                                      border_width=1, border_color=BORDER)
        self.due_frame.grid(row=1, column=0, sticky="nsew", pady=(6, 0))

        # প্রথম লোড
        self.refresh()

    # ---------- Refresh all ----------
    def refresh(self):
        self.load_stats()
        self.load_charts()
        self.load_activity()
        self.load_due_vaccinations()
        self.date_label.configure(text=date.today().strftime("%A, %d %B %Y"))

    # ---------- Stat cards ----------
    def load_stats(self):
        for w in self.stats_frame.winfo_children():
            w.destroy()

        total_animals = execute(
            "SELECT COUNT(*) AS c FROM animals WHERE status='Active'", fetch=True
        )[0]["c"]
        total_types = execute(
            "SELECT COUNT(*) AS c FROM animal_types", fetch=True
        )[0]["c"]
        income = execute(
            "SELECT IFNULL(SUM(amount),0) AS t FROM finance WHERE type='Income'", fetch=True
        )[0]["t"]
        expense = execute(
            "SELECT IFNULL(SUM(amount),0) AS t FROM finance WHERE type='Expense'", fetch=True
        )[0]["t"]
        profit = income - expense

        cards = [
            ("🐄", "Active Animals", total_animals, ACCENT),
            ("🐾", "Categories", total_types, "#7c3aed"),
            ("💰", "Income", f"৳ {income:,.0f}", GREEN),
            ("💸", "Expense", f"৳ {expense:,.0f}", RED),
            ("📈", "Profit", f"৳ {profit:,.0f}",
             BLUE if profit >= 0 else RED),
        ]
        for icon, label, val, color in cards:
            card = ctk.CTkFrame(self.stats_frame, fg_color=BG_CARD,
                                corner_radius=12,
                                border_width=1, border_color=BORDER)
            card.pack(side="left", expand=True, fill="both",
                      padx=5, pady=4)

            top = ctk.CTkFrame(card, fg_color="transparent")
            top.pack(fill="x", padx=12, pady=(10, 0))
            ctk.CTkLabel(top, text=icon, font=("Segoe UI", 18)).pack(side="left")
            ctk.CTkLabel(top, text=label, font=("Segoe UI", 11),
                         text_color=MUTED).pack(side="left", padx=4)

            ctk.CTkLabel(card, text=str(val),
                         font=("Segoe UI", 20, "bold"),
                         text_color=color).pack(pady=(0, 10))

    # ---------- Charts ----------
    def load_charts(self):
        for w in self.charts_frame.winfo_children():
            w.destroy()

        # --- Chart 1: Animals by Category ---
        rows = execute(
            "SELECT at.name AS n, COUNT(a.id) AS c FROM animal_types at "
            "LEFT JOIN animals a ON a.animal_type_id=at.id "
            "GROUP BY at.name ORDER BY c DESC", fetch=True
        )
        names = [r["n"] for r in rows]
        counts = [r["c"] for r in rows]

        fig1 = Figure(figsize=(6, 2.4), dpi=100)
        ax1 = fig1.add_subplot(111)
        colors = ["#1f6aa5", "#0ea5e9", "#16a34a", "#f59e0b",
                  "#7c3aed", "#dc2626", "#374151"]
        ax1.bar(names, counts, color=colors[:len(names)])
        ax1.set_title("Animals by Category", fontsize=11, color=TEXT)
        ax1.set_ylabel("Count", fontsize=9)
        ax1.tick_params(labelsize=8)
        for spine in ("top", "right"):
            ax1.spines[spine].set_visible(False)
        fig1.tight_layout()

        canvas1 = FigureCanvasTkAgg(fig1, master=self.charts_frame)
        canvas1.draw()
        canvas1.get_tk_widget().grid(row=0, column=0, sticky="nsew",
                                      padx=6, pady=6)

        # --- Chart 2: Income vs Expense by Month ---
        rows = execute(
            "SELECT DATE_FORMAT(entry_date,'%Y-%m') AS m, type, "
            "SUM(amount) AS t FROM finance "
            "WHERE entry_date >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH) "
            "GROUP BY m, type ORDER BY m", fetch=True
        )
        months = sorted(set(r["m"] for r in rows))
        inc_by_m = {m: 0.0 for m in months}
        exp_by_m = {m: 0.0 for m in months}
        for r in rows:
            if r["type"] == "Income":
                inc_by_m[r["m"]] = float(r["t"])
            else:
                exp_by_m[r["m"]] = float(r["t"])

        fig2 = Figure(figsize=(6, 2.4), dpi=100)
        ax2 = fig2.add_subplot(111)
        if months:
            x = range(len(months))
            ax2.bar([i - 0.2 for i in x],
                    [inc_by_m[m] for m in months],
                    width=0.4, color=GREEN, label="Income")
            ax2.bar([i + 0.2 for i in x],
                    [exp_by_m[m] for m in months],
                    width=0.4, color=RED, label="Expense")
            ax2.set_xticks(list(x))
            ax2.set_xticklabels(months, rotation=30, fontsize=8)
            ax2.legend(fontsize=8)
        ax2.set_title("Income vs Expense (Last 6 Months)",
                      fontsize=11, color=TEXT)
        ax2.tick_params(labelsize=8)
        for spine in ("top", "right"):
            ax2.spines[spine].set_visible(False)
        fig2.tight_layout()

        canvas2 = FigureCanvasTkAgg(fig2, master=self.charts_frame)
        canvas2.draw()
        canvas2.get_tk_widget().grid(row=1, column=0, sticky="nsew",
                                      padx=6, pady=6)

    # ---------- Recent activity ----------
    def load_activity(self):
        for w in self.activity_frame.winfo_children():
            w.destroy()

        ctk.CTkLabel(self.activity_frame, text="🕒 Recent Activity",
                     font=("Segoe UI", 13, "bold"),
                     text_color=TEXT).pack(anchor="w", padx=14, pady=(10, 6))

        def _to_date(ts):
            """datetime/date/str → date (or None)."""
            if ts is None:
                return None
            if isinstance(ts, datetime):
                return ts.date()
            if isinstance(ts, date):
                return ts
            try:
                return datetime.strptime(str(ts)[:10], "%Y-%m-%d").date()
            except Exception:
                return None

        events = []

        try:
            animals = execute(
                "SELECT tag_no AS label, created_at AS ts FROM animals "
                "ORDER BY created_at DESC LIMIT 3", fetch=True
            )
            for r in animals:
                d = _to_date(r["ts"])
                if d:
                    events.append((d, f"🐄 Added {r['label']}"))
        except Exception:
            pass

        try:
            sales = execute(
                "SELECT item_name AS label, sale_date AS ts FROM sales "
                "ORDER BY id DESC LIMIT 3", fetch=True
            )
            for r in sales:
                d = _to_date(r["ts"])
                if d:
                    events.append((d, f"💵 Sold {r['label']}"))
        except Exception:
            pass

        try:
            health = execute(
                "SELECT disease AS label, visit_date AS ts FROM health_records "
                "ORDER BY id DESC LIMIT 3", fetch=True
            )
            for r in health:
                d = _to_date(r["ts"])
                if d:
                    events.append((d, f"🩺 Treated {r['label']}"))
        except Exception:
            pass

        # এখন সব `date` টাইপ, নিরাপদে সাজানো যায়
        events.sort(key=lambda x: x[0], reverse=True)
        events = events[:7]

        if not events:
            ctk.CTkLabel(self.activity_frame, text="No activity yet",
                         font=("Segoe UI", 11),
                         text_color=MUTED).pack(padx=14, pady=10)
            return

        for ts, text in events:
            row = ctk.CTkFrame(self.activity_frame, fg_color="transparent")
            row.pack(fill="x", padx=10, pady=2)
            ctk.CTkLabel(row, text=str(ts),
                         font=("Consolas", 10),
                         text_color=MUTED, width=80,
                         anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=text, font=("Segoe UI", 11),
                         text_color=TEXT).pack(side="left", padx=6)

    # ---------- Due vaccinations ----------
    def load_due_vaccinations(self):
        for w in self.due_frame.winfo_children():
            w.destroy()

        ctk.CTkLabel(self.due_frame, text="💉 Upcoming Vaccinations",
                     font=("Segoe UI", 13, "bold"),
                     text_color=TEXT).pack(anchor="w", padx=14, pady=(10, 6))

        rows = execute(
            "SELECT animal_id, vaccine_name, due_date FROM vaccinations "
            "WHERE due_date IS NOT NULL "
            "AND due_date <= CURDATE() + INTERVAL 30 DAY "
            "ORDER BY due_date LIMIT 6", fetch=True
        )

        if not rows:
            ctk.CTkLabel(self.due_frame, text="No upcoming vaccinations",
                         font=("Segoe UI", 11),
                         text_color=MUTED).pack(padx=14, pady=10)
            return

        for r in rows:
            row = ctk.CTkFrame(self.due_frame, fg_color="transparent")
            row.pack(fill="x", padx=10, pady=2)
            ctk.CTkLabel(row, text=str(r["due_date"]),
                         font=("Consolas", 10),
                         text_color=RED, width=90,
                         anchor="w").pack(side="left")
            ctk.CTkLabel(row,
                         text=f"#{r['animal_id']} • {r['vaccine_name'] or 'Vaccine'}",
                         font=("Segoe UI", 11),
                         text_color=TEXT).pack(side="left", padx=6)