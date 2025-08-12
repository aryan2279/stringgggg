def findRestaurant(list1, list2):
    index_map = {word: i for i, word in enumerate(list1)}
    min_sum = float('inf')
    res = []
    for j, word in enumerate(list2):
        if word in index_map:
            total = j + index_map[word]
            if total < min_sum:
                min_sum = total
                res = [word]
            elif total == min_sum:
                res.append(word)
    return res

print(findRestaurant(["Shogun","Tapioca","Burger"],["Tapioca","Shogun","Burger"]))

