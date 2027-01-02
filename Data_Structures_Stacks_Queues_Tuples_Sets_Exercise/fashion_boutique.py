clothes_box_stack = list(map(int, input().split()))
rack_capacity = int(input())
element_sum = 0
racks = 0

while clothes_box_stack:
    element = clothes_box_stack.pop()
    element_sum += element

    if element_sum == rack_capacity:
        racks += 1
        element_sum = 0
    elif element_sum > rack_capacity:
        clothes_box_stack.append(element)
        racks += 1
        element_sum = 0

    if not clothes_box_stack and element_sum > 0:
        racks +=  1

print(racks)