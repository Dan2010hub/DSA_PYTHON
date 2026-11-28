# Write a fuunction called is_plandrome(text) that returs true if the word is a palindrome and false if its not 

def is_palindrome(text):
    reversed_text = text[::-1]

    if reversed_text == text:
        return("True")
    else:
        return("false")

print(is_palindrome("madam"))
print(is_palindrome("python"))
print(is_palindrome("racecar"))
