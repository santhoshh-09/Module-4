# Module 4 - Question 5: Count Lines Not Starting with 'T'

with open("story.txt", "r") as file:
    count = 0
    for line in file:
        if not line.startswith('T'):
            count += 1

print("Number of lines not starting with 'T':", count)
