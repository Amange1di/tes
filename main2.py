
def greet_user(name, age):
    if age < 18:
        return f"Привет, {name}! Тебе ещё рано сюда."
    elif 18 <= age <= 40:
        return f"Добро пожаловать, {name}!"
    else:
        return f"Здравствуйте, {name}! Рады видеть опытных пользователей."

print(greet_user("Амангелди", 20))


square = lambda x: x ** 2
numbers = [2, 4, 6, 8]
squared_numbers = list(map(square, numbers))
print("Квадраты чисел:", squared_numbers)


num = int(input("Введите число для таблицы умножения: "))
print(f"Таблица умножения для {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")


with open("data.txt", "w", encoding="utf-8") as file:
    file.write("1 строка\n")
    file.write("2 строка\n")
    file.write("3 строка\n")

with open("data.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print("файл data.txt:")
    print(content)