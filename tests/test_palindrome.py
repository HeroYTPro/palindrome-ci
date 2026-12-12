
import pytest

from palindrome import is_palindrome


def test_palindrome_radar():
    assert is_palindrome("radar") is True


def test_palindrome_case_insensitive():
    assert is_palindrome("Level") is True


def test_palindrome_with_spaces():
    assert is_palindrome("А роза упала на лапу Азора") is True


def test_palindrome_empty_string():
    assert is_palindrome("") is True


def test_palindrome_single_character():
    assert is_palindrome("a") is True


def test_not_palindrome():
    assert is_palindrome("hello") is False


def test_palindrome_with_punctuation():
    assert is_palindrome("A man, a plan, a canal: Panama!") is True


def test_invalid_input():
    with pytest.raises(TypeError):
        is_palindrome(123)
