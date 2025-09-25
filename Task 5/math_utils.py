def divide(a: int, b: int) -> float:
    """
    Ділить два числа.
    :param a: чисельник
    :param b: знаменник
    :return: результат ділення
    :raises ZeroDivisionError: якщо знаменник дорівнює нулю
    """
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b
