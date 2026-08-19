import math

def find_twin_pairs(X, threshold):
    result = []
    for i in range(len(X)):
        for j in range(i, len(X)):
            evc = 0
            if i != j:
                for k in range(len(X[0])):
                    evc += (X[i][k] - X[j][k])**2
                evc= math.sqrt(evc)
                if evc <= threshold:
                    result.append((i, j, evc))
    return result

