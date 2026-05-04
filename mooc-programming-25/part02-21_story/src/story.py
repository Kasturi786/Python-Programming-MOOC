# Write your solution here
scentence = ''
pre_word = ''
while True:
    word = input("Please type in a word: ")
    if word == "end":
        break
    if pre_word == word:
        break
    pre_word = word
    scentence += " " + word

print(scentence)


