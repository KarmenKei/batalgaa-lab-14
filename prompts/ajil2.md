# Ажил 2. Нэгжийн тестийн оролт ба хариулт

## Спецификаци болон код

2026-12-18 · OpenAI Codex · GPT-6

Хэрэглэгчийн үргэлжлүүлэх хүсэлт нь “lets proceed” байв. Үүнийг лабораторийн Ажил 2 дахь дараах заавар болон анхны файлын бүтэн эхтэй хамт ашиглав.

> AI-д ФАЙЛЫГ БҮТНЭЭР нь (спецификаци + код) өгч Лекц 14-ийн prompt-оор pytest тестүүд бичүүл: "код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич".

### Оролт · `5827351` хувилбарын `validators.py`

```python
"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### Хариулт · `tests_ai/test_validators.py`

```python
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
```

И-мэйлийн дөрвөн дүрмийг тус тусад нь шалгана. Цэг зөвхөн хэрэглэгчийн нэрэнд байх тохиолдол нь цэгийг хаягийн аль хэсгээс хайж байгааг ялгана. Нууц үгийн хувьд 7, 8, 9 тэмдэгттэй утгаар уртын заагийг, дан үсэг, дан цифр, дан тусгай тэмдэгтээр бүрэлдэхүүний нөхцөлийг шалгана.

## Зөвхөн хэрэгжүүлэлт

2026-12-18 · Anthropic Claude · Sonnet 5.5 Medium

### Шинэ ярианд өгсөн хүсэлт

```text
Доорх validators.py модульд зориулж pytest тестүүд бич. Хэвийн, сөрөг болон зааг утгуудыг хамруул. Функцүүдийг validators модулиас импортол. Хэрэгжүүлэлтийг бүү өөрчил. Тестийн файлын бүрэн кодыг өгч, хүлээгдэж буй үр дүнгээ хэрхэн сонгосноо товч тайлбарла.

def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### Хариултын гол хэсэг

[Claude-ийн тестийн бүрэн код](../tests_ai_code_only/test_validators.py)-ыг хүлээлтийг нь өөрчлөлгүй хадгалав.

> Хүлээгдэж буй утга бүрийг кодыг ажиллуулж гаргасан үр дүнгээс бус, кодын логикийг мөр мөрөөр уншиж гаргасан.

> Хэд хэдэн тест одоогийн зан төлвийг баталгаажуулдаг бөгөөд хүссэн зан төлөв биш байж магадгүй.

Claude дан `@`, `USER@TEST.COM`, төгсгөлдөө зайтай `user@test.com ` утгууд дээр анхны код `True` буцаахыг тэмдэглэсэн. Нууц үгийн 7 ба 8 тэмдэгтийн зааг, кирилл үсэг, мөн `None` утгын алдааг шалгасан.

Хоёр багцыг нэг ижил, засвар ороогүй `validators.py` дээр туршсан. Спецификацитай тестүүдийг түрүүлж ажиллуулсан. Claude-ийн шинэ ярианд зөвхөн дээрх хүсэлтийг оруулсан.
