words = ["pear", "banana", "fig", "apple", "kiwi", "plum"]
itog = sorted(words, key=lambda word: (len(word), word))
print(itog)