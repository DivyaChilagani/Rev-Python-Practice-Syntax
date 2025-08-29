import re
text0 = "Hello World!"
pattern0 = r"Hello"

match = re.match(pattern0, text0)
if match:
    print("Match found at the beginning")
else:
    print("No match found at the beginning")

##-------------------------------------------------------------##

# match entire string
text1 = "123"
pattern1 = r"\d+"

if re.fullmatch(pattern1, text1):
    print("Entire string matches pattern")

### -------------------------------------------------------------------- ###


text2 = "contact me at john@mail.com or jane@revature.org"
pattern2 = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"

emails = re.findall(pattern2, text2)
print(emails)


### -------------------------------------------------------------------- ###

text3 = "The date is 2025-08-26"
pattern3 = r"(\d{4})-(\d{2})-(\d{2})"
replacement = r"\2-\3-\1" # MM-DD-YYYY

new_txt = re.sub(pattern3, replacement, text3)
print(new_txt)

### --------------------------------------------------------------------###
# split the string by pattern
s = "apple,banana;mango:orange"
p = r"[,;:]"

parts = re.split(p, s)
print(parts)

### ------------------------------------------------------------------------------- ###
# digits
pat = r"\d+" # one or more digits
txt = "I have 25 apples"
print(re.findall(pat, txt))     # ['25']

# word characters (letters, digits, underscore)
p1 = r"\w+"     # one or more word characters
t1 = "hello_world 123"
print(re.findall(p1, t1))   # ['hello_world', '123']
