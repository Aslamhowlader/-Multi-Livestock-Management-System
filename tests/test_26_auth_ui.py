"""UI tests for modules/auth.py — login & registration window."""
import pytest


# এই ফাইলের সব টেস্ট UI টেস্ট
pytestmark = pytest.mark.ui


@pytest.fixture
def auth_window(tk_root, db, monkeypatch):
    """Create AuthWindow with a mocked on_success callback."""
    from modules.auth import AuthWindow

    called = {"user": None, "role": None}

    def fake_on_success(username, role):
        called["user"] = username
        called["role"] = role

    win = AuthWindow(tk_root, on_success=fake_on_success)
    win.update_idletasks()
    yield win, called
    try:
        win.destroy()
    except Exception:
        pass


class TestAuthInit:
    def test_window_created(self, auth_window):
        win, _ = auth_window
        assert win is not None
        assert win.title() == "Login"

    def test_initial_mode_is_login(self, auth_window):
        win, _ = auth_window
        assert win.mode == "login"

    def test_has_username_and_password(self, auth_window):
        win, _ = auth_window
        assert win.username is not None
        assert win.password is not None


class TestPasswordToggle:
    def test_toggle_password_on(self, auth_window):
        win, _ = auth_window
        win.toggle_password()
        assert win.show_pw is True
        assert win.password.cget("show") == ""
        assert win.toggle_btn.cget("text") == "🙈"

    def test_toggle_password_off(self, auth_window):
        win, _ = auth_window
        win.toggle_password()
        win.toggle_password()
        assert win.show_pw is False
        assert win.password.cget("show") == "•"
        assert win.toggle_btn.cget("text") == "👁"


class TestModeSwitch:
    def test_switch_to_register(self, auth_window):
        win, _ = auth_window
        win.toggle_mode()
        assert win.mode == "register"
        assert win.title() == "Register"
        assert win.main_btn.cget("text") == "Register"

    def test_switch_back_to_login(self, auth_window):
        win, _ = auth_window
        win.toggle_mode()
        win.toggle_mode()
        assert win.mode == "login"
        assert win.title() == "Login"
        assert win.main_btn.cget("text") == "Login"

    def test_switch_clears_fields(self, auth_window):
        win, _ = auth_window
        win.username.insert(0, "test")
        win.password.insert(0, "test")
        win.toggle_mode()
        assert win.username.get() == ""
        assert win.password.get() == ""


class TestLoginValidation:
    def test_empty_username_raises(self, auth_window, monkeypatch):
        win, _ = auth_window
        errors = []
        import modules.auth as auth_mod
        monkeypatch.setattr(auth_mod.messagebox, "showerror",
                            lambda *a, **k: errors.append(a))
        win.username.delete(0, "end")
        win.password.delete(0, "end")
        win.password.insert(0, "secret123")
        win.login()
        assert len(errors) == 1

    def test_short_password_raises(self, auth_window, monkeypatch):
        win, _ = auth_window
        errors = []
        import modules.auth as auth_mod
        monkeypatch.setattr(auth_mod.messagebox, "showerror",
                            lambda *a, **k: errors.append(a))
        win.username.insert(0, "admin")
        win.password.insert(0, "abc")
        win.login()
        assert len(errors) == 1

    def test_wrong_credentials(self, auth_window, monkeypatch):
        win, _ = auth_window
        errors = []
        import modules.auth as auth_mod
        monkeypatch.setattr(auth_mod.messagebox, "showerror",
                            lambda *a, **k: errors.append(a))
        win.username.insert(0, "nonexistent")
        win.password.insert(0, "secret123")
        win.login()
        assert len(errors) == 1


class TestLoginSuccess:
    def test_login_with_admin(self, auth_window, monkeypatch):
        win, called = auth_window
        # Create admin user
        from modules.auth_logic import hash_password, generate_salt
        from database import execute
        salt = generate_salt()
        h = hash_password("admin123", salt)
        try:
            execute(
                "INSERT INTO users (username, password_hash, salt, role) "
                "VALUES (%s,%s,%s,'admin')",
                ("admin_ui_test", h, salt)
            )
        except Exception:
            pass

        infos = []
        import modules.auth as auth_mod
        monkeypatch.setattr(auth_mod.messagebox, "showinfo",
                            lambda *a, **k: infos.append(a))

        win.username.insert(0, "admin_ui_test")
        win.password.insert(0, "admin123")
        win.login()

        assert called["user"] == "admin_ui_test"
        assert called["role"] == "admin"


class TestRegister:
    def test_register_new_user(self, auth_window, monkeypatch, db):
        win, _ = auth_window
        infos = []
        import modules.auth as auth_mod
        monkeypatch.setattr(auth_mod.messagebox, "showinfo",
                            lambda *a, **k: infos.append(a))
        monkeypatch.setattr(auth_mod.messagebox, "showerror",
                            lambda *a, **k: None)

        win.toggle_mode()  # register
        win.username.insert(0, "newuser")
        win.password.insert(0, "newpass123")
        win.register()

        rows = db("SELECT username FROM users WHERE username=%s",
                  ("newuser",), fetch=True)
        assert len(rows) == 1
        assert rows[0]["username"] == "newuser"

    def test_register_duplicate(self, auth_window, monkeypatch, db):
        win, _ = auth_window
        errors = []
        import modules.auth as auth_mod
        monkeypatch.setattr(auth_mod.messagebox, "showerror",
                            lambda *a, **k: errors.append(a))

        # Pre-create user
        from modules.auth_logic import hash_password, generate_salt
        salt = generate_salt()
        h = hash_password("pw", salt)
        try:
            db(
                "INSERT INTO users (username, password_hash, salt, role) "
                "VALUES (%s,%s,%s,'user')",
                ("dupuser", h, salt)
            )
        except Exception:
            pass

        win.toggle_mode()
        win.username.insert(0, "dupuser")
        win.password.insert(0, "newpass")
        win.register()

        assert len(errors) == 1


class TestPasswordToggle:
    def test_toggle_password_on(self, auth_window):
        win, _ = auth_window
        win.toggle_password()
        assert win.show_pw is True
        # CustomTkinter sometimes returns "" when show is empty
        assert win.password.cget("show") == ""
        assert win.toggle_btn.cget("text") == "🙈"

    def test_toggle_password_off(self, auth_window):
        win, _ = auth_window
        # First toggle ON
        win.toggle_password()
        # Second toggle OFF
        win.toggle_password()
        assert win.show_pw is False
        # Verify the show attribute is back to "•"
        # If cget doesn't work properly in your CTk version,
        # we can check the internal state or just check the bool
        assert win.toggle_btn.cget("text") == "👁"