import os
import re
import customtkinter as ctk
from tkinter import messagebox, ttk
from PIL import Image
from database import execute, validate_date

QR_DIR = "qr_codes"
os.makedirs(QR_DIR, exist_ok=True)

# ---------- Theme ----------
ACCENT = "#1f6aa5"
ACCENT_HOVER = "#144870"
BG_CARD = "#f8fafc"
BORDER = "#e5e7eb"
TEXT = "#111827"
MUTED = "#6b7280"
STATUS_COLORS = {
    "Active": "#16a34a",
    "Sold": "#f59e0b",
    "Dead": "#dc2626",
}


def _safe_tag(tag: str) -> str:
    """Convert tag to a safe filename (no spaces, no special chars)."""
    return re.sub(r"[^A-Za-z0-9_\-]", "_", tag.strip())


def _generate_qr(tag: str, path: str):
    """
    Generate a QR code PNG using the `qrcode` package.
    Tries multiple API styles to be compatible with different versions.
    """
    try:
        import qrcode
    except ImportError as e:
        raise RuntimeError(
            "qrcode package not installed. Run: pip install \"qrcode[pil]\""
        ) from e

    # Style 1: qrcode.make (works on most versions)
    if hasattr(qrcode, "make"):
        img = qrcode.make(tag)
        img.save(path)
        return

    # Style 2: QRCode class
    if hasattr(qrcode, "QRCode"):
        from qrcode.constants import ERROR_CORRECT_M
        qr = qrcode.QRCode(
            version=1,
            error_correction=ERROR_CORRECT_M,
            box_size=10,
            border=4,
        )
        qr.add_data(tag)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(path)
        return

    raise RuntimeError(
        "Installed 'qrcode' package does not expose make() or QRCode(). "
        "Reinstall with: pip install --force-reinstall \"qrcode[pil]\""
    )


class AnimalsFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.selected_id = None
        self._qr_image = None  # keep reference

        # ---------- Header ----------
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(14, 4))
        ctk.CTkLabel(header, text="🐄 All Animals",
                     font=("Segoe UI", 22, "bold"),
                     text_color=TEXT).pack(side="left")
        ctk.CTkButton(header, text="＋ New Animal", width=140,
                      fg_color=ACCENT, hover_color=ACCENT_HOVER,
                      command=self.clear).pack(side="right")

        # ---------- Stats cards ----------
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.pack(fill="x", padx=20, pady=6)

        # ---------- Form card ----------
        form_card = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                                 border_width=1, border_color=BORDER)
        form_card.pack(fill="x", padx=20, pady=6)

        ctk.CTkLabel(form_card, text="Animal Details",
                     font=("Segoe UI", 14, "bold"),
                     text_color=TEXT).grid(row=0, column=0, columnspan=8,
                                           padx=16, pady=(10, 0), sticky="w")

        self.tag = ctk.CTkEntry(form_card, placeholder_text="Tag No *",
                                height=36, corner_radius=8)
        self.tag.grid(row=1, column=0, padx=6, pady=8, sticky="ew")

        self.types = {r["name"]: r["id"]
                      for r in execute("SELECT * FROM animal_types", fetch=True)}
        self.type_cb = ctk.CTkComboBox(form_card,
                                       values=list(self.types.keys()),
                                       height=36, corner_radius=8)
        self.type_cb.set("Cow")
        self.type_cb.grid(row=1, column=1, padx=6, pady=8, sticky="ew")

        self.breed = ctk.CTkEntry(form_card, placeholder_text="Breed",
                                  height=36, corner_radius=8)
        self.breed.grid(row=1, column=2, padx=6, pady=8, sticky="ew")

        self.gender = ctk.CTkComboBox(form_card, values=["Male", "Female"],
                                      height=36, corner_radius=8)
        self.gender.grid(row=1, column=3, padx=6, pady=8, sticky="ew")

        self.birth = ctk.CTkEntry(form_card,
                                  placeholder_text="Birth YYYY-MM-DD",
                                  height=36, corner_radius=8)
        self.birth.grid(row=1, column=4, padx=6, pady=8, sticky="ew")

        self.weight = ctk.CTkEntry(form_card, placeholder_text="Weight (kg)",
                                   height=36, corner_radius=8)
        self.weight.grid(row=1, column=5, padx=6, pady=8, sticky="ew")

        self.status = ctk.CTkComboBox(form_card,
                                      values=["Active", "Sold", "Dead"],
                                      height=36, corner_radius=8)
        self.status.grid(row=1, column=6, padx=6, pady=8, sticky="ew")

        self.notes = ctk.CTkEntry(form_card, placeholder_text="Notes",
                                  height=36, corner_radius=8)
        self.notes.grid(row=1, column=7, padx=6, pady=8, sticky="ew")

        for i in range(8):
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
        ctk.CTkButton(btns, text="👁 Details", fg_color="#7c3aed",
                      hover_color="#5b21b6", width=100,
                      command=self.view_details).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="🔲 Show QR", fg_color="#0f766e",
                      hover_color="#134e4a", width=100,
                      command=self.show_qr).pack(side="left", padx=3)
        ctk.CTkButton(btns, text="🔄 Refresh", fg_color="#374151",
                      hover_color="#1f2937", width=100,
                      command=self.load).pack(side="left", padx=3)

        # ---------- Search + filter ----------
        filt = ctk.CTkFrame(self, fg_color=BG_CARD, corner_radius=12,
                            border_width=1, border_color=BORDER)
        filt.pack(fill="x", padx=20, pady=6)

        self.search = ctk.CTkEntry(filt,
                                   placeholder_text="🔍 Search tag / breed / type",
                                   height=34, corner_radius=8)
        self.search.pack(side="left", padx=8, pady=8, fill="x", expand=True)
        self.search.bind("<Return>", lambda _: self.load())

        self.filter_type = ctk.CTkComboBox(
            filt, values=["All"] + list(self.types.keys()),
            width=130, height=34
        )
        self.filter_type.set("All")
        self.filter_type.pack(side="left", padx=6, pady=8)

        self.filter_status = ctk.CTkComboBox(
            filt, values=["All", "Active", "Sold", "Dead"],
            width=130, height=34
        )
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
        style.configure("Modern.Treeview",
                        background="white", foreground=TEXT,
                        rowheight=30, fieldbackground="white",
                        font=("Segoe UI", 10))
        style.configure("Modern.Treeview.Heading",
                        background=ACCENT, foreground="white",
                        font=("Segoe UI", 10, "bold"))
        style.map("Modern.Treeview",
                  background=[("selected", "#dbeafe")])

        cols = ("id", "tag", "type", "breed", "gender",
                "birth", "weight", "status", "notes")
        self.tree = ttk.Treeview(table_card, columns=cols,
                                 show="headings", height=16,
                                 style="Modern.Treeview")
        for c in cols:
            self.tree.heading(c, text=c.title())
            self.tree.column(c, width=110, anchor="w")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("status", width=90, anchor="center")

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

        total = execute("SELECT COUNT(*) AS c FROM animals",
                        fetch=True)[0]["c"]
        active = execute(
            "SELECT COUNT(*) AS c FROM animals WHERE status='Active'",
            fetch=True)[0]["c"]
        sold = execute(
            "SELECT COUNT(*) AS c FROM animals WHERE status='Sold'",
            fetch=True)[0]["c"]
        dead = execute(
            "SELECT COUNT(*) AS c FROM animals WHERE status='Dead'",
            fetch=True)[0]["c"]

        cards = [
            ("Total", total, ACCENT),
            ("Active", active, STATUS_COLORS["Active"]),
            ("Sold", sold, STATUS_COLORS["Sold"]),
            ("Dead", dead, STATUS_COLORS["Dead"]),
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
        try:
            v = self.tree.item(sel[0])["values"]
            self.selected_id = v[0]
            self.tag.delete(0, "end"); self.tag.insert(0, v[1])
            self.type_cb.set(v[2])
            self.breed.delete(0, "end"); self.breed.insert(0, v[3] or "")
            self.gender.set(v[4])
            self.birth.delete(0, "end")
            self.birth.insert(0, str(v[5]) if v[5] else "")
            self.weight.delete(0, "end")
            self.weight.insert(0, str(v[6]) if v[6] else "")
            self.status.set(v[7])
            self.notes.delete(0, "end"); self.notes.insert(0, v[8] or "")
        except Exception:
            pass

    def reset_filter(self):
        self.search.delete(0, "end")
        self.filter_type.set("All")
        self.filter_status.set("All")
        self.load()

    def clear(self):
        self.selected_id = None
        for w in (self.tag, self.breed, self.birth, self.weight, self.notes):
            w.delete(0, "end")
        self.type_cb.set("Cow")
        self.gender.set("Female")
        self.status.set("Active")

    # ---------- QR ----------
    def _make_qr(self, tag):
        safe = _safe_tag(tag)
        path = os.path.join(QR_DIR, f"{safe}.png")
        _generate_qr(tag, path)
        return path

    def _delete_qr(self, tag):
        safe = _safe_tag(tag)
        path = os.path.join(QR_DIR, f"{safe}.png")
        if os.path.exists(path):
            try:
                os.remove(path)
            except OSError:
                pass

    def show_qr(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select an animal first.")
            return
        tag = self.tag.get().strip()
        if not tag:
            messagebox.showwarning("No Tag", "Tag No is empty.")
            return

        try:
            path = self._make_qr(tag)
            self._qr_image = ctk.CTkImage(Image.open(path), size=(280, 280))
        except Exception as e:
            messagebox.showerror("QR Error", str(e))
            return

        win = ctk.CTkToplevel(self)
        win.title(f"QR - {tag}")
        win.geometry("360x440")
        win.grab_set()
        ctk.CTkLabel(win, image=self._qr_image, text="").pack(pady=14)
        ctk.CTkLabel(win, text=f"Tag: {tag}",
                     font=("Segoe UI", 14, "bold")).pack()
        ctk.CTkButton(win, text="Close", command=win.destroy,
                      fg_color=ACCENT).pack(pady=12)

    # ---------- Validation ----------
    def _collect(self):
        tag = self.tag.get().strip()
        if not tag:
            raise ValueError("Tag No is required.")
        if self.type_cb.get() not in self.types:
            raise ValueError("Invalid animal type selected.")

        birth = self.birth.get().strip()
        if birth and not validate_date(birth):
            raise ValueError("Birth date must be YYYY-MM-DD.")

        weight_raw = self.weight.get().strip()
        if weight_raw:
            try:
                weight = float(weight_raw)
                if weight < 0:
                    raise ValueError
            except ValueError:
                raise ValueError("Weight must be a positive number.")
        else:
            weight = None

        return (
            tag, self.types[self.type_cb.get()],
            self.breed.get().strip() or None,
            self.gender.get(), birth or None, weight,
            self.status.get(), self.notes.get().strip() or None,
        )

    # ---------- CRUD ----------
    def add(self):
        try:
            p = self._collect()
            qr = self._make_qr(p[0])
            execute(
                "INSERT INTO animals (tag_no, animal_type_id, breed, gender, "
                "birth_date, weight, status, notes, qr_code) "
                "VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                p + (qr,)
            )
            self.load()
            self.clear()
        except Exception as e:
            msg = str(e)
            if "Duplicate entry" in msg and "tag_no" in msg:
                messagebox.showerror(
                    "Duplicate Tag",
                    "This tag already exists. Use a unique tag."
                )
            else:
                messagebox.showerror("Error", msg)

    def update(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select a row first.")
            return
        try:
            old_row = execute(
                "SELECT tag_no FROM animals WHERE id=%s",
                (self.selected_id,), fetch=True
            )
            old_tag = old_row[0]["tag_no"] if old_row else None

            p = self._collect()
            qr = self._make_qr(p[0])
            execute(
                "UPDATE animals SET tag_no=%s, animal_type_id=%s, breed=%s, "
                "gender=%s, birth_date=%s, weight=%s, status=%s, notes=%s, "
                "qr_code=%s WHERE id=%s",
                p + (qr, self.selected_id)
            )

            if old_tag and old_tag != p[0]:
                self._delete_qr(old_tag)

            self.load()
            self.clear()
        except Exception as e:
            msg = str(e)
            if "Duplicate entry" in msg and "tag_no" in msg:
                messagebox.showerror(
                    "Duplicate Tag",
                    "This tag already exists. Use a unique tag."
                )
            else:
                messagebox.showerror("Error", msg)

    def delete(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select a row first.")
            return
        if not messagebox.askyesno(
            "Confirm",
            "Delete this animal and ALL its records "
            "(health, vaccination, feeding, breeding, production)?"
        ):
            return
        try:
            tag = self.tag.get().strip()
            execute("DELETE FROM animals WHERE id=%s", (self.selected_id,))
            if tag:
                self._delete_qr(tag)
            self.load()
            self.clear()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ---------- Details ----------
    def view_details(self):
        if not self.selected_id:
            messagebox.showwarning("Select", "Select an animal first.")
            return
        row = execute(
            "SELECT a.*, at.name AS type_name FROM animals a "
            "JOIN animal_types at ON a.animal_type_id=at.id WHERE a.id=%s",
            (self.selected_id,), fetch=True
        )
        if not row:
            return
        a = row[0]

        health = execute(
            "SELECT COUNT(*) AS c FROM health_records WHERE animal_id=%s",
            (self.selected_id,), fetch=True)[0]["c"]
        vac = execute(
            "SELECT COUNT(*) AS c FROM vaccinations WHERE animal_id=%s",
            (self.selected_id,), fetch=True)[0]["c"]
        feed = execute(
            "SELECT IFNULL(SUM(quantity),0) AS s FROM feeding "
            "WHERE animal_id=%s", (self.selected_id,), fetch=True
        )[0]["s"]
        prod = execute(
            "SELECT IFNULL(SUM(quantity),0) AS s FROM production "
            "WHERE animal_id=%s", (self.selected_id,), fetch=True
        )[0]["s"]

        win = ctk.CTkToplevel(self)
        win.title(f"Animal Details - {a['tag_no']}")
        win.geometry("520x620")
        win.grab_set()

        ctk.CTkLabel(win, text=f"🐄 {a['tag_no']}",
                     font=("Segoe UI", 20, "bold"),
                     text_color=ACCENT).pack(pady=(16, 6))

        info = (
            f"Type:        {a['type_name']}\n"
            f"Breed:       {a['breed'] or '-'}\n"
            f"Gender:      {a['gender']}\n"
            f"Birth Date:  {a['birth_date']}\n"
            f"Weight:      {a['weight']} kg\n"
            f"Status:      {a['status']}\n"
            f"Notes:       {a['notes'] or '-'}\n"
            f"Created:     {a['created_at']}\n\n"
            f"───── Records ─────\n"
            f"🩺 Health Entries: {health}\n"
            f"💉 Vaccinations:   {vac}\n"
            f"🌾 Total Feed:     {feed} kg\n"
            f"🥛 Total Product:  {prod}\n"
        )
        box = ctk.CTkTextbox(win, width=460, height=400,
                             font=("Consolas", 13), corner_radius=8)
        box.pack(padx=20, pady=10)
        box.insert("1.0", info)
        box.configure(state="disabled")

        ctk.CTkButton(win, text="Close", command=win.destroy,
                      fg_color=ACCENT).pack(pady=10)

    # ---------- Load ----------
    def load(self):
        q = ("SELECT a.id, a.tag_no, at.name AS type, a.breed, a.gender, "
             "a.birth_date, a.weight, a.status, a.notes "
             "FROM animals a JOIN animal_types at ON a.animal_type_id=at.id "
             "WHERE 1=1")
        params = []

        s = self.search.get().strip()
        if s:
            q += (" AND (a.tag_no LIKE %s OR a.breed LIKE %s "
                  "OR at.name LIKE %s)")
            params += [f"%{s}%", f"%{s}%", f"%{s}%"]

        ft = self.filter_type.get()
        if ft and ft != "All":
            q += " AND at.name=%s"
            params.append(ft)

        fs = self.filter_status.get()
        if fs and fs != "All":
            q += " AND a.status=%s"
            params.append(fs)

        q += " ORDER BY a.id DESC"

        rows = execute(q, tuple(params), fetch=True)
        self.tree.delete(*self.tree.get_children())
        for r in rows:
            self.tree.insert("", "end", values=tuple(r.values()),
                             tags=(r["status"],))

        self.update_stats()