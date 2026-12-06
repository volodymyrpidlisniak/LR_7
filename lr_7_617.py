def is_empty(sequence):
    # Перевірка, чи порожня передана послідовність/колекція
    return len(sequence) == 0


# 1. Формування списку з елементів, введених через пропуск (порожній ввід -> [])
list_text = input("Введіть елементи списку через пропуск (або залиште порожнім): ")
if list_text == "":
    user_list = []
else:
    user_list = list_text.split()

# 2. Формування кортежу з елементів, введених через пропуск (порожній ввід -> ())
tuple_text = input("Введіть елементи кортежу через пропуск (або залиште порожнім): ")
if tuple_text == "":
    user_tuple = ()
else:
    user_tuple = tuple(tuple_text.split())

# 3. Формування словника у форматі ключ:значення через кому (порожній ввід -> {})
dict_text = input("Введіть пари ключ:значення через кому (напр. a:1, b:2 або залиште порожнім): ")
user_dict = {}
if dict_text != "":
    pairs = dict_text.split(",")
    for pair in pairs:
        key, value = pair.split(":", 1)
        user_dict[key.strip()] = value.strip()

# Перевірка кожної колекції та вивід True або False
print(is_empty(user_list))
print(is_empty(user_tuple))
print(is_empty(user_dict))