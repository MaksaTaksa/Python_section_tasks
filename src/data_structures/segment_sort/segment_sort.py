def sort_segments(segments):
    if not segments:
        return []
    dictat = {}
    for segment in segments:
        length = abs(segment[0] - segment[1])
        if length in list(dictat.keys()):
            dictat[length].append(segment)
        else:
            dictat[length] = [segment]
    result = []
    for i in sorted(dictat.keys(), reverse = True):
        result += dictat[i]
    return result

def sort_segments_simple(segments):
    return sorted(segments, key = lambda x: abs(x[0] - x[1]), reverse = True)
