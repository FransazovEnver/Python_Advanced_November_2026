def math_operations(*args, **kwargs):
    calculates = {
        "a": lambda x, y: x + y,
        "s": lambda x, y: x - y,
        "d": lambda x, y: x / y if y != 0 else x,
        "m": lambda x, y: x * y
    }

    keys = list(calculates.keys())
    for i in range(len(args)):
        key = keys[i % 4]
        calculate = calculates[key]
        kwargs[key] = calculate(kwargs[key], args[i])

    result = sorted(kwargs.items(), key=lambda x: (-x[1], x[0]))
    return "\n".join([f"{k}: {v:.1f}" for k, v in result])


print(math_operations(2.1, 12.56, 0.0, -3.899, 6.0, -20.65, a=1, s=7, d=33, m=15))