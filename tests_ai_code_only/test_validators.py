# test_validators.py
import pytest

from validators import is_valid_email, password_strength


# ---------------------------------------------------------------
# is_valid_email
# ---------------------------------------------------------------

@pytest.mark.parametrize("email", [
    "user@example.com",
    "first.last@company.org",
    "user+tag@gmail.com",
    "user@sub.test.com",       # "@test.com"-ээр төгсөхгүй (@sub.test.com)
    "user@mytest.com",         # "@" шууд өмнө нь "my" байгаа тул хориглогдохгүй
    "user@test.com.mn",        # "@test.com"-оор төгсөхгүй
])
def test_email_valid(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize("email", [
    "userexample.com",         # "@" байхгүй
    "plainstring",
    "",                        # хоосон мөр
    "user@test.com",           # хориглосон домэйн
    "another.user@test.com",
])
def test_email_invalid(email):
    assert is_valid_email(email) is False


# ---- Зааг утгууд ----

def test_email_only_at_sign_is_accepted_by_current_implementation():
    # Одоогийн хэрэгжүүлэлт зөвхөн "@" байгаа эсэхийг шалгадаг тул "@" нь True.
    assert is_valid_email("@") is True


def test_email_bare_blocked_domain_is_rejected():
    # Хэрэглэгчийн нэргүй ч "@test.com"-оор төгссөн тул False.
    assert is_valid_email("@test.com") is False


def test_email_blocked_domain_check_is_case_sensitive():
    # Одоогийн зан төлөв: том жижиг үсгийг ялгадаг тул True.
    assert is_valid_email("USER@TEST.COM") is True


def test_email_blocked_domain_with_trailing_space_is_not_rejected():
    assert is_valid_email("user@test.com ") is True


# ---- Сөрөг (буруу төрөл) ----

def test_email_none_raises_type_error():
    with pytest.raises(TypeError):
        is_valid_email(None)


# ---------------------------------------------------------------
# password_strength
# ---------------------------------------------------------------

@pytest.mark.parametrize("pw", [
    "abcdefg1",                # яг 8 тэмдэгт: үсэг + тоо
    "Passw0rd",
    "correcthorse9battery",
    "abcd 123",                # хоосон зайтай ч үсэг + тоо байна
    "пароль12",                # кирилл үсэг isalpha() = True
])
def test_password_strong(pw):
    assert password_strength(pw) == "strong"


@pytest.mark.parametrize("pw", [
    "abcdefgh",                # зөвхөн үсэг
    "ABCDEFGH",
    "12345678",                # зөвхөн тоо
    "!!!!!!!!",                # үсэг, тоо хоёул байхгүй
    "abc!@#$%",                # үсэг + тусгай тэмдэгт, тоогүй
    "1234!@#$",                # тоо + тусгай тэмдэгт, үсэггүй
])
def test_password_medium(pw):
    assert password_strength(pw) == "medium"


@pytest.mark.parametrize("pw", [
    "",                        # хоосон
    "a",
    "abc123",
    "abcdef1",                 # 7 тэмдэгт: үсэг + тоо байсан ч богино
    "1234567",
    "Ab1!Ab1",                 # 7 тэмдэгт: бүх төрөл байсан ч богино
])
def test_password_weak(pw):
    assert password_strength(pw) == "weak"


# ---- Уртын зааг ----

def test_password_length_boundary_7_vs_8():
    assert password_strength("abcdef1") == "weak"       # 7
    assert password_strength("abcdefg1") == "strong"    # 8
    assert password_strength("abcdefgh") == "medium"    # 8, тоогүй


def test_password_very_long_strong():
    assert password_strength("a1" * 500) == "strong"


# ---- Сөрөг (буруу төрөл) ----

def test_password_none_raises_type_error():
    with pytest.raises(TypeError):
        password_strength(None)
