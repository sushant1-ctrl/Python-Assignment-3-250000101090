sentence = input("Enter a sentence: ")
old_word = input("Enter word to replace: ")
new_word = input("Enter new word: ")

result = sentence.replace(old_word, new_word)

print("Original:", sentence)
print("Modified:", result)
