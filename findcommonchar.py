from collections import Counter

def commonChars(words):
    common = Counter(words[0])
    for word in words[1:]:
        common &= Counter(word)
    return list(common.elements())

print(commonChars(["bella","label","roller"]))  
