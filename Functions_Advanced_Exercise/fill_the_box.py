def fill_the_box(height, length, width, *args):
    free_space =  height * length * width

    for cubes in args:
        if cubes == "Finish":
            break
        free_space -= cubes

    if free_space > 0:
        return f"There is free space in the box. You could put {free_space} more cubes."
    else:
        return f"No more free space! You have {abs(free_space)} more cubes."

print(fill_the_box(2, 8, 2, 2, 1, 7, 3, 1, 5, "Finish"))
print(fill_the_box(5, 5, 2, 40, 11, 7, 3, 1, 5, "Finish"))