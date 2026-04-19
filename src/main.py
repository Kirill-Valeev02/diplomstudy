from data_utils import find_by_name, filter_by_value, count_items
students = [
    {"name": "Кирилл", "city": "Казань", "age": 20},
    {"name": "Виктор", "city": "Краснодар", "age": 30},
    {"name": "Влада", "city": "Самара", "age": 23},
    {"name": "Кирилл", "city": "Нижнекамск", "age": 24}
]
print(find_by_name(students, "Влада"))
print(filter_by_value(students, "city", "Нижнекамск"))
print(count_items(students))