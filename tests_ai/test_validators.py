"""Хүлээгдэж буй үр дүнг validators.py-ийн тайлбараас авсан."""

import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    "email, expected",
    [
        pytest.param("a@b.co", True, id="valid"),
        pytest.param("a.b@dept.example.org", True, id="subdomain"),
        pytest.param("", False, id="empty"),
        pytest.param("a.b", False, id="missing-at"),
        pytest.param("a@b@c.co", False, id="multiple-at"),
        pytest.param("first.last@localhost", False, id="dot-only-before-at"),
        pytest.param("a@", False, id="empty-domain"),
        pytest.param("@b.co", False, id="empty-local"),
        pytest.param("a@test.com", False, id="blocked-domain"),
        pytest.param("a@mytest.com", True, id="similar-domain"),
        pytest.param("a@sub.test.com", True, id="distinct-subdomain"),
        # Домэйны хоригийг том, жижиг үсгээс үл хамааруулж хэрэглэнэ.
        pytest.param("A@TEST.COM", False, id="blocked-uppercase"),
        # Дүрэм 2 нь цэгийн байрлал болон өмнөх хэсгийн уртыг заагаагүй.
        pytest.param("a@.com", True, id="literal-dot-rule"),
    ],
)
def test_email(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize(
    "pw, expected",
    [
        pytest.param("", "weak", id="empty"),
        pytest.param("abcdef1", "weak", id="mixed-length-7"),
        pytest.param("abcdefg1", "strong", id="mixed-length-8"),
        pytest.param("1abcdefgh", "strong", id="mixed-length-9"),
        pytest.param("abcdefgh", "medium", id="letters-only"),
        pytest.param("12345678", "medium", id="digits-only"),
        pytest.param("!?#$%&*+", "medium", id="symbols-only"),
        pytest.param("a!?#$%&1", "strong", id="letters-digits-symbols"),
        pytest.param("Нууцүг12", "strong", id="cyrillic-letters"),
    ],
)
def test_password_strength(pw, expected):
    assert password_strength(pw) == expected
