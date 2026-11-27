def count_vowels(text):
    #1. start a counter at 0
    count = 0

    #2. lok at every letter in the text one by one
    for letter in text:

        #3. check if the letter is a vowel (a, e, i, o ,u)
        if letter.lower() in "aeiou":
            count += 1
    
    return count

print(count_vowels("programming")) #Expected: 3
print(count_vowels("python"))      #Expected: 1
print(count_vowels("aeiou"))       #Expected: 5