import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
from database import execute
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from datetime import datetime
import csv

# ---------- Theme ----------
ACCENT = "#1f6aa5"
ACCENT_HOVER = "#144870"
BG_CARD = "#f8fafc"
BORDER = "#e5e7eb"
TEXT = "#111827"
MUTED = "#6b7280"
GREEN = "#16a34a"
RED = "#dc2626"
BLUE = "#0ea5e9"
PURPLE = "#7c3aed"


class ReportsFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")

        # ---------- Header ----------
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(14, 4))
        ctk.CTkLabel(header, text="📈 Reports",
                     font=("Segoe UI", 22, "bold"),
                     text_color=TEXT).pack(side="left")

        # ---------- Filter bar ----------
        filt = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                            border_width=1, border_color=BORDER)
        filt.pack(fill="x", padx=20, pady=6)

        ctk.CTkLabel(filt, text="Period:",
                     font=("Segoe UI", 12),
                     text_color=MUTED).pack(side="left", padx=(12, 4), pady=8)

        self.period = ctk.CTkComboBox(filt,
                                      values=["Daily", "Monthly", "Yearly"],
                                      width=140, height=34)
        self.period.set("Monthly")
        self.period.pack(side="left", padx=4, pady=8)

        ctk.CTkButton(filt, text="🔍 Generate", width=110, height=34,
                      fg_color=ACCENT, hover_color=ACCENT_HOVER,
                      command=self.generate).pack(side="left", padx=6)

        ctk.CTkButton(filt, text="📥 Export CSV", width=120, height=34,
                      fg_color="#0ea5e9", hover_color="#0369a1",
                      command=self.export_csv).pack(side="left", padx=6)

        # ---------- Stat summary cards ----------
        self.summary_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.summary_frame.pack(fill="x", padx=20, pady=6)

        # ---------- Main area: text + charts side by side ----------
        main = ctk.CTkFrame(self, fg_color="transparent")
        main.pack(fill="both", expand=True, padx=20, pady=(6, 16))
        main.grid_columnconfigure(0, weight=1)
        main.grid_columnconfigure(1, weight=2)
        main.grid_rowconfigure(0, weight=1)

        # Text report card
        text_card = ctk.CTkFrame(main, fg_color="white", corner_radius=12,
                                 border_width=1, border_color=BORDER)
        text_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=4)

        ctk.CTkLabel(text_card, text="📋 Report Summary",
                     font=("Segoe UI", 13, "bold"),
                     text_color=TEXT).pack(anchor="w", padx=12, pady=(10, 4))

        self.result = ctk.CTkTextbox(text_card, font=("Consolas", 11),
                                     corner_radius=8, fg_color="white")
        self.result.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        # Charts card
        self.chart_frame = ctk.CTkFrame(main, fg_color="white",
                                        corner_radius=12,
                                        border_width=1, border_color=BORDER)
        self.chart_frame.grid(row=0, column=1, sticky="nsew",
                              padx=(8, 0), pady=4)
        self.chart_frame.grid_rowconfigure(0, weight=1)
        self.chart_frame.grid_rowconfigure(1, weight=1)
        self.chart_frame.grid_columnconfigure(0, weight=1)

        self.generate()

    # ---------- Summary cards ----------
    def load_summary(self):
        for w in self.summary_frame.winfo_children():
            w.destroy()

        income = execute(
            "SELECT IFNULL(SUM(amount),0) AS t FROM finance WHERE type='Income'",
            fetch=True)[0]["t"]
        expense = execute(
            "SELECT IFNULL(SUM(amount),0) AS t FROM finance WHERE type='Expense'",
            fetch=True)[0]["t"]
        profit = income - expense
        animals = execute(
            "SELECT COUNT(*) AS c FROM animals WHERE status='Active'",
            fetch=True)[0]["c"]
        sales = execute(
            "SELECT IFNULL(SUM(total),0) AS t FROM sales", fetch=True
        )[0]["t"]
        purchases = execute(
            "SELECT IFNULL(SUM(total),0) AS t FROM purchases", fetch=True
        )[0]["t"]

        cards = [
            ("💰 Income", f"৳ {income:,.0f}", GREEN),
            ("💸 Expense", f"৳ {expense:,.0f}", RED),
            ("📈 Profit", f"৳ {profit:,.0f}",
             BLUE if profit >= 0 else RED),
            ("🐄 Animals", animals, ACCENT),
            ("💵 Sales", f"৳ {sales:,.0f}", PURPLE),
            ("🛒 Purchases", f"৳ {purchases:,.0f}", "#f59e0b"),
        ]
        for label, val, color in cards:
            card = ctk.CTkFrame(self.summary_frame, fg_color=BG_CARD,
                                corner_radius=12, border_width=1,
                                border_color=BORDER)
            card.pack(side="left", expand=True, fill="both", padx=4, pady=4)
            ctk.CTkLabel(card, text=label, font=("Segoe UI", 10),
                         text_color=MUTED).pack(pady=(8, 0))
            ctk.CTkLabel(card, text=str(val),
                         font=("Segoe UI", 15, "bold"),
                         text_color=color).pack(pady=(0, 8))

    # ---------- Generate ----------
    def generate(self):
        period = self.period.get()
        fmt = {"Daily": "%Y-%m-%d",
               "Monthly": "%Y-%m",
               "Yearly": "%Y"}[period]

        self.load_summary()

        self.result.delete("1.0", "end")
        self.result.insert("end", f"=== {period} Report ===\n")
        self.result.insert("end",
                           f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")

        # ---- Finance ----
        income = execute(
            "SELECT DATE_FORMAT(entry_date,%s) AS d, SUM(amount) AS t "
            "FROM finance WHERE type='Income' GROUP BY d ORDER BY d",
            (fmt,), fetch=True
        )
        expense = execute(
            "SELECT DATE_FORMAT(entry_date,%s) AS d, SUM(amount) AS t "
            "FROM finance WHERE type='Expense' GROUP BY d ORDER BY d",
            (fmt,), fetch=True
        )

        total_income = sum(float(r["t"]) for r in income) if income else 0
        total_expense = sum(float(r["t"]) for r in expense) if expense else 0

        self.result.insert("end", "💰 Income:\n")
        if income:
            for r in income:
                self.result.insert("end",
                                   f"  {r['d']}: ৳ {float(r['t']):,.0f}\n")
        else:
            self.result.insert("end", "  No records\n")
        self.result.insert("end",
                           f"  Subtotal: ৳ {total_income:,.0f}\n\n")

        self.result.insert("end", "💸 Expense:\n")
        if expense:
            for r in expense:
                self.result.insert("end",
                                   f"  {r['d']}: ৳ {float(r['t']):,.0f}\n")
        else:
            self.result.insert("end", "  No records\n")
        self.result.insert("end",
                           f"  Subtotal: ৳ {total_expense:,.0f}\n\n")

        # ---- Animals ----
        animals = execute(
            "SELECT COUNT(*) AS c FROM animals WHERE status='Active'",
            fetch=True
        )[0]["c"]
        self.result.insert("end", f"🐄 Active Animals: {animals}\n\n")

        # ---- Production ----
        prod = execute(
            "SELECT product_type, SUM(quantity) AS s FROM production "
            "GROUP BY product_type", fetch=True
        )
        if prod:
            self.result.insert("end", "🥛 Production Summary:\n")
            for r in prod:
                self.result.insert(
                    "end",
                    f"  {r['product_type']}: {float(r['s']):,.1f}\n"
                )
            self.result.insert("end", "\n")

        # ---- Charts ----
        self.draw_charts(income, expense)

    # ---------- Charts ----------
    def draw_charts(self, income, expense):
        for w in self.chart_frame.winfo_children():
            w.destroy()

        # Chart 1: Income vs Expense bar
        fig1 = Figure(figsize=(6, 2.4), dpi=100)
        ax1 = fig1.add_subplot(111)

        if income:
            labels1 = [r["d"] for r in income]
            vals1 = [float(r["t"]) for r in income]
            ax1.bar(labels1, vals1, color=GREEN, label="Income",
                    alpha=0.9, width=0.4)
        if expense:
            labels2 = [r["d"] for r in expense]
            vals2 = [float(r["t"]) for r in expense]
            ax1.bar(labels2, vals2, color=RED, label="Expense",
                    alpha=0.7, width=0.4)

        ax1.set_title(f"{self.period.get()} Income vs Expense",
                      fontsize=11, color=TEXT)
        ax1.set_ylabel("Amount (৳)", fontsize=9)
        ax1.tick_params(labelsize=8, axis="x", rotation=30)
        ax1.legend(fontsize=8)
        for spine in ("top", "right"):
            ax1.spines[spine].set_visible(False)
        fig1.tight_layout()

        canvas1 = FigureCanvasTkAgg(fig1, master=self.chart_frame)
        canvas1.draw()
        canvas1.get_tk_widget().grid(row=0, column=0, sticky="nsew",
                                     padx=6, pady=6)

        # Chart 2: Production pie
        prod = execute(
            "SELECT product_type, SUM(quantity) AS s FROM production "
            "GROUP BY product_type", fetch=True
        )
        fig2 = Figure(figsize=(6, 2.4), dpi=100)
        ax2 = fig2.add_subplot(111)

        if prod:
            labels = [r["product_type"] for r in prod]
            vals = [float(r["s"]) for r in prod]
            colors = [BLUE, "#f59e0b", PURPLE][:len(labels)]
            ax2.pie(vals, labels=labels, colors=colors,
                    autopct="%1.1f%%", startangle=90,
                    textprops={"fontsize": 9})
            ax2.set_title("Production Distribution",
                          fontsize=11, color=TEXT)
        else:
            ax2.text(0.5, 0.5, "No production data",
                     ha="center", va="center", fontsize=11, color=MUTED)
            ax2.set_axis_off()
        fig2.tight_layout()

        canvas2 = FigureCanvasTkAgg(fig2, master=self.chart_frame)
        canvas2.draw()
        canvas2.get_tk_widget().grid(row=1, column=0, sticky="nsew",
                                     padx=6, pady=6)

    # ---------- Export CSV ----------
    def export_csv(self):
        period = self.period.get()
        fmt = {"Daily": "%Y-%m-%d",
               "Monthly": "%Y-%m",
               "Yearly": "%Y"}[period]

        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile=f"report_{period.lower()}_"
                        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )
        if not path:
            return

        try:
            income = execute(
                "SELECT DATE_FORMAT(entry_date,%s) AS d, SUM(amount) AS t "
                "FROM finance WHERE type='Income' GROUP BY d ORDER BY d",
                (fmt,), fetch=True
            )
            expense = execute(
                "SELECT DATE_FORMAT(entry_date,%s) AS d, SUM(amount) AS t "
                "FROM finance WHERE type='Expense' GROUP BY d ORDER BY d",
                (fmt,), fetch=True
            )

            with open(path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([f"{period} Report"])
                writer.writerow(
                    ["Generated", datetime.now().strftime("%Y-%m-%d %H:%M")]
                )
                writer.writerow([])

                writer.writerow(["Income"])
                writer.writerow(["Period", "Amount"])
                for r in income:
                    writer.writerow([r["d"], r["t"]])
                writer.writerow([])

                writer.writerow(["Expense"])
                writer.writerow(["Period", "Amount"])
                for r in expense:
                    writer.writerow([r["d"], r["t"]])

            messagebox.showinfo("Export Successful",
                                f"Report saved to:\n{path}")
        except Exception as e:
            messagebox.showerror("Export Failed", str(e))