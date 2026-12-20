## Dictionary Operations in Python: Merging Two Dictionaries

## 🎯 Aim
To write a Python program that merges **two dictionaries** and combines their key-value pairs.

## 🧠 Algorithm
1. Define two dictionaries `dict1` and `dict2` with some key-value pairs.
2. Define a function `merge()` that merges the two dictionaries using the `**` unpacking operator.
   - The merged result will combine keys from both dictionaries. If a key exists in both, the value from `dict2` will overwrite that from `dict1`.
3. Call the `merge()` function and print the merged dictionary.

## 🧾 Program

File: [`Question-2.py`](Question-2.py)

```python
# Module 4 - Question 2: Merging Two Dictionaries

dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'b': 20, 'd': 4, 'e': 5}

def merge(d1, d2):
    return {**d1, **d2}

merged = merge(dict1, dict2)

print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)
print("Merged Dictionary:", merged)
```

## Output

```text
Dictionary 1: {'a': 1, 'b': 2, 'c': 3}
Dictionary 2: {'b': 20, 'd': 4, 'e': 5}
Merged Dictionary: {'a': 1, 'b': 20, 'c': 3, 'd': 4, 'e': 5}
```

![Question-2 Output](screenshots/Question-2.png)

## Result

Thus, the Python program to merge two dictionaries using unpacking was executed successfully and the output was verified.
