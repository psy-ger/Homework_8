import pytest
from age_verifier import AgeVerifier


@pytest.mark.parametrize("age,expected", [
    (17, False),
    (18, True),
    (25, True),
    (0, False),
    (120, True),
])
def test_is_adult(age, expected):
    assert AgeVerifier.is_adult(age) == expected


@pytest.mark.skip(reason="Некоректне значення віку")
def test_is_adult_negative_age():
    age = -1
    assert not AgeVerifier.is_adult(age)


@pytest.mark.skipif(True, reason="Неправильне значення віку")
def test_is_adult_too_high():
    age = 121
    assert not AgeVerifier.is_adult(age)
