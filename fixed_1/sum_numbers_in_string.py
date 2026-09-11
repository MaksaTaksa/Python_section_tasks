import re

def sum_numbers_in_string(input_string: str) -> int:
    razryad = 1
    sum = 0
    length = len(input_string)
    for i in range(length-1, -1, -1):
        if input_string[i].isdigit():
            sum += int(input_string[i])*razryad
            razryad *= 10
        else:
            razryad = 1       
    return sum
def sum_numbers_in_string_regex(input_string: str) -> int:
    return sum([int(num) for num in re.findall(r"[0-9]+", input_string)])

print(sum_numbers_in_string("1a2b3c4d"))
print(sum_numbers_in_string_regex("1a2b3c4d"))