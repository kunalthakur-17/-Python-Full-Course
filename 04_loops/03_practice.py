# Use a while loop to reverse this string without using slicing ([::-1]).

name = "Kunal Thakur"
i = len(name) - 1
reversed_name = ""

while i >= 0:
    reversed_name += name[i]
    i -= 1

print(reversed_name)


