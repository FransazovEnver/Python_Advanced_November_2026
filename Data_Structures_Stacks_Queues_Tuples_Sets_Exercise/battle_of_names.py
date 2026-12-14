number = int(input())

odd_numbers = set()
even_numbers = set()

for row_number in range(1, number + 1):
    name = input()
    ascii_sum = 0
    for character in name:
        ascii_sum += ord(character)

    number = ascii_sum // row_number
    if number % 2 == 0:
        even_numbers.add(number)
    else:
        odd_numbers.add(number)
odd_sum = sum(odd_numbers)
even_sum = sum(even_numbers)

if odd_sum == even_sum:
    result = odd_numbers.union(even_numbers)
elif odd_sum > even_sum:
    result = odd_numbers - even_numbers
else:
    result = odd_numbers.symmetric_difference(even_numbers)
print(", ".join(map(str, result)))