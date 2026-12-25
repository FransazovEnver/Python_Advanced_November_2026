def sum_nums(*args):
    pos_nums = 0
    neg_nums = 0
    for num in args:
        if num > 0:
            pos_nums += num
        else:
            neg_nums += num
    return pos_nums, neg_nums

numbers = map(int, input().split())
positive_nums, negative_sum = sum_nums(*numbers)
print(negative_sum)
print(positive_nums)

if positive_nums > abs(negative_sum):
    print("The positives are stronger than the negatives")
else:
    print("The negatives are stronger than the positives")