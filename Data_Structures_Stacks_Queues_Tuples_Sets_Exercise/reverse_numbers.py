stack = list(map(int, input().split()))

#for _ in range(len(stack)):

#    print(stack.pop(), end=' ')

#second solution

reversed_stack = []

for _ in range(len(stack)):
    number = stack.pop()
    reversed_stack.append(number)
print(*reversed_stack)