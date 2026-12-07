"""Modern Login & Registration UI — colorful, fixed-width, fullscreen-ready."""
import customtkinter as ctk
from tkinter import messagebox
from database import execute
from modules.auth_logic import (
    validate_username, validate_password,
    hash_password, generate_salt, verify_password,
)

# ---------- Theme ----------
ACCENT = "#1f6aa5"
ACCENT_HOVER = "#144870"
CARD_BG = "#ffffff"
BORDER = "#e2e8f0"
TEXT = "#0f172a"
MUTED = "#64748b"
BG = "#f0f9ff"


class AuthWindow(ctk.CTkToplevel):
    def __init__(self, master, on_success):
        super().__init__(master)
        self.on_success = on_success
        self.title("Login")
        self.geometry("500x720")
        self.resizable(False, False)
        self.grab_set()
        self.configure(fg_color=BG)

        # Center Window
        self.update_idletasks()
        x = (self.winfo_screenwidth() - 500) // 2
        y = (self.winfo_screenheight() - 720) // 2
        self.geometry(f"+{x}+{y}")

        # Fullscreen state + keys
        self._fullscreen = False
        self.bind("<F11>", lambda e: self._toggle_fullscreen())
        self.bind("<Escape>", lambda e: self._exit_fullscreen())

        # ---------- Fixed-Width Center Container ----------
        # place() ব্যবহার করা হয়েছে যাতে ফুলস্ক্রিনেও কার্ডটি মাঝখানে ছোট থাকে
        self.center_frame = ctk.CTkFrame(self, fg_color="transparent", width=420)
        self.center_frame.place(relx=0.5, rely=0.5, anchor="center")

        # ---------- Header ----------
        logo = ctk.CTkFrame(self.center_frame, fg_color="transparent")
        logo.pack(pady=(0, 10))

        ctk.CTkLabel(logo, text="🐄",
                     font=("Segoe UI", 56)).pack()
        ctk.CTkLabel(logo, text="Livestock Manager",
                     font=("Segoe UI", 24, "bold"),
                     text_color=ACCENT).pack()

        self.subtitle = ctk.CTkLabel(
            logo, text="Welcome back",
            font=("Segoe UI", 12), text_color=MUTED
        )
        self.subtitle.pack(pady=(4, 0))

        # ---------- Card ----------
        self.card = ctk.CTkFrame(
            self.center_frame, fg_color=CARD_BG, corner_radius=18,
            border_width=2, border_color=ACCENT
        )
        self.card.pack(fill="x", pady=10)

        inner = ctk.CTkFrame(self.card, fg_color="transparent")
        inner.pack(fill="both", padx=26, pady=26)

        # Username
        ctk.CTkLabel(inner, text="👤  Username",
                     font=("Segoe UI", 12, "bold"),
                     text_color=TEXT, anchor="w").pack(fill="x")

        self.username = ctk.CTkEntry(
            inner, height=50, corner_radius=10,
            placeholder_text="Enter username",
            font=("Segoe UI", 14),
            fg_color="#f8fafc",
            border_color=BORDER
        )
        self.username.pack(fill="x", pady=(6, 16))

        # Password
        ctk.CTkLabel(inner, text="🔒  Password",
                     font=("Segoe UI", 12, "bold"),
                     text_color=TEXT, anchor="w").pack(fill="x")

        pw_frame = ctk.CTkFrame(inner, fg_color="transparent")
        pw_frame.pack(fill="x", pady=(6, 20))

        self.password = ctk.CTkEntry(
            pw_frame, height=50, corner_radius=10,
            placeholder_text="Enter password",
            show="•", font=("Segoe UI", 14),
            fg_color="#f8fafc",
            border_color=BORDER
        )
        self.password.pack(side="left", fill="x", expand=True)

        self.show_pw = False
        self.toggle_btn = ctk.CTkButton(
            pw_frame, text="👁", width=50, height=50,
            fg_color="#eff6ff", text_color=ACCENT,
            hover_color="#dbeafe", corner_radius=10,
            command=self.toggle_password
        )
        self.toggle_btn.pack(side="right", padx=(8, 0))

        # Main Button
        self.main_btn = ctk.CTkButton(
            inner, text="Login", height=50, corner_radius=10,
            fg_color=ACCENT, hover_color=ACCENT_HOVER,
            font=("Segoe UI", 16, "bold"),
            command=self.login
        )
        self.main_btn.pack(fill="x", pady=(4, 14))

        # Switch mode
        switch_frame = ctk.CTkFrame(inner, fg_color="transparent")
        switch_frame.pack(fill="x")

        self.switch_label = ctk.CTkLabel(
            switch_frame, text="Don't have an account?",
            font=("Segoe UI", 11), text_color=MUTED
        )
        self.switch_label.pack(side="left")

        self.switch_btn = ctk.CTkButton(
            switch_frame, text="Create one", width=110, height=30,
            fg_color="transparent", text_color=ACCENT,
            hover_color="#eff6ff", font=("Segoe UI", 11, "bold"),
            command=self.toggle_mode
        )
        self.switch_btn.pack(side="right")

        # Footer
        ctk.CTkLabel(self.center_frame, text="🔒 Your data is stored locally",
                     font=("Segoe UI", 10),
                     text_color=MUTED).pack(side="bottom", pady=10)

        # State
        self.mode = "login"
        self.bind("<Return>", lambda e: self.submit())
        self.username.focus_set()

    # ---------- Fullscreen ----------
    def _toggle_fullscreen(self):
        self._fullscreen = not self._fullscreen
        self.attributes("-fullscreen", self._fullscreen)

    def _exit_fullscreen(self):
        if self._fullscreen:
            self._fullscreen = False
            self.attributes("-fullscreen", False)

    # ---------- Password toggle ----------
    def toggle_password(self):
        self.show_pw = not self.show_pw
        self.password.configure(show="" if self.show_pw else "•")
        self.toggle_btn.configure(text="🙈" if self.show_pw else "👁")

    # ---------- Mode switch ----------
    def toggle_mode(self):
        if self.mode == "login":
            self.mode = "register"
            self.title("Register")
            self.subtitle.configure(text="Create your account")
            self.main_btn.configure(text="Register")
            self.switch_label.configure(text="Already have an account?")
            self.switch_btn.configure(text="Sign in")
        else:
            self.mode = "login"
            self.title("Login")
            self.subtitle.configure(text="Welcome back")
            self.main_btn.configure(text="Login")
            self.switch_label.configure(text="Don't have an account?")
            self.switch_btn.configure(text="Create one")
        self.username.delete(0, "end")
        self.password.delete(0, "end")
        self.username.focus_set()

    def submit(self):
        if self.mode == "login":
            self.login()
        else:
            self.register()

    # ---------- Login ----------
    def login(self):
        username = self.username.get().strip()
        password = self.password.get()

        try:
            validate_username(username)
            validate_password(password)
        except ValueError as e:
            messagebox.showerror("Invalid input", str(e))
            return

        rows = execute(
            "SELECT id, password_hash, salt, role FROM users WHERE username=%s",
            (username,), fetch=True
        )
        if not rows or not verify_password(
            password, rows[0]["salt"], rows[0]["password_hash"]
        ):
            messagebox.showerror("Login failed", "Invalid username or password.")
            return

        messagebox.showinfo("Welcome", f"Welcome back, {username}!")
        self.destroy()
        self.on_success(username, rows[0]["role"])

    # ---------- Register ----------
    def register(self):
        username = self.username.get().strip()
        password = self.password.get()

        try:
            validate_username(username)
            validate_password(password)
        except ValueError as e:
            messagebox.showerror("Invalid input", str(e))
            return

        rows = execute("SELECT id FROM users WHERE username=%s",
                       (username,), fetch=True)
        if rows:
            messagebox.showerror("Registration failed", "Username already exists.")
            return

        salt = generate_salt()
        hash_ = hash_password(password, salt)
        execute(
            "INSERT INTO users (username, password_hash, salt, role) "
            "VALUES (%s,%s,%s,'user')",
            (username, hash_, salt)
        )
        messagebox.showinfo("Account created", "You can now log in.")
        self.toggle_mode()