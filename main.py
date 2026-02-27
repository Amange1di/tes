name = "Aman"
age = 20
lesson = 15

print(f"Привет, {name}! Тебе {age} лет, и ты прошёл {lesson} уроков.")


number = int(input("Введите число: "))

if number > 0:
    print("Положительное число")
elif number < 0:
    print("Отрицательное число")
else:
    print("Ноль")

if number % 2 == 0:
    print("Чётное")
else:
    print("Нечётное")


numbers = [10, 5, 8, 12, 3, 7]

print("Первый элемент:", numbers[0])
print("Последний элемент:", numbers[-1])
print("Первые три числа:", numbers[:3])
print("Сума чисел:", sum(numbers))
print("Максимальное число:", max(numbers))
print("Минимальное число:", min(numbers))