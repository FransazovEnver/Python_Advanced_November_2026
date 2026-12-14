text = input()
unique_symbol = sorted(set(text))
for char in unique_symbol:
    print(f"{char}: {text.count(char)} time/s")