def even_odd_filter(**kwargs):
    filtered_numbers = {}

    for command, numbers in kwargs.items():
        expected = 0 if command == "even" else 1

        matching_numbers = []
        for number in numbers:
            if number % 2 == expected:
                matching_numbers.append(number)
        filtered_numbers[command] = matching_numbers

    sorted_items = sorted(
        filtered_numbers.items(),
        key=lambda  item: -len(item[1]),
    )

    return dict(sorted_items)

print(even_odd_filter(
    odd=[1, 2, 3, 4, 10, 5],
    even=[3, 4, 5, 7, 10, 2, 5, 5, 2],
))

print(even_odd_filter(
    odd=[2, 2, 30, 44, 10, 5],
))
