def pack_boxes(items, limit):
  result = []
  i = 0
  k = 1
  while k <= len(items):
    if sum(items[i:k]) > limit:
      if items[k-1] > limit:
        items = items[:k-1] + items[k:]
      else:
        result.append(items[i:k-1])
        i = k-1
        k = i+1
    if sum(items[i:k]) < limit:
      if k == len(items):
        result.append(items[i:k])
      k += 1 
    if sum(items[i:k]) == limit:
      if  items[i:k] != []:
        result.append(items[i:k])
      i = k
      k = i+1
  result.append
  return result
      
print(pack_boxes(items = [2, 3, 5, 1, 4], limit = 6))
print(pack_boxes(items = [3, 7, 2], limit = 5))