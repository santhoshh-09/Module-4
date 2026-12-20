# 🔤 Dictionary-Python Program to Sort a Dictionary by Keys and Values

This Python program demonstrates how to sort a dictionary:
- Alphabetically by keys
- Alphabetically by values

---

## 🎯 Aim

To write a Python program that sorts a dictionary's:
- Keys in alphabetical order
- Values in alphabetical order

---

## 🧠 Algorithm

1. **Start the program.**
2. **Define** a dictionary with key-value pairs.
3. **Sort by Keys**:
   - Use `sorted(dictionary.items())`
   - Convert the result to a dictionary using `dict()`
4. **Sort by Values**:
   - Use `sorted(dictionary.items(), key=lambda item: item[1])`
   - Convert the result to a dictionary using `dict()`
5. **Display** the original and sorted dictionaries.
6. **End the program.**

---

## 🧪Program

File: [`Question-3.py`](Question-3.py)

```python
# Module 4 - Question 3: Sort a Dictionary by Keys and Values

sample_dict = {
    'banana': 'yellow',
    'apple': 'red',
    'cherry': 'crimson',
    'date': 'brown',
    'elderberry': 'purple'
}

sorted_by_keys = dict(sorted(sample_dict.items()))
sorted_by_values = dict(sorted(sample_dict.items(), key=lambda item: item[1]))

print("Original Dictionary:", sample_dict)
print("Sorted by Keys:", sorted_by_keys)
print("Sorted by Values:", sorted_by_values)
```

## Sample Output

```text
Original Dictionary: {'banana': 'yellow', 'apple': 'red', 'cherry': 'crimson', 'date': 'brown', 'elderberry': 'purple'}
Sorted by Keys: {'apple': 'red', 'banana': 'yellow', 'cherry': 'crimson', 'date': 'brown', 'elderberry': 'purple'}
Sorted by Values: {'date': 'brown', 'cherry': 'crimson', 'elderberry': 'purple', 'apple': 'red', 'banana': 'yellow'}
```

![Question-3 Output](screenshots/Question-3.png)

## Result

Thus, the Python program to sort a dictionary by its keys and values was executed successfully and the output was verified.
