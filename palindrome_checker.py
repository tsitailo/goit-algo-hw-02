from collections import deque

def is_palindrome(input_string):
    """
    Перевіряє, чи є рядок паліндромом, використовуючи deque.
    Ігнорує регістр та пробіли.
    """
    # Ініціалізація двосторонньої черги
    char_deque = deque()

    # 1. Додавання символів у чергу
    for char in input_string:
        # Перевіряємо, чи є символ буквою або цифрою (це автоматично ігнорує пробіли та знаки пунктуації)
        if char.isalnum():
            char_deque.append(char.lower())

    # 2. Порівняння символів з обох кінців
    # Цикл продовжується, доки в черзі більше 1 елемента.
    # Якщо залишиться 0 (парна довжина) або 1 (непарна довжина) символ, рядок є паліндромом.
    while len(char_deque) > 1:
        left_char = char_deque.popleft()  # Видаляємо з лівого краю
        right_char = char_deque.pop()     # Видаляємо з правого краю

        if left_char != right_char:
            return False # Символи не співпали, це не паліндром

    return True # Успішне завершення циклу означає, що це паліндром

# Приклади використання (для перевірки)
if __name__ == "__main__":
    test_strings = [
        "A man a plan a canal Panama", # True (класичний паліндром з пробілами)
        "No lemon no melon",           # True
        "Hello World",                 # False
        "Madam",                       # True (різний регістр)
        "12321",                       # True (числа)
        "ab"                           # False
    ]

    for text in test_strings:
        result = is_palindrome(text)
        status = "✅ Паліндром" if result else "❌ Не паліндром"
        print(f"'{text}' -> {status}")