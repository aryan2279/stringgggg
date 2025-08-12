def findWords(words):
    rows = [set("qwertyuiop"), set("asdfghjkl"), set("zxcvbnm")]
    return [word for word in words if any(set(word.lower()) <= row for row in rows)]

print(findWords(["Hello","Alaska","Dad","Peace"]))  
