# Q1: length of a string
s = input("enter a string: ")
print("length:", len(s))

# Q2: first and last character
s = input("enter a string: ")
if len(s) > 0:
    print("first:", s[0])
    print("last:", s[-1])
else:
    print("empty string")

# Q3: uppercase and lowercase
s = input("enter a string: ")
print(s.upper())
print(s.lower())

# Q4: reverse a string
s = input("enter a string: ")
print(s[::-1])

# Q5: each character on a new line
s = input("enter a string: ")
for ch in s:
    print(ch)

# Q6: count vowels
s = input("enter a string: ")
count = 0
for ch in s:
    if ch in "aeiouAEIOU":
        count += 1
print("vowels:", count)

# Q7: palindrome check
s = input("enter a string: ").lower()
if s == s[::-1]:
    print("palindrome")
else:
    print("not a palindrome")

# Q8: number of words
s = input("enter a sentence: ")
print("words:", len(s.split()))

# Q9: count a particular character
s = input("enter a string: ")
ch = input("enter a character: ")
print(f"{ch} appears {s.count(ch)} times")

# Q10: replace spaces with _
s = input("enter a string: ")
print(s.replace(" ", "_"))

# Q11: anagram check
a = input("first string: ").lower()
b = input("second string: ").lower()
if sorted(a) == sorted(b):
    print("anagrams")
else:
    print("not anagrams")

# Q12: first non-repeating character
s = input("enter a string: ")
for ch in s:
    if s.count(ch) == 1:
        print("first non-repeating:", ch)
        break
else:
    print("no non-repeating character")

# Q13: frequency of each character
s = input("enter a string: ")
freq = {}
for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1
for ch, count in freq.items():
    print(ch, ":", count)

# Q14: reverse each word in a sentence
s = input("enter a sentence: ")
result = []
for word in s.split():
    result.append(word[::-1])
print(" ".join(result))