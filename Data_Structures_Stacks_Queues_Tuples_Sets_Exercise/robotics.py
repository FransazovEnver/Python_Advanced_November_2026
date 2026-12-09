from datetime import datetime, timedelta
from collections import deque


robots_name = input().split(";")
robots_dict = {}

for robot in robots_name:
    current_robot = robot.split("-")
    robot_id, process_time = current_robot[0], int(current_robot[1])
    robots_dict[robot_id] = [process_time, 0]

starting_time = datetime.strptime(input(), "%H:%M:%S")

products = deque()

while True:
    current_product = input()
    if current_product == "End":
        break
    products.append(current_product)

while products:
    starting_time += timedelta(seconds=1)
    product = products.popleft()

    free_robots = deque()
    for name, current_list in robots_dict.items():
        if current_list[1] != 0:
            robots_dict[name][1] -= 1
        if current_list[1] == 0:
            free_robots.append(name)

    if not free_robots:
        products.append(product)
        continue

    first_free_robots = free_robots.popleft()
    robots_dict[first_free_robots][1] = robots_dict[first_free_robots][0]

    print(f"{first_free_robots} - {product} [{starting_time.strftime('%H:%M:%S')}]")

