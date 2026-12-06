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

STATUS_COLORS = {
    "Mated": "#0ea5e9",
    "Pregnant": "#16a34a",
    "Not Pregnant": "#f59e0b",
    "Delivered": "#7c3aed",
}


class BreedingFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.selected_id = None

        # ---------- Header ----------
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(14, 4))
        ctk.CTkLabel(header, text="🧬 Breeding Management",
                     font=("Segoe UI", 22, "bold"),
                     text_color=TEXT).pack(side="left")
        ctk.CTkButton(header, text="＋ New Record", width=140,
                      fg_color=ACCENT, hover_color=ACCENT_HOVER,
                      command=self.clear).pack(side="right")

        # ---------- Stats ----------
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.pack(fill="x", padx=20, pady=6)

        # ---------- Form card ----------
        form_card = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                                 border_width=1, border_color=BORDER)
        form_card.pack(fill="x", padx=20, pady=6)

        ctk.CTkLabel(form_card, text="Breeding Details",
                     font=("Segoe UI", 14, "bold"),
                     text_color=TEXT).grid(row=0, column=0, columnspan=7,
                                           padx=16, pady=(10, 0), sticky="w")

        self.fid = ctk.CTkEntry(form_card, placeholder_text="Female ID *",
                                height=36, corner_radius=8)
        self.fid.grid(row=1, column=0, padx=6, pady=8, sticky="ew")

        self.mid = ctk.CTkEntry(form_card, placeholder_text="Male ID",
                                height=36, corner_radius=8)
        self.mid.grid(row=1, column=1, padx=6, pady=8, sticky="ew")

        self.mdate = ctk.CTkEntry(form_card, placeholder_text="Mating YYYY-MM-DD",
                                  height=36, corner_radius=8)
        self.mdate.grid(row=1, column=2, padx=6, pady=8, sticky="ew")

        self.preg = ctk.CTkComboBox(form_card,
                                    values=["Mated", "Pregnant",
                                            "Not Pregnant", "Delivered"],
                                    height=36, corner_radius=8)
        self.preg.grid(row=1, column=3, padx=6, pady=8, sticky="ew")

        self.edate = ctk.CTkEntry(form_card, placeholder_text="Expected YYYY-MM-DD",
                                  height=36, corner_radius=8)
        self.edate.grid(row=1, column=4, padx=6, pady=8, sticky="ew")

        self.ddate = ctk.CTkEntry(form_card, placeholder_text="Delivery YYYY-MM-DD",
                                  height=36, corner_radius=8)
        self.ddate.grid(row=1, column=5, padx=6, pady=8, sticky="ew")

        self.notes = ctk.CTkEntry(form_card, placeholder_text="Notes",
                                  height=36, corner_radius=8)
        self.notes.grid(row=1, column=6, padx=6, pady=8, sticky="ew")

        for i in range(7):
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

        # ---------- Search / Filter ----------
        filt = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                            border_width=1, border_color=BORDER)
        filt.pack(fill="x", padx=20, pady=6)

        self.search = ctk.CTkEntry(filt, placeholder_text="🔍 Search female / male ID",
                                   height=34, corner_radius=8)
        self.search.pack(side="left", padx=8, pady=8, fill="x", expand=True)
        self.search.bind("<Return>", lambda _: self.load())

        self.filter_status = ctk.CTkComboBox(filt,
                                             values=["All", "Mated", "Pregnant",
                                                     "Not Pregnant", "Delivered"],
                                             width=150, height=34)
        self.filter_status.set("All")
        self.filter_status.pack(side="left", padx=6, pady=8)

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
        style.configure("Breeding.Treeview",
                        background="white", foreground=TEXT,
                        rowheight=30, fieldbackground="white",
                        font=("Segoe UI", 10))
        style.configure("Breeding.Treeview.Heading",
                        background=ACCENT, foreground="white",
                        font=("Segoe UI", 10, "bold"))
        style.map("Breeding.Treeview",
                  background=[("selected", "#dbeafe")])

        cols = ("id", "female", "male", "mating", "status",
                "expected", "delivery", "notes")
        self.tree = ttk.Treeview(table_card, columns=cols, show="headings",
                                 height=16, style="Breeding.Treeview")
        for c in cols:
            self.tree.heading(c, text=c.title())
            self.tree.column(c, width=110, anchor="w")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("status", width=100, anchor="center")

        for status, color in STATUS_COLORS.items():
            self.tree.tag_configure(status, foreground=color)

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

        total = execute("SELECT COUNT(*) AS c FROM breeding", fetch=True)[0]["c"]
        mated = execute("SELECT COUNT(*) AS c FROM breeding WHERE pregnancy_status='Mated'", fetch=True)[0]["c"]
        pregnant = execute("SELECT COUNT(*) AS c FROM breeding WHERE pregnancy_status='Pregnant'", fetch=True)[0]["c"]
        delivered = execute("SELECT COUNT(*) AS c FROM breeding WHERE pregnancy_status='Delivered'", fetch=True)[0]["c"]

        cards = [
            ("Total", total, ACCENT),
            ("Mated", mated, "#0ea5e9"),
            ("Pregnant", pregnant, "#16a34a"),
            ("Delivered", delivered, "#7c3aed"),
        ]
        for label, val, color in cards:
            card = ctk.CTkFrame(self.stats_frame, fg_color=BG_CARD,
                                corner_radius=12, border_width=1,
                                border_color=BORDER)
            card.pack(side="left", expand=True, fill="both", padx=6, pady=4)
            ctk.CTkLabel(card, text=label, font=("Segoe UI", 11),
                         text_color=MUTED).pack(pady=(10, 0))
            ctk.CTkLabel(card, text=str(val),
                         font=("Segoe UI", 20, "bold"),
                         text_color=color).pack(pady=(0, 10))

    # ---------- Events ----------
    def on_select(self, _):
        sel = self.tree.selection()
        if not sel:
            return
        v = self.tree.item(sel[0])["values"]
        self.selected_id = v[0]
        self.fid.delete(0, "end"); self.fid.insert(0, v[1])
        self.mid.delete(0, "end"); self.mid.insert(0, v[2] or "")
        self.mdate.delete(0, "end"); self.mdate.insert(0, str(v[3]) if v[3] else "")
        self.preg.set(v[4])
        self.edate.delete(0, "end"); self.edate.insert(0, str(v[5]) if v[5] else "")
        self.ddate.delete(0, "end"); self.ddate.insert(0, str(v[6]) if v[6] else "")
        self.notes.delete(0, "end"); self.notes.insert(0, v[7] or "")

    def reset_filter(self):
        self.search.delete(0, "end")
        self.filter_status.set("All")
        self.load()

    def clear(self):
        self.selected_id = None
        for w in (self.fid, self.mid, self.mdate,
                  self.edate, self.ddate, self.notes):
            w.delete(0, "end")
        self.preg.set("Mated")

    # ---------- Validation ----------
    def _collect(self):
        if not self.fid.get().strip():
            raise ValueError("Female ID is required.")
        for d, label in [(self.mdate.get(), "Mating"),
                         (self.edate.get(), "Expected"),
                         (self.ddate.get(), "Delivery")]:
            if d.strip() and not validate_date(d):
                raise ValueError(f"{label} date must be YYYY-MM-DD.")
        return (
            self.fid.get().strip(),
            self.mid.get().strip() or None,
            self.mdate.get().strip() or None,
            self.preg.get(),
            self.edate.get().strip() or None,
            self.ddate.get().strip() or None,
            self.notes.get().strip() or None,
        )

    # ---------- CRUD ----------
    def add(self):
        try:
            execute(
                "INSERT INTO breeding (female_id, male_id, mating_date, "
                "pregnancy_status, expected_delivery, delivery_date, notes) "
                "VALUES (%s,%s,%s,%s,%s,%s,%s)",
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
                "UPDATE breeding SET female_id=%s, male_id=%s, mating_date=%s, "
                "pregnancy_status=%s, expected_delivery=%s, delivery_date=%s, "
                "notes=%s WHERE id=%s",
                self._collect() + (self.selected_id,)
            )
            self.load(); self.clear()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select a row first.")
            return
        if messagebox.askyesno("Confirm", "Delete this breeding record?"):
            try:
                execute("DELETE FROM breeding WHERE id=%s", (self.selected_id,))
                self.load(); self.clear()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    # ---------- Load ----------
    def load(self):
        q = ("SELECT id, female_id, male_id, mating_date, pregnancy_status, "
             "expected_delivery, delivery_date, notes "
             "FROM breeding WHERE 1=1")
        params = []
        s = self.search.get().strip()
        if s:
            q += " AND (female_id LIKE %s OR male_id LIKE %s)"
            params += [f"%{s}%", f"%{s}%"]
        fs = self.filter_status.get()
        if fs and fs != "All":
            q += " AND pregnancy_status=%s"
            params.append(fs)
        q += " ORDER BY id DESC"

        rows = execute(q, tuple(params), fetch=True)
        self.tree.delete(*self.tree.get_children())
        for r in rows:
            tag = r["pregnancy_status"]
            self.tree.insert("", "end", values=tuple(r.values()), tags=(tag,))

        self.update_stats()