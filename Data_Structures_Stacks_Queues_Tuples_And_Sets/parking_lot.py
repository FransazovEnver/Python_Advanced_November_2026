number = int(input())
parking = set()

for _ in range(number):
    direction, num = input().split(", ")
    if direction == "IN":
        parking.add(num)
    elif direction == "OUT":
        parking.remove(num)

if len(parking) == 0:
    print("Parking Lot is Empty")
else:
    for car in parking:
        print(car)
