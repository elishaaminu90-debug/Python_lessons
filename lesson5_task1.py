#You are given a nested dictionary like this:
data = {
    "a": 1,
    "b": {"c": 2, "d": {"e": 3}},
    "f": 4
}

#Task:
#Write a function that flattens it into a single dictionary with keys as paths:
def flatten_dict(d, parent_key='', sep='.'):
    items = {}
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.update(flatten_dict(v, new_key, sep=sep))
        else:
            items[new_key] = v
    return items

# ✅ Call the function and print the result
flat = flatten_dict(data)
print(flat)
# Output: {'a': 1, 'b.c': 2, 'b.d.e': 3, 'f': 4}