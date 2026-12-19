"""
# Function: is_palindrome(word)
# Test: "madam" -> True, "arjun" -> False
# Hint: word == word[::-1]
"""

def pallindrom(word):
    rev=word[::-1]
    if word==rev:
        return True
    else:
        return False

result=pallindrom("mom")
print(result)
