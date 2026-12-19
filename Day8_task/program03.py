def count_vowels(word):
    count=0
    for i in word:
        if i in "aeiouAEIOU":
            count += 1
    return count
vowel_count=count_vowels("VArun")
print(vowel_count)
