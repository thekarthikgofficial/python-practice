def count_vowels(word):
    count = 0
    vowels = "aeiouAEIOU"
    for ch in word:
        if ch in vowels:
            count = count + 1
    return count


n = input("Enter a word: ")
print("The vowels in the word:", count_vowels(n))
