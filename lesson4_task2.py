#rite a function that counts vowels in a word
def count_vowels(word):
    vowels = "aeiouAEIOU"
    count = 0
    for i in word:
        if i in vowels:
            count += 1
    return count

word = input("Enter a word: ")
print(f"The number of vowels in '{word}' is {count_vowels(word)}")