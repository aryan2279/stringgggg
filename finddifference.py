def findTheDifference(s, t):
    return chr(sum(map(ord, t)) - sum(map(ord, s)))

print(findTheDifference("abcd", "abcde"))  
