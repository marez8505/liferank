"""Regression tests for debug-mode configuration."""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app, main, should_enable_debug


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("1", True),
        ("true", True),
        ("TRUE", True),
        ("yes", True),
        ("on", True),
        ("0", False),
        ("false", False),
        ("no", False),
        ("off", False),
        ("", False),
    ],
)
def test_should_enable_debug(monkeypatch, value, expected):
    monkeypatch.setenv("FLASK_DEBUG", value)
    assert should_enable_debug() is expected


def test_should_enable_debug_defaults_off(monkeypatch):
    monkeypatch.delenv("FLASK_DEBUG", raising=False)
    assert should_enable_debug() is False


def test_main_passes_debug_flag_when_enabled(monkeypatch):
    captured = {}
    monkeypatch.setattr(app, "run", lambda **kwargs: captured.update(kwargs))
    monkeypatch.setenv("FLASK_DEBUG", "1")
    main()
    assert captured["debug"] is True


def test_main_defaults_debug_off(monkeypatch):
    captured = {}
    monkeypatch.setattr(app, "run", lambda **kwargs: captured.update(kwargs))
    monkeypatch.delenv("FLASK_DEBUG", raising=False)
    main()
    assert captured["debug"] is False