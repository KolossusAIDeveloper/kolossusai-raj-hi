import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_requirements_file_exists():
    req_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "requirements.txt")
    assert os.path.exists(req_path)


def test_app_file_exists():
    app_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "app.py")
    assert os.path.exists(app_path)


def test_app_file_contains_streamlit():
    app_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "app.py")
    with open(app_path) as f:
        content = f.read()
    assert "import streamlit" in content


def test_app_has_theme_toggle():
    app_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "app.py")
    with open(app_path) as f:
        content = f.read()
    assert "theme" in content
    assert "localStorage" in content


def test_app_has_dark_and_light_styles():
    app_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "app.py")
    with open(app_path) as f:
        content = f.read()
    assert "dark" in content
    assert "light" in content
