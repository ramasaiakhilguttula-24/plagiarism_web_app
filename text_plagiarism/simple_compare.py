def calculate_similarity(text1, text2):
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())

    common = words1.intersection(words2)
    total = words1.union(words2)

    if len(total) == 0:
        return 0

    similarity = (len(common) / len(total)) * 100
    return round(similarity, 2)
