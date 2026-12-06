box_of_clothes = list(map(int, input().split()))
capacity_of_rack = int(input())

number_of_racks = 0
used_capacity = 0

for _ in range(len(box_of_clothes)):
    clothing_value = box_of_clothes.pop()
    if number_of_racks == 0 or used_capacity == capacity_of_rack or used_capacity + clothing_value > capacity_of_rack:
        number_of_racks += 1
        used_capacity = 0

    used_capacity += clothing_value
print(number_of_racks)