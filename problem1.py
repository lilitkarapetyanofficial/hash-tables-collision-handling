# Homework 9
# Data Structures and Algorithms
# Lilit Karapetyan

# Problem 1 - Mad Hash: Collision Road

words = ["BST", "DS", "pass", "hash", "sash",
         "shah", "sentinel", "gift", "fun",
         "happy", "me"]

table = [None] * 19

for word in words:
    code = 0
    for letter in word:
        code = code * 33 + ord(letter)
    index = ((3 * code + 7) % 101) % 19
    start = index
    while table[index] is not None:
        index = (index + 1) % 19
    table[index] = word 
    print(f'"{word}"', "Hash:", start, "Final:", index)

print("\nFinal Hash Table")

for i in range(19):
    print(i, ":", table[i])
    
