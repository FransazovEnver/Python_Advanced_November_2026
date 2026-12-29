# expression = input()
#
# stack = []
#
# for index in range(len(expression)):
#     if expression[index] == "(":
#         stack.append(index)
#     elif expression[index] == ")":
#         start_index = stack.pop()
#         end_index = index + 1
#         print(expression[start_index:end_index])

expression = input()
stack = []

for i in range(len(expression)):
    if expression[i] == "(":
        stack.append(i)
    elif expression[i] == ")":
        start_index = stack.pop()
        print(expression[start_index:i + 1])
