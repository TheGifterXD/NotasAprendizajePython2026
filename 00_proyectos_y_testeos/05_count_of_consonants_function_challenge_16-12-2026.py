def has_consonant_count(text, target):
    count = 0

    for char in text:
        alpha = char.isalpha()
        lower = char.lower()
        
        if alpha == True and lower not in ["a", "e", "i", "o", "u"]:
            count += 1

    return count == target

print(has_consonant_count('Today I killed mother, or maybe it was yesterday', 24)) # True
