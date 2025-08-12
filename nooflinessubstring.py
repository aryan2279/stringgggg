def numberOfLines(widths, s):
    lines = 1
    pixels = 0
    for char in s:
        w = widths[ord(char)-97]
        if pixels + w > 100:
            lines += 1
            pixels = w
        else:
            pixels += w
    return [lines, pixels]

print(numberOfLines([10]*26, "abcdefghijklmnopqrstuvwxyz"))  
