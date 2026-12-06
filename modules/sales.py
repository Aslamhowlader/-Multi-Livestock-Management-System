import customtkinter as ctk
from tkinter import messagebox, ttk
from database import execute, validate_date

# ---------- Theme ----------
ACCENT = "#1f6aa5"
ACCENT_HOVER = "#144870"
BG_CARD = "#f8fafc"
BORDER = "#e5e7eb"
TEXT = "#111827"
MUTED = "#6b7280"
GREEN = "#16a34a"
BLUE = "#0ea5e9"
PURPLE = "#7c3aed"


class SalesFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.selected_id = None

        # ---------- Header ----------
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(14, 4))
        ctk.CTkLabel(header, text="💵 Sales Management",
                     font=("Segoe UI", 22, "bold"),
                     text_color=TEXT).pack(side="left")
        ctk.CTkButton(header, text="＋ New Sale", width=140,
                      fg_color=ACCENT, hover_color=ACCENT_HOVER,
                      command=self.clear).pack(side="right")

        # ---------- Stats cards ----------
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.pack(fill="x", padx=20, pady=6)

        # ---------- Form card ----------
        form_card = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                                 border_width=1, border_color=BORDER)
        form_card.pack(fill="x", padx=20, pady=6)

        ctk.CTkLabel(form_card, text="Sale Record Details",
                     font=("Segoe UI", 14, "bold"),
                     text_color=TEXT).grid(row=0, column=0, columnspan=6,
                                           padx=16, pady=(10, 0), sticky="w")

        self.aid = ctk.CTkEntry(form_card,
                                placeholder_text="Animal ID (optional)",
                                height=36, corner_radius=8)
        self.aid.grid(row=1, column=0, padx=6, pady=8, sticky="ew")

        self.item = ctk.CTkEntry(form_card, placeholder_text="Item / Product *",
                                 height=36, corner_radius=8)
        self.item.grid(row=1, column=1, padx=6, pady=8, sticky="ew")

        self.qty = ctk.CTkEntry(form_card, placeholder_text="Quantity",
                                height=36, corner_radius=8)
        self.qty.grid(row=1, column=2, padx=6, pady=8, sticky="ew")

        self.price = ctk.CTkEntry(form_card, placeholder_text="Unit Price",
                                  height=36, corner_radius=8)
        self.price.grid(row=1, column=3, padx=6, pady=8, sticky="ew")

        self.date = ctk.CTkEntry(form_card, placeholder_text="Date YYYY-MM-DD",
                                 height=36, corner_radius=8)
        self.date.grid(row=1, column=4, padx=6, pady=8, sticky="ew")

        self.buyer = ctk.CTkEntry(form_card, placeholder_text="Buyer",
                                  height=36, corner_radius=8)
        self.buyer.grid(row=1, column=5, padx=6, pady=8, sticky="ew")

        for i in range(6):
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
        ctk.CTkButton(btns, text="✖ Delete", fg_color="#dc2626",
                      hover_color="#991b1b", width=100,
                      command=self.delete).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="↺ Clear", fg_color="#6b7280",
                      hover_color="#374151", width=90,
                      command=self.clear).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="🔄 Refresh", fg_color="#374151",
                      hover_color="#1f2937", width=100,
                      command=self.load).pack(side="left", padx=3)

        # ---------- Search ----------
        filt = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                            border_width=1, border_color=BORDER)
        filt.pack(fill="x", padx=20, pady=6)

        self.search = ctk.CTkEntry(filt,
                                   placeholder_text="🔍 Search item / buyer",
                                   height=34, corner_radius=8)
        self.search.pack(side="left", padx=8, pady=8, fill="x", expand=True)
        self.search.bind("<Return>", lambda _: self.load())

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
        style.configure("Sales.Treeview",
                        background="white", foreground=TEXT,
                        rowheight=30, fieldbackground="white",
                        font=("Segoe UI", 10))
        style.configure("Sales.Treeview.Heading",
                        background=ACCENT, foreground="white",
                        font=("Segoe UI", 10, "bold"))
        style.map("Sales.Treeview",
                  background=[("selected", "#dbeafe")])

        cols = ("id", "animal", "item", "qty", "price", "total",
                "date", "buyer")
        self.tree = ttk.Treeview(table_card, columns=cols, show="headings",
                                 height=16, style="Sales.Treeview")
        for c in cols:
            self.tree.heading(c, text=c.title())
            self.tree.column(c, width=110, anchor="w")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("qty", width=70, anchor="e")
        self.tree.column("price", width=100, anchor="e")
        self.tree.column("total", width=110, anchor="e")

        scroll = ttk.Scrollbar(table_card, orient="vertical",
                               command=self.tree.yview)
        self.tree.configure(yscroll=scroll.set)

        self.tree.pack(side="left", fill="both", expand=True,
                       padx=(10, 0), pady=10)
        scroll.pack(side="right", fill="y", padx=(0, 10), pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.load()

    # ---------- Stats ----------
    def update_stats(self):
        for w in self.stats_frame.winfo_children():
            w.destroy()

        total = execute("SELECT COUNT(*) AS c FROM sales",
                        fetch=True)[0]["c"]
        total_amount = execute(
            "SELECT IFNULL(SUM(total),0) AS t FROM sales", fetch=True
        )[0]["t"]
        this_month = execute(
            "SELECT IFNULL(SUM(total),0) AS t FROM sales "
            "WHERE MONTH(sale_date)=MONTH(CURDATE()) "
            "AND YEAR(sale_date)=YEAR(CURDATE())", fetch=True
        )[0]["t"]
        animals_sold = execute(
            "SELECT COUNT(*) AS c FROM sales WHERE animal_id IS NOT NULL",
            fetch=True
        )[0]["c"]

        cards = [
            ("Records", total, ACCENT),
            ("Total Income", f"৳ {total_amount:,.0f}", GREEN),
            ("This Month", f"৳ {this_month:,.0f}", BLUE),
            ("Animal Sales", animals_sold, PURPLE),
        ]
        for label, val, color in cards:
            card = ctk.CTkFrame(self.stats_frame, fg_color=BG_CARD,
                                corner_radius=12, border_width=1,
                                border_color=BORDER)
            card.pack(side="left", expand=True, fill="both", padx=5, pady=4)
            ctk.CTkLabel(card, text=label, font=("Segoe UI", 11),
                         text_color=MUTED).pack(pady=(10, 0))
            ctk.CTkLabel(card, text=str(val),
                         font=("Segoe UI", 18, "bold"),
                         text_color=color).pack(pady=(0, 10))

    # ---------- Events ----------
    def on_select(self, _):
        sel = self.tree.selection()
        if not sel:
            return
        v = self.tree.item(sel[0])["values"]
        self.selected_id = v[0]
        self.aid.delete(0, "end"); self.aid.insert(0, v[1] or "")
        self.item.delete(0, "end"); self.item.insert(0, v[2] or "")
        self.qty.delete(0, "end"); self.qty.insert(0, v[3])
        self.price.delete(0, "end"); self.price.insert(0, v[4])
        self.date.delete(0, "end"); self.date.insert(0, str(v[6]) if v[6] else "")
        self.buyer.delete(0, "end"); self.buyer.insert(0, v[7] or "")

    def reset_filter(self):
        self.search.delete(0, "end")
        self.load()

    def clear(self):
        self.selected_id = None
        for w in (self.aid, self.item, self.qty, self.price,
                  self.date, self.buyer):
            w.delete(0, "end")

    # ---------- Validation ----------
    def _collect(self):
        if not self.item.get().strip():
            raise ValueError("Item name is required.")
        d = self.date.get().strip()
        if d and not validate_date(d):
            raise ValueError("Date must be YYYY-MM-DD.")
        try:
            q = float(self.qty.get())
            p = float(self.price.get())
        except ValueError:
            raise ValueError("Quantity and Price must be numeric.")
        return (
            self.aid.get().strip() or None,
            self.item.get().strip(),
            q, p, q * p,
            d or None,
            self.buyer.get().strip() or None,
        )

    # ---------- Finance sync ----------
    def _finance_entry(self, total, desc, date, old_total=None):
        if old_total is not None:
            execute(
                "DELETE FROM finance WHERE category='Sale' "
                "AND description=%s AND amount=%s",
                (desc, old_total)
            )
        execute(
            "INSERT INTO finance (type, category, amount, description, entry_date) "
            "VALUES ('Income','Sale',%s,%s,%s)",
            (total, desc, date)
        )

    # ---------- CRUD ----------
    def add(self):
        try:
            p = self._collect()
            execute(
                "INSERT INTO sales (animal_id, item_name, quantity, "
                "unit_price, total, sale_date, buyer) "
                "VALUES (%s,%s,%s,%s,%s,%s,%s)", p
            )
            self._finance_entry(p[4], p[1], p[5])
            self.load(); self.clear()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select a row first.")
            return
        try:
            old = execute(
                "SELECT total, item_name FROM sales WHERE id=%s",
                (self.selected_id,), fetch=True
            )[0]
            p = self._collect()
            execute(
                "UPDATE sales SET animal_id=%s, item_name=%s, quantity=%s, "
                "unit_price=%s, total=%s, sale_date=%s, buyer=%s "
                "WHERE id=%s", p + (self.selected_id,)
            )
            self._finance_entry(p[4], p[1], p[5], old["total"])
            self.load(); self.clear()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select a row first.")
            return
        if messagebox.askyesno("Confirm", "Delete this sale?"):
            try:
                old = execute(
                    "SELECT total, item_name FROM sales WHERE id=%s",
                    (self.selected_id,), fetch=True
                )
                execute("DELETE FROM sales WHERE id=%s", (self.selected_id,))
                if old:
                    execute(
                        "DELETE FROM finance WHERE category='Sale' "
                        "AND description=%s AND amount=%s",
                        (old[0]["item_name"], old[0]["total"])
                    )
                self.load(); self.clear()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    # ---------- Load ----------
    def load(self):
        q = ("SELECT id, animal_id, item_name, quantity, unit_price, total, "
             "sale_date, buyer FROM sales WHERE 1=1")
        params = []
        s = self.search.get().strip()
        if s:
            q += " AND (item_name LIKE %s OR buyer LIKE %s)"
            params += [f"%{s}%", f"%{s}%"]
        q += " ORDER BY id DESC"

        rows = execute(q, tuple(params), fetch=True)
        self.tree.delete(*self.tree.get_children())
        for r in rows:
            self.tree.insert("", "end", values=tuple(r.values()))

        self.update_stats()