import re

text = "cat bat rat"

pattern = r"\b[a-z]at\b"

matches = re.findall(pattern, text)

print(matches)