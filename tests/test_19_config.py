"""Verify project config files."""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


class TestRequirements:
    def test_requirements_exists(self):
        assert os.path.exists(os.path.join(ROOT, "requirements.txt"))

    def test_requirements_core(self):
        with open(os.path.join(ROOT, "requirements.txt"), encoding="utf-8") as f:
            content = f.read()
        for pkg in ["customtkinter", "mysql-connector-python",
                    "matplotlib", "Pillow", "qrcode"]:
            assert pkg in content

    def test_requirements_dev_exists(self):
        assert os.path.exists(os.path.join(ROOT, "requirements-dev.txt"))


class TestPytestIni:
    def test_exists(self):
        assert os.path.exists(os.path.join(ROOT, "pytest.ini"))

    def test_has_testpaths(self):
        with open(os.path.join(ROOT, "pytest.ini"), encoding="utf-8") as f:
            content = f.read()
        assert "testpaths" in content
        assert "tests" in content


class TestGitignore:
    def test_exists(self):
        assert os.path.exists(os.path.join(ROOT, ".gitignore"))

    def test_covers_venv(self):
        with open(os.path.join(ROOT, ".gitignore"), encoding="utf-8") as f:
            content = f.read()
        for pat in [".venv", "__pycache__", ".env"]:
            assert pat in content, f"Missing pattern: {pat}"

    def test_covers_pyc(self):
        with open(os.path.join(ROOT, ".gitignore"), encoding="utf-8") as f:
            content = f.read()
        # Accept *.pyc or *.py[cod]
        assert ("*.pyc" in content) or ("*.py[cod]" in content)