from collections import deque

quantity_of_food = int(input())
numbers = deque(map(int, input().split()))

print(max(numbers))

for _ in range(len(numbers)):
    current_order = numbers[0]
    if current_order > quantity_of_food:
        break
    quantity_of_food -= numbers.popleft()

if numbers:
    print("Orders left:", *numbers)
else:
    print("Orders complete")
