def find_anomalous_words(text: str) -> list[str]:
    if len(text) == 0:
        return []
    word = ""
    list_text = []
    long_words = []
    avg_length = 0
    for i in text: 
        if i.isalpha():
            word = word + i
        if i == " " and word != "":
            list_text.append(word)
            avg_length += len(word)
            word = ""
    if word != "":
        list_text.append(word)
    avg_length += len(word)
    avg_length /= len(list_text)
    for i in list_text:
        if abs(len(i) - avg_length) >= 2:
            long_words.append(i)
    return long_words