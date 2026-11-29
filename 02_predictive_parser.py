
# Predictive Parser (LL(1))

# Grammar:
# S -> aA
# A -> b

# Predictive Parsing Table
parsing_table = {
    ('S', 'a'): ['a', 'A'],
    ('A', 'b'): ['b']
}

input_string = "ab$"

# Initialize stack
stack = ['$', 'S']

i = 0

print("Input String:", input_string)

while len(stack) > 0:

    top = stack[-1]
    current = input_string[i]

    if top == current:
        stack.pop()
        i += 1

    elif (top, current) in parsing_table:
        stack.pop()

        production = parsing_table[(top, current)]

        for symbol in reversed(production):
            stack.append(symbol)

    else:
        print("String Rejected")
        break

else:
    print("String Accepted")
