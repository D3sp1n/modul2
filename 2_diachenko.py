GREEN = "\033[32m"
RED = "\033[31m"
BLUE = "\033[34m"
YELLOW = "\033[33m"
RESET = "\033[0m"

array = [2, 9, 12, 13, 15, 12, 2, 0, 6, 6, 3, 2]

print(BLUE + "Масив 12 елементів:" + RESET)
print(*array)

number = int(input(YELLOW + "Введіть індекс елемента масиву: " + RESET))

if number < 0 or number >= len(array):
    print(RED + "Помилка: номер елемента виходить за межі масиву" + RESET)
else:
    new_array = array[:number + 1]

    print(BLUE + f"Масив {len(new_array)} елементів:" + RESET)
    print(*new_array)

    is_sorted = True

    for i in range(len(new_array) - 1):
        if new_array[i] > new_array[i + 1]:
            is_sorted = False
            break

    if is_sorted:
        print(GREEN + "впорядковано за зростанням" + RESET)
    else:
        print(RED + "НЕ впорядковано за зростанням" + RESET)