from collections import deque

quantity_of_food = int(input())
orders = deque(map(int, input().split()))

print(max(orders))

for _ in range(len(orders)):
    current_order = orders[0]
    if current_order > quantity_of_food:
        break
    quantity_of_food -= orders.popleft()

if orders:
    print('Orders left:', *orders)
else:
    print('Orders complete')