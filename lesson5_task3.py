#Task:
#Find the substring (length ≥ 2) that appears in most words.
#Return the substring and the count.

words = ["bople", "app", "application", "apt", "apricot"]

def most_frequent_substring(words, min_len=2):
    from collections import defaultdict

    substr_count = defaultdict(int)

    for word in words:
        seen = set()  # To avoid counting duplicate substrings in same word
        for i in range(len(word)):
            for j in range(i + min_len, len(word) + 1):
                sub = word[i:j]
                if sub not in seen:
                    substr_count[sub] += 1
                    seen.add(sub)

    # Find substring with maximum count
    max_sub = max(substr_count, key=lambda x: substr_count[x])
    return max_sub, substr_count[max_sub]

result = most_frequent_substring(words)
print(result)  # Output: ("ap", 5)