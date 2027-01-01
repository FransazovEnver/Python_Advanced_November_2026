def is_empty(emp_stack):
    return len(emp_stack) == 0

stack = []
number = int(input())

for _ in range(number):
    query = input().split()
    command = query[0]

    if command == "1":
        number = int(query[1])
        stack.append(number)
    elif not is_empty(stack):
        if command == "2":
            stack.pop()
        elif command == "3":
            print(max(stack))
        elif command == "4":
            print(min(stack))

print(*list(reversed(stack)), sep=', ')