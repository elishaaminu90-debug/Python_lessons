#Word Counter
#Read a text file
#Count how many times each word appears
#Print top 5 most frequent words
from collections import Counter

def word_counter(filename):
    try:
        with open('sample.txt', "r") as f:
            text = f.read().lower()  # Read file + make lowercase

        # Remove punctuation
        for p in ",.!?;:-()\"'":
            text = text.replace(p, " ")

        words = text.split()  # Split into individual words

        count = Counter(words)  # Count frequency of each word

        # Get top 5 most common words
        top_5 = count.most_common(5)

        return top_5

    except FileNotFoundError:
        return "File not found. Make sure the filename is correct."
    

# 👉 Test the function
filename = "sample.txt"  # Put your text file name here
result = word_counter(filename)
print(result)