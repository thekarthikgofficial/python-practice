sentence = input("Enter the sentence: ")
words = sentence.lower().split()
counts = {}
for w in words:
    if w in counts:
        counts[w] += 1
    else:
        counts[w] = 1
print(counts)
