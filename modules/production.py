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


class ProductionFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.selected_id = None

        # ---------- Header ----------
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(14, 4))
        ctk.CTkLabel(header, text="🥛 Production Management",
                     font=("Segoe UI", 22, "bold"),
                     text_color=TEXT).pack(side="left")
        ctk.CTkButton(header, text="＋ New Record", width=140,
                      fg_color=ACCENT, hover_color=ACCENT_HOVER,
                      command=self.clear).pack(side="right")

        # ---------- Stats cards ----------
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.pack(fill="x", padx=20, pady=6)

        # ---------- Form card ----------
        form_card = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                                 border_width=1, border_color=BORDER)
        form_card.pack(fill="x", padx=20, pady=6)

        ctk.CTkLabel(form_card, text="Production Record Details",
                     font=("Segoe UI", 14, "bold"),
                     text_color=TEXT).grid(row=0, column=0, columnspan=5,
                                           padx=16, pady=(10, 0), sticky="w")

        self.aid = ctk.CTkEntry(form_card, placeholder_text="Animal ID *",
                                height=36, corner_radius=8)
        self.aid.grid(row=1, column=0, padx=6, pady=8, sticky="ew")

        self.ptype = ctk.CTkComboBox(form_card,
                                     values=["Milk", "Egg", "Weight"],
                                     height=36, corner_radius=8)
        self.ptype.grid(row=1, column=1, padx=6, pady=8, sticky="ew")

        self.qty = ctk.CTkEntry(form_card, placeholder_text="Quantity",
                                height=36, corner_radius=8)
        self.qty.grid(row=1, column=2, padx=6, pady=8, sticky="ew")

        self.unit = ctk.CTkEntry(form_card, placeholder_text="Unit (L/pc/kg)",
                                 height=36, corner_radius=8)
        self.unit.grid(row=1, column=3, padx=6, pady=8, sticky="ew")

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
        ctk.CTkButton(btns, text="✎ Update", fg_color=BLUE,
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

        # ---------- Search / Filter ----------
        filt = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                            border_width=1, border_color=BORDER)
        filt.pack(fill="x", padx=20, pady=6)

        self.search = ctk.CTkEntry(filt,
                                   placeholder_text="🔍 Search animal ID",
                                   height=34, corner_radius=8)
        self.search.pack(side="left", padx=8, pady=8, fill="x", expand=True)
        self.search.bind("<Return>", lambda _: self.load())

        self.filter_type = ctk.CTkComboBox(filt,
                                           values=["All", "Milk", "Egg", "Weight"],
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
        style.configure("Production.Treeview",
                        background="white", foreground=TEXT,
                        rowheight=30, fieldbackground="white",
                        font=("Segoe UI", 10))
        style.configure("Production.Treeview.Heading",
                        background=ACCENT, foreground="white",
                        font=("Segoe UI", 10, "bold"))
        style.map("Production.Treeview",
                  background=[("selected", "#dbeafe")])

        cols = ("id", "animal_id", "product", "qty", "unit", "date")
        self.tree = ttk.Treeview(table_card, columns=cols, show="headings",
                                 height=16, style="Production.Treeview")
        for c in cols:
            self.tree.heading(c, text=c.title())
            self.tree.column(c, width=120, anchor="w")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("qty", width=90, anchor="e")

        # Product type অনুযায়ী রঙ
        self.tree.tag_configure("Milk", foreground=BLUE)
        self.tree.tag_configure("Egg", foreground="#f59e0b")
        self.tree.tag_configure("Weight", foreground=PURPLE)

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

        total_records = execute("SELECT COUNT(*) AS c FROM production",
                                fetch=True)[0]["c"]
        total_milk = execute(
            "SELECT IFNULL(SUM(quantity),0) AS s FROM production "
            "WHERE product_type='Milk'", fetch=True
        )[0]["s"]
        total_egg = execute(
            "SELECT IFNULL(SUM(quantity),0) AS s FROM production "
            "WHERE product_type='Egg'", fetch=True
        )[0]["s"]
        total_weight = execute(
            "SELECT IFNULL(SUM(quantity),0) AS s FROM production "
            "WHERE product_type='Weight'", fetch=True
        )[0]["s"]

        cards = [
            ("Records", total_records, ACCENT),
            ("🥛 Milk (L)", f"{total_milk:,.1f}", BLUE),
            ("🥚 Eggs (pc)", f"{total_egg:,.0f}", "#f59e0b"),
            ("⚖ Weight (kg)", f"{total_weight:,.1f}", PURPLE),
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
        self.aid.delete(0, "end"); self.aid.insert(0, v[1])
        self.ptype.set(v[2])
        self.qty.delete(0, "end"); self.qty.insert(0, v[3])
        self.unit.delete(0, "end"); self.unit.insert(0, v[4] or "")
        self.date.delete(0, "end"); self.date.insert(0, str(v[5]) if v[5] else "")

    def reset_filter(self):
        self.search.delete(0, "end")
        self.filter_type.set("All")
        self.load()

    def clear(self):
        self.selected_id = None
        for w in (self.aid, self.qty, self.unit, self.date):
            w.delete(0, "end")
        self.ptype.set("Milk")

    # ---------- Validation ----------
    def _collect(self):
        if not self.aid.get().strip():
            raise ValueError("Animal ID is required.")
        d = self.date.get().strip()
        if d and not validate_date(d):
            raise ValueError("Date must be YYYY-MM-DD.")
        try:
            q = float(self.qty.get())
        except ValueError:
            raise ValueError("Quantity must be numeric.")
        return (
            self.aid.get().strip(),
            self.ptype.get(),
            q,
            self.unit.get().strip() or "-",
            d or None,
        )

    # ---------- CRUD ----------
    def add(self):
        try:
            execute(
                "INSERT INTO production (animal_id, product_type, quantity, "
                "unit, record_date) VALUES (%s,%s,%s,%s,%s)",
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
                "UPDATE production SET animal_id=%s, product_type=%s, "
                "quantity=%s, unit=%s, record_date=%s WHERE id=%s",
                self._collect() + (self.selected_id,)
            )
            self.load(); self.clear()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select a row first.")
            return
        if messagebox.askyesno("Confirm", "Delete this production record?"):
            try:
                execute("DELETE FROM production WHERE id=%s", (self.selected_id,))
                self.load(); self.clear()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    # ---------- Load ----------
    def load(self):
        q = ("SELECT id, animal_id, product_type, quantity, unit, record_date "
             "FROM production WHERE 1=1")
        params = []
        s = self.search.get().strip()
        if s:
            q += " AND animal_id LIKE %s"; params.append(f"%{s}%")
        ft = self.filter_type.get()
        if ft and ft != "All":
            q += " AND product_type=%s"; params.append(ft)
        q += " ORDER BY id DESC"

        rows = execute(q, tuple(params), fetch=True)
        self.tree.delete(*self.tree.get_children())
        for r in rows:
            tag = r["product_type"]
            self.tree.insert("", "end", values=tuple(r.values()), tags=(tag,))

        self.update_stats()