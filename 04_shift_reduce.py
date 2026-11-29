
# Shift Reduce Parser

# Grammar:
# S -> aA
# A -> b

stack = []
input_string = "ab$"

# Production rules
productions = {
    "b": "A",
    "aA": "S"
}

print("Stack\tInput\tAction")

while True:

    # Check whether input is completely processed
    if input_string == "$" and stack == ["S"]:
        print("".join(stack) + "$\t$\tAccept")
        break

    # Try to reduce the stack
    reduced = False

    for rhs, lhs in productions.items():

        if len(stack) >= len(rhs):
            if "".join(stack[-len(rhs):]) == rhs:

                for _ in range(len(rhs)):
                    stack.pop()

                stack.append(lhs)

                print("".join(stack) + "$\t" + input_string +
                      "\tReduce " + lhs + " -> " + rhs)

                reduced = True
                break

    if reduced:
        continue

    # Shift operation
    if input_string != "$":
        symbol = input_string[0]
        stack.append(symbol)
        input_string = input_string[1:]

        print("".join(stack) + "$\t" + input_string + "\tShift")

    else:
        print("String Rejected")
        break
