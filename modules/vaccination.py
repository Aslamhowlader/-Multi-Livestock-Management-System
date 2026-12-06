import customtkinter as ctk
from tkinter import messagebox, ttk
from database import execute, validate_date
from datetime import date, datetime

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
BLUE = "#0ea5e9"


class VaccinationFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.selected_id = None

        # ---------- Header ----------
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(14, 4))
        ctk.CTkLabel(header, text="💉 Vaccination Management",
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

        ctk.CTkLabel(form_card, text="Vaccination Record Details",
                     font=("Segoe UI", 14, "bold"),
                     text_color=TEXT).grid(row=0, column=0, columnspan=5,
                                           padx=16, pady=(10, 0), sticky="w")

        self.aid = ctk.CTkEntry(form_card, placeholder_text="Animal ID *",
                                height=36, corner_radius=8)
        self.aid.grid(row=1, column=0, padx=6, pady=8, sticky="ew")

        self.vac = ctk.CTkEntry(form_card, placeholder_text="Vaccine Name",
                                height=36, corner_radius=8)
        self.vac.grid(row=1, column=1, padx=6, pady=8, sticky="ew")

        self.vdate = ctk.CTkEntry(form_card,
                                  placeholder_text="Vaccine Date YYYY-MM-DD",
                                  height=36, corner_radius=8)
        self.vdate.grid(row=1, column=2, padx=6, pady=8, sticky="ew")

        self.ddate = ctk.CTkEntry(form_card,
                                  placeholder_text="Due Date YYYY-MM-DD",
                                  height=36, corner_radius=8)
        self.ddate.grid(row=1, column=3, padx=6, pady=8, sticky="ew")

        self.notes = ctk.CTkEntry(form_card, placeholder_text="Notes",
                                  height=36, corner_radius=8)
        self.notes.grid(row=1, column=4, padx=6, pady=8, sticky="ew")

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
        ctk.CTkButton(btns, text="✖ Delete", fg_color=RED,
                      hover_color="#991b1b", width=100,
                      command=self.delete).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="↺ Clear", fg_color="#6b7280",
                      hover_color="#374151", width=90,
                      command=self.clear).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="⏰ Due Soon (30d)", fg_color=ORANGE,
                      hover_color="#b45309", width=140,
                      command=self.load_due).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="🔄 Refresh", fg_color="#374151",
                      hover_color="#1f2937", width=100,
                      command=self.load).pack(side="left", padx=3)

        # ---------- Search ----------
        filt = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                            border_width=1, border_color=BORDER)
        filt.pack(fill="x", padx=20, pady=6)

        self.search = ctk.CTkEntry(filt,
                                   placeholder_text="🔍 Search animal ID / vaccine",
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
        style.configure("Vacc.Treeview",
                        background="white", foreground=TEXT,
                        rowheight=30, fieldbackground="white",
                        font=("Segoe UI", 10))
        style.configure("Vacc.Treeview.Heading",
                        background=ACCENT, foreground="white",
                        font=("Segoe UI", 10, "bold"))
        style.map("Vacc.Treeview",
                  background=[("selected", "#dbeafe")])

        cols = ("id", "animal_id", "vaccine", "date", "due_date", "notes")
        self.tree = ttk.Treeview(table_card, columns=cols, show="headings",
                                 height=16, style="Vacc.Treeview")
        for c in cols:
            self.tree.heading(c, text=c.title())
            self.tree.column(c, width=130, anchor="w")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("date", width=110, anchor="center")
        self.tree.column("due_date", width=110, anchor="center")

        # ট্যাগ: Due Soon (লাল), Completed (সবুজ), Normal (স্বাভাবিক)
        self.tree.tag_configure("overdue", foreground=RED)
        self.tree.tag_configure("due_soon", foreground=ORANGE)
        self.tree.tag_configure("completed", foreground=GREEN)
        self.tree.tag_configure("normal", foreground=TEXT)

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

        total = execute("SELECT COUNT(*) AS c FROM vaccinations",
                        fetch=True)[0]["c"]
        due_30 = execute(
            "SELECT COUNT(*) AS c FROM vaccinations "
            "WHERE due_date IS NOT NULL AND due_date <= CURDATE() + INTERVAL 30 DAY "
            "AND due_date >= CURDATE()", fetch=True
        )[0]["c"]
        overdue = execute(
            "SELECT COUNT(*) AS c FROM vaccinations "
            "WHERE due_date IS NOT NULL AND due_date < CURDATE()", fetch=True
        )[0]["c"]
        this_month = execute(
            "SELECT COUNT(*) AS c FROM vaccinations "
            "WHERE MONTH(vaccine_date)=MONTH(CURDATE()) "
            "AND YEAR(vaccine_date)=YEAR(CURDATE())", fetch=True
        )[0]["c"]

        cards = [
            ("Total Records", total, ACCENT),
            ("This Month", this_month, BLUE),
            ("Due in 30d", due_30, ORANGE),
            ("Overdue", overdue, RED),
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
        self.vac.delete(0, "end"); self.vac.insert(0, v[2] or "")
        self.vdate.delete(0, "end"); self.vdate.insert(0, str(v[3]) if v[3] else "")
        self.ddate.delete(0, "end"); self.ddate.insert(0, str(v[4]) if v[4] else "")
        self.notes.delete(0, "end"); self.notes.insert(0, v[5] or "")

    def reset_filter(self):
        self.search.delete(0, "end")
        self.load()

    def clear(self):
        self.selected_id = None
        for w in (self.aid, self.vac, self.vdate, self.ddate, self.notes):
            w.delete(0, "end")

    # ---------- Validation ----------
    def _collect(self):
        if not self.aid.get().strip():
            raise ValueError("Animal ID is required.")
        vdate = self.vdate.get().strip()
        ddate = self.ddate.get().strip()
        if vdate and not validate_date(vdate):
            raise ValueError("Vaccine date must be YYYY-MM-DD.")
        if ddate and not validate_date(ddate):
            raise ValueError("Due date must be YYYY-MM-DD.")
        return (
            self.aid.get().strip(),
            self.vac.get().strip() or None,
            vdate or None,
            ddate or None,
            self.notes.get().strip() or None,
        )

    # ---------- CRUD ----------
    def add(self):
        try:
            execute(
                "INSERT INTO vaccinations (animal_id, vaccine_name, "
                "vaccine_date, due_date, notes) VALUES (%s,%s,%s,%s,%s)",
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
                "UPDATE vaccinations SET animal_id=%s, vaccine_name=%s, "
                "vaccine_date=%s, due_date=%s, notes=%s WHERE id=%s",
                self._collect() + (self.selected_id,)
            )
            self.load(); self.clear()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select a row first.")
            return
        if messagebox.askyesno("Confirm", "Delete this vaccination record?"):
            try:
                execute("DELETE FROM vaccinations WHERE id=%s",
                        (self.selected_id,))
                self.load(); self.clear()
            except Exception as e:
                messagebox.showerror("Error", str(e))

    # ---------- Load ----------
    def load(self):
        q = ("SELECT id, animal_id, vaccine_name, vaccine_date, due_date, notes "
             "FROM vaccinations WHERE 1=1")
        params = []
        s = self.search.get().strip()
        if s:
            q += " AND (animal_id LIKE %s OR vaccine_name LIKE %s)"
            params += [f"%{s}%", f"%{s}%"]
        q += " ORDER BY id DESC"

        rows = execute(q, tuple(params), fetch=True)
        self._fill(rows)

    def load_due(self):
        rows = execute(
            "SELECT id, animal_id, vaccine_name, vaccine_date, due_date, notes "
            "FROM vaccinations "
            "WHERE due_date IS NOT NULL "
            "AND due_date <= CURDATE() + INTERVAL 30 DAY "
            "ORDER BY due_date ASC", fetch=True
        )
        self._fill(rows)

    # ---------- Fill table with status tags ----------
    def _fill(self, rows):
        self.tree.delete(*self.tree.get_children())
        today = date.today()

        for r in rows:
            tag = "normal"
            due = r.get("due_date")
            if due:
                try:
                    due_d = (due if isinstance(due, date)
                             else datetime.strptime(str(due), "%Y-%m-%d").date())
                    delta = (due_d - today).days
                    if delta < 0:
                        tag = "overdue"
                    elif delta <= 30:
                        tag = "due_soon"
                    else:
                        tag = "completed"
                except Exception:
                    tag = "normal"

            self.tree.insert("", "end", values=tuple(r.values()), tags=(tag,))

        self.update_stats()