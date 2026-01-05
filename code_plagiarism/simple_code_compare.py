def calculate_code_similarity(code1, code2):
    # convert to lowercase and split into words
    code1_words = code1.lower().split()
    code2_words = code2.lower().split()

    set1 = set(code1_words)
    set2 = set(code2_words)

    common_words = set1.intersection(set2)
    total_words = set1.union(set2)

    if len(total_words) == 0:
        return 0

    similarity = (len(common_words) / len(total_words)) * 100
    return round(similarity, 2)
