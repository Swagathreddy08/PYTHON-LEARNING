sentence = "Python is fun to learn"

# Split on whitespace (multiple spaces and tabs are handled automatically).
words = sentence.split()
print("Words:", words)
print("Joined with hyphens:", "-".join(words))

# Split on a comma and remove extra whitespace from each item.
data = "apple, banana, orange"
items = [item.strip() for item in data.split(",")]
print("Comma-separated items:", items)

# Split only once and split from the right.
name = "first-middle-last"
first_and_rest = name.split("-", 1)
rest_and_last = name.rsplit("-", 1)
print("Split once:", first_and_rest)
print("Split from the right:", rest_and_last)

# Split text that contains multiple lines.
paragraph = "Line one\nLine two\nLine three"
lines = paragraph.splitlines()
print("Lines:", lines)

# Partition splits once and keeps the separator.
before, separator, after = name.partition("-")
print("Partition:", before, separator, after)