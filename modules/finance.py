import customtkinter as ctk
from tkinter import messagebox, ttk
from database import execute, validate_date
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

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


class FinanceFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.selected_id = None

        # ---------- Header ----------
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(14, 4))
        ctk.CTkLabel(header, text="💰 Finance Management",
                     font=("Segoe UI", 22, "bold"),
                     text_color=TEXT).pack(side="left")
        ctk.CTkButton(header, text="＋ New Entry", width=140,
                      fg_color=ACCENT, hover_color=ACCENT_HOVER,
                      command=self.clear).pack(side="right")

        # ---------- Summary cards ----------
        self.summary = ctk.CTkFrame(self, fg_color="transparent")
        self.summary.pack(fill="x", padx=20, pady=6)

        # ---------- Charts (Pie) ----------
        self.chart_frame = ctk.CTkFrame(self, fg_color="white",
                                        corner_radius=12,
                                        border_width=1, border_color=BORDER)
        self.chart_frame.pack(fill="x", padx=20, pady=6)

        # ---------- Form card ----------
        form_card = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                                 border_width=1, border_color=BORDER)
        form_card.pack(fill="x", padx=20, pady=6)

        ctk.CTkLabel(form_card, text="Transaction Details",
                     font=("Segoe UI", 14, "bold"),
                     text_color=TEXT).grid(row=0, column=0, columnspan=5,
                                           padx=16, pady=(10, 0), sticky="w")

        self.type_cb = ctk.CTkComboBox(form_card,
                                       values=["Income", "Expense"],
                                       height=36, corner_radius=8)
        self.type_cb.grid(row=1, column=0, padx=6, pady=8, sticky="ew")

        self.category = ctk.CTkEntry(form_card, placeholder_text="Category",
                                     height=36, corner_radius=8)
        self.category.grid(row=1, column=1, padx=6, pady=8, sticky="ew")

        self.amount = ctk.CTkEntry(form_card, placeholder_text="Amount",
                                   height=36, corner_radius=8)
        self.amount.grid(row=1, column=2, padx=6, pady=8, sticky="ew")

        self.desc = ctk.CTkEntry(form_card, placeholder_text="Description",
                                 height=36, corner_radius=8)
        self.desc.grid(row=1, column=3, padx=6, pady=8, sticky="ew")

        self.date = ctk.CTkEntry(form_card, placeholder_text="Date YYYY-MM-DD",
                                 height=36, corner_radius=8)
        self.date.grid(row=1, column=4, padx=6, pady=8, sticky="ew")

        for i in range(5):
            form_card.columnconfigure(i, weight=1)

        # ---------- Action buttons ----------
        btns = ctk.CTkFrame(self, fg_color="transparent")
        btns.pack(fill="x", padx=20, pady=4)

        ctk.CTkButton(btns, text="✔ Add", fg_color=ACCENT,
                      hover_color=ACCENT_HOVER, width=100,
                      command=self.add).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="✎ Update", fg_color="#0ea5e9",
                      hover_color="#0369a1", width=100,
                      command=self.update).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="✖ Delete", fg_color=RED,
                      hover_color="#991b1b", width=100,
                      command=self.delete).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="↺ Clear", fg_color="#6b7280",
                      hover_color="#374151", width=90,
                      command=self.clear).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="🔄 Refresh", fg_color="#374151",
                      hover_color="#1f2937", width=100,
                      command=self.load).pack(side="left", padx=3)

        # ---------- Filter ----------
        filt = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                            border_width=1, border_color=BORDER)
        filt.pack(fill="x", padx=20, pady=6)

        self.search = ctk.CTkEntry(filt,
                                   placeholder_text="🔍 Search category / description",
                                   height=34, corner_radius=8)
        self.search.pack(side="left", padx=8, pady=8, fill="x", expand=True)
        self.search.bind("<Return>", lambda _: self.load())

        self.filter_type = ctk.CTkComboBox(filt,
                                           values=["All", "Income", "Expense"],
                                           width=130, height=34)
        self.filter_type.set("All")
        self.filter_type.pack(side="left", padx=6, pady=8)

        ctk.CTkButton(filt, text="Apply", width=80, height=34,
                      fg_color=ACCENT, hover_color=ACCENT_HOVER,
                      command=self.load).pack(side="left", padx=6)
        ctk.CTkButton(filt, text="Reset", width=80, height=34,
                      fg_color="#6b7280", hover_color="#374151",
                      command=self.reset_filter).pack(side="left", padx=6)

        # ---------- Table ----------
        table_card = ctk.CTkFrame(self, fg_color="white", corner_radius=12,
                                  border_width=1, border_color=BORDER)
        table_card.pack(fill="both", expand=True, padx=20, pady=(6, 16))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Finance.Treeview",
                        background="white", foreground=TEXT,
                        rowheight=30, fieldbackground="white",
                        font=("Segoe UI", 10))
        style.configure("Finance.Treeview.Heading",
                        background=ACCENT, foreground="white",
                        font=("Segoe UI", 10, "bold"))
        style.map("Finance.Treeview",
                  background=[("selected", "#dbeafe")])

        cols = ("id", "type", "category", "amount", "description", "date")
        self.tree = ttk.Treeview(table_card, columns=cols, show="headings",
                                 height=14, style="Finance.Treeview")
        for c in cols:
            self.tree.heading(c, text=c.title())
            self.tree.column(c, width=130, anchor="w")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("amount", width=120, anchor="e")

        self.tree.tag_configure("Income", foreground=GREEN)
        self.tree.tag_configure("Expense", foreground=RED)

        scroll = ttk.Scrollbar(table_card, orient="vertical",
                               command=self.tree.yview)
        self.tree.configure(yscroll=scroll.set)

        self.tree.pack(side="left", fill="both", expand=True,
                       padx=(10, 0), pady=10)
        scroll.pack(side="right", fill="y", padx=(0, 10), pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.load()

    # ---------- Summary + Chart ----------
    def update_summary(self):
        for w in self.summary.winfo_children():
            w.destroy()
        for w in self.chart_frame.winfo_children():
            w.destroy()

        # Convert Decimal → float (matplotlib needs float)
        income = float(execute(
            "SELECT IFNULL(SUM(amount),0) AS t FROM finance WHERE type='Income'",
            fetch=True)[0]["t"])
        expense = float(execute(
            "SELECT IFNULL(SUM(amount),0) AS t FROM finance WHERE type='Expense'",
            fetch=True)[0]["t"])
        profit = income - expense

        cards = [
            ("💰 Total Income", f"৳ {income:,.0f}", GREEN),
            ("💸 Total Expense", f"৳ {expense:,.0f}", RED),
            ("📈 Net Profit", f"৳ {profit:,.0f}",
             BLUE if profit >= 0 else RED),
        ]
        for label, val, color in cards:
            card = ctk.CTkFrame(self.summary, fg_color=BG_CARD,
                                corner_radius=12, border_width=1,
                                border_color=BORDER)
            card.pack(side="left", expand=True, fill="both", padx=6, pady=4)
            ctk.CTkLabel(card, text=label, font=("Segoe UI", 12),
                         text_color=MUTED).pack(pady=(10, 2))
            ctk.CTkLabel(card, text=val, font=("Segoe UI", 20, "bold"),
                         text_color=color).pack(pady=(0, 10))

        # Pie chart: Income vs Expense
        fig = Figure(figsize=(4.5, 2.2), dpi=100)
        ax = fig.add_subplot(111)
        if income > 0 or expense > 0:
            ax.pie([income, expense],
                   labels=["Income", "Expense"],
                   colors=[GREEN, RED],
                   autopct="%1.1f%%",
                   startangle=90,
                   textprops={"fontsize": 9})
            ax.set_title("Income vs Expense Distribution",
                         fontsize=11, color=TEXT)
        else:
            ax.text(0.5, 0.5, "No data yet", ha="center", va="center",
                    fontsize=11, color=MUTED)
            ax.set_axis_off()
        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True,
                                     padx=10, pady=6)

    # ---------- Events ----------
    def on_select(self, _):
        sel = self.tree.selection()
        if not sel:
            return
        v = self.tree.item(sel[0])["values"]
        self.selected_id = v[0]
        self.type_cb.set(v[1])
        self.category.delete(0, "end"); self.category.insert(0, v[2] or "")
        self.amount.delete(0, "end"); self.amount.insert(0, v[3])
        self.desc.delete(0, "end"); self.desc.insert(0, v[4] or "")
        self.date.delete(0, "end"); self.date.insert(0, str(v[5]) if v[5] else "")

    def reset_filter(self):
        self.search.delete(0, "end")
        self.filter_type.set("All")
        self.load()

    def clear(self):
        self.selected_id = None
        for w in (self.category, self.amount, self.desc, self.date):
            w.delete(0, "end")
        self.type_cb.set("Income")

    # ---------- Validation ----------
    def _collect(self):
        try:
            amt = float(self.amount.get())
        except ValueError:
            raise ValueError("Amount must be numeric.")
        d = self.date.get().strip()
        if d and not validate_date(d):
            raise ValueError("Date must be YYYY-MM-DD.")
        return (
            self.type_cb.get(),
            self.category.get().strip() or None,
            amt,
            self.desc.get().strip() or None,
            d or None,
        )

    # ---------- CRUD ----------
    def add(self):
        try:
            execute(
                "INSERT INTO finance (type, category, amount, description, entry_date) "
                "VALUES (%s,%s,%s,%s,%s)",
                self._collect()
            )
            self.load(); self.clear()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select a row first.")
            return
        try:
            execute(
                "UPDATE finance SET type=%s, category=%s, amount=%s, "
                "description=%s, entry_date=%s WHERE id=%s",
                self._collect() + (self.selected_id,)
            )
            self.load(); self.clear()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select a row first.")
            return
        if messagebox.askyesno("Confirm", "Delete this entry?"):
            try:
                execute("DELETE FROM finance WHERE id=%s", (self.selected_id,))
                self.load(); self.clear()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    # ---------- Load ----------
    def load(self):
        q = ("SELECT id, type, category, amount, description, entry_date "
             "FROM finance WHERE 1=1")
        params = []
        s = self.search.get().strip()
        if s:
            q += " AND (category LIKE %s OR description LIKE %s)"
            params += [f"%{s}%", f"%{s}%"]
        ft = self.filter_type.get()
        if ft and ft != "All":
            q += " AND type=%s"; params.append(ft)
        q += " ORDER BY entry_date DESC, id DESC"

        rows = execute(q, tuple(params), fetch=True)
        self.tree.delete(*self.tree.get_children())
        for r in rows:
            tag = r["type"]
            self.tree.insert("", "end", values=tuple(r.values()), tags=(tag,))

        self.update_summary()