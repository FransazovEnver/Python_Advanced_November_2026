number = int(input())

nums = []

for i in range(number):
    data = [int(el) for el in input().split(", ")]
    nums.extend(data)
print(nums)