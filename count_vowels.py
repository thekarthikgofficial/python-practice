def count_vowels(word):
    count=0
    vowels="aeiouAEIOU"
    for ch in word:
        if ch in vowels:
            count=count+1
    return count
n = input("Enter the Character:")
print("The vowels in Ch:",count_vowels(n))

