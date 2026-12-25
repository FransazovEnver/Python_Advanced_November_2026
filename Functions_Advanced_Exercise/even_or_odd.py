def even_odd(*args):
    even = []
    odd = []
    command = args[-1]

    for numbers in args[:-1]:
        if numbers % 2 == 0:
            even.append(numbers)
        else:
            odd.append(numbers)

    if command == 'even':
        return even
    elif command == "odd":
        return odd
    return []

# solution with filter()
def even_odd(*args):
    command = args[-1]
    if command == "even":
        return list(filter(lambda x: x % 2 == 0, args[:-1]))
    return list(filter(lambda x: x % 2 != 0, args[:-1]))




print(even_odd(1, 2, 3, 4, 5, 6, "even"))
print(even_odd(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "odd"))


