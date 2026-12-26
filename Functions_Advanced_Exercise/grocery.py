def grocery_store(**kwargs):
    sorted_products = sorted(
        kwargs.items(),
        key=lambda item:(-item[1], -len(item[0]), item[0])
    )
    result = []
    for product_name, quantity in sorted_products:
        result.append(f"{product_name}: {quantity}")

    return "\n".join(result)

print(grocery_store(
    bread=5,
    pasta=12,
    eggs=12,
))
