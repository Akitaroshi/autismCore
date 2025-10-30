def find_max(numbers):
    if not numbers:
        return None
    return max(numbers)

def filter_even(numbers):
    return [x for x in numbers if x % 2 == 0]

def is_palindrome(word):
    return word == word[::-1]

def count_vowels(text):
    vowels = "аеёиоуыэюя"
    text = text.lower()
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

def merge_lists_unique(list1, list2):
    return list(set(list1) | set(list2))

numbers_input = input("Введите числа (через запятую): \n")
numbers = list(map(int, numbers_input.split(',')))

max_number = find_max(numbers)
print(f"Максимальное число: {max_number}")

even_numbers = filter_even(numbers)
print(f"Четные числа: {even_numbers}")

word_input = input("Введите слово: \n")
is_pal = is_palindrome(word_input)
print(f"Слово '{word_input}' палиндром: {is_pal}")

text_input = input("Введите текст: \n")
vowel_count = count_vowels(text_input)
print(f"Количество гласных: {vowel_count}")

list1_input = input("Введите список 1 (через запятую): \n")
list1 = list(map(int, list1_input.split(',')))
list2_input = input("Введите список 2 (через запятую): \n")
list2 = list(map(int, list2_input.split(',')))

unique_merged_list = merge_lists_unique(list1, list2)
print(f"Уникальный объединенный список: {unique_merged_list}")
