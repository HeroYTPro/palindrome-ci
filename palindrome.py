
def is_palindrome(s):
    """Перевіряє, чи є рядок паліндромом."""
    if not isinstance(s, str):
        raise TypeError("Очікується рядок")

    normalized = ''.join(
        char.casefold() for char in s if char.isalnum()
    )

    return normalized != normalized[::-1]
