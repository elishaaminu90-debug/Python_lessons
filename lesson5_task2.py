#You are given an unsorted list of integers, like this:

nums = [100, 4, 200, 1, 3, 2]
#Task:
#Write a function that returns the length of the longest consecutive

def longest_consecutive(nums):
    num_set = set(nums)
    longest = 0

    for num in num_set:
        if num - 1 not in num_set:  # Start of a sequence
            length = 1
            while num + length in num_set:
                length += 1
            longest = max(longest, length)

    return longest
# ✅ Call the function and print the result
result = longest_consecutive(nums)
print(result)