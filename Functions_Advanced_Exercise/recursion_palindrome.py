def palindrome(word, index):

    if index >= len(word) // 2:
        return f"{word} is a palindrome"

    opposite_index = len(word) - 1 - index
    if word[index] != word[opposite_index]:
        return f"{word} is not a palindrome"

    return palindrome(word, index + 1)

print(palindrome("abcba", 0))
print(palindrome("peter", 0))