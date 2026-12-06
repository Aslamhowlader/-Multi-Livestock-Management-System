import customtkinter as ctk
from tkinter import messagebox, ttk
from database import execute

# ---------- Theme ----------
ACCENT = "#1f6aa5"
ACCENT_HOVER = "#144870"
BG_CARD = "#f8fafc"
BORDER = "#e5e7eb"
TEXT = "#111827"
MUTED = "#6b7280"
RED = "#dc2626"
GREEN = "#16a34a"
ORANGE = "#f59e0b"

LOW_STOCK_THRESHOLD = 5   # এই সীমার নিচে হলে লাল হাইলাইট


class InventoryFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.selected_id = None

        # ---------- Header ----------
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(14, 4))
        ctk.CTkLabel(header, text="📦 Inventory Management",
                     font=("Segoe UI", 22, "bold"),
                     text_color=TEXT).pack(side="left")
        ctk.CTkButton(header, text="＋ New Item", width=140,
                      fg_color=ACCENT, hover_color=ACCENT_HOVER,
                      command=self.clear).pack(side="right")

        # ---------- Stats cards ----------
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.pack(fill="x", padx=20, pady=6)

        # ---------- Form card ----------
        form_card = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                                 border_width=1, border_color=BORDER)
        form_card.pack(fill="x", padx=20, pady=6)

        ctk.CTkLabel(form_card, text="Inventory Item Details",
                     font=("Segoe UI", 14, "bold"),
                     text_color=TEXT).grid(row=0, column=0, columnspan=5,
                                           padx=16, pady=(10, 0), sticky="w")

        self.name = ctk.CTkEntry(form_card, placeholder_text="Item Name *",
                                 height=36, corner_radius=8)
        self.name.grid(row=1, column=0, padx=6, pady=8, sticky="ew")

        self.cat = ctk.CTkComboBox(form_card,
                                   values=["Feed", "Medicine", "Equipment"],
                                   height=36, corner_radius=8)
        self.cat.grid(row=1, column=1, padx=6, pady=8, sticky="ew")

        self.qty = ctk.CTkEntry(form_card, placeholder_text="Quantity",
                                height=36, corner_radius=8)
        self.qty.grid(row=1, column=2, padx=6, pady=8, sticky="ew")

        self.unit = ctk.CTkEntry(form_card, placeholder_text="Unit",
                                 height=36, corner_radius=8)
        self.unit.grid(row=1, column=3, padx=6, pady=8, sticky="ew")

        self.price = ctk.CTkEntry(form_card, placeholder_text="Unit Price",
                                  height=36, corner_radius=8)
        self.price.grid(row=1, column=4, padx=6, pady=8, sticky="ew")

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

        # ---------- Search / Filter ----------
        filt = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                            border_width=1, border_color=BORDER)
        filt.pack(fill="x", padx=20, pady=6)

        self.search = ctk.CTkEntry(filt,
                                   placeholder_text="🔍 Search item name",
                                   height=34, corner_radius=8)
        self.search.pack(side="left", padx=8, pady=8, fill="x", expand=True)
        self.search.bind("<Return>", lambda _: self.load())

        self.filter_cat = ctk.CTkComboBox(filt,
                                          values=["All", "Feed", "Medicine",
                                                  "Equipment"],
                                          width=130, height=34)
        self.filter_cat.set("All")
        self.filter_cat.pack(side="left", padx=6, pady=8)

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
        style.configure("Inventory.Treeview",
                        background="white", foreground=TEXT,
                        rowheight=30, fieldbackground="white",
                        font=("Segoe UI", 10))
        style.configure("Inventory.Treeview.Heading",
                        background=ACCENT, foreground="white",
                        font=("Segoe UI", 10, "bold"))
        style.map("Inventory.Treeview",
                  background=[("selected", "#dbeafe")])

        cols = ("id", "name", "category", "qty", "unit", "price")
        self.tree = ttk.Treeview(table_card, columns=cols, show="headings",
                                 height=16, style="Inventory.Treeview")
        for c in cols:
            self.tree.heading(c, text=c.title())
            self.tree.column(c, width=130, anchor="w")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("qty", width=90, anchor="e")
        self.tree.column("price", width=110, anchor="e")

        # Row color: low stock লাল, স্বাভাবিক সবুজ
        self.tree.tag_configure("low", foreground=RED)
        self.tree.tag_configure("ok", foreground=TEXT)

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

        total = execute("SELECT COUNT(*) AS c FROM inventory",
                        fetch=True)[0]["c"]
        feed = execute("SELECT COUNT(*) AS c FROM inventory "
                       "WHERE category='Feed'", fetch=True)[0]["c"]
        medicine = execute("SELECT COUNT(*) AS c FROM inventory "
                           "WHERE category='Medicine'", fetch=True)[0]["c"]
        low = execute(
            "SELECT COUNT(*) AS c FROM inventory WHERE quantity <= %s",
            (LOW_STOCK_THRESHOLD,), fetch=True
        )[0]["c"]
        total_value = execute(
            "SELECT IFNULL(SUM(quantity * unit_price),0) AS t FROM inventory",
            fetch=True
        )[0]["t"]

        cards = [
            ("Total Items", total, ACCENT),
            ("Feed", feed, GREEN),
            ("Medicine", medicine, "#0ea5e9"),
            ("Low Stock", low, RED),
            ("Total Value", f"৳ {total_value:,.0f}", "#7c3aed"),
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
        self.name.delete(0, "end"); self.name.insert(0, v[1])
        self.cat.set(v[2])
        self.qty.delete(0, "end"); self.qty.insert(0, v[3])
        self.unit.delete(0, "end"); self.unit.insert(0, v[4] or "")
        self.price.delete(0, "end"); self.price.insert(0, v[5])

    def reset_filter(self):
        self.search.delete(0, "end")
        self.filter_cat.set("All")
        self.load()

    def clear(self):
        self.selected_id = None
        for w in (self.name, self.qty, self.unit, self.price):
            w.delete(0, "end")
        self.cat.set("Feed")

    # ---------- Validation ----------
    def _collect(self):
        if not self.name.get().strip():
            raise ValueError("Item name is required.")
        try:
            q = float(self.qty.get() or 0)
            p = float(self.price.get() or 0)
        except ValueError:
            raise ValueError("Quantity and Price must be numeric.")
        return (
            self.name.get().strip(),
            self.cat.get(),
            q,
            self.unit.get().strip() or "-",
            p,
        )

    # ---------- CRUD ----------
    def add(self):
        try:
            execute(
                "INSERT INTO inventory (item_name, category, quantity, unit, unit_price) "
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
                "UPDATE inventory SET item_name=%s, category=%s, quantity=%s, "
                "unit=%s, unit_price=%s WHERE id=%s",
                self._collect() + (self.selected_id,)
            )
            self.load(); self.clear()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select a row first.")
            return
        if messagebox.askyesno("Confirm", "Delete this inventory item?"):
            try:
                execute("DELETE FROM inventory WHERE id=%s", (self.selected_id,))
                self.load(); self.clear()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    # ---------- Load ----------
    def load(self):
        q = ("SELECT id, item_name, category, quantity, unit, unit_price "
             "FROM inventory WHERE 1=1")
        params = []
        s = self.search.get().strip()
        if s:
            q += " AND item_name LIKE %s"; params.append(f"%{s}%")
        fc = self.filter_cat.get()
        if fc and fc != "All":
            q += " AND category=%s"; params.append(fc)
        q += " ORDER BY id DESC"

        rows = execute(q, tuple(params), fetch=True)
        self.tree.delete(*self.tree.get_children())
        for r in rows:
            tag = "low" if float(r["quantity"]) <= LOW_STOCK_THRESHOLD else "ok"
            self.tree.insert("", "end", values=tuple(r.values()), tags=(tag,))

        self.update_stats()