
# SLR Parser (Simple LR Parser)

# Grammar:
# 0. S' -> S
# 1. S  -> CC
# 2. C  -> cC
# 3. C  -> d

grammar = [
    ("S'", ["S"]),
    ("S", ["C", "C"]),
    ("C", ["c", "C"]),
    ("C", ["d"])
]

non_terminals = ["S'", "S", "C"]
terminals = ["c", "d", "$"]

# FOLLOW sets for the given grammar
follow = {
    "S": {"$"},
    "C": {"c", "d", "$"}
}

def closure(items):
    items = set(items)

    changed = True
    while changed:
        changed = False

        for production, dot in list(items):
            lhs, rhs = grammar[production]

            if dot < len(rhs):
                symbol = rhs[dot]

                if symbol in non_terminals:
                    for i, (left, right) in enumerate(grammar):
                        if left == symbol:
                            item = (i, 0)

                            if item not in items:
                                items.add(item)
                                changed = True

    return frozenset(items)


def goto(items, symbol):
    new_items = set()

    for production, dot in items:
        lhs, rhs = grammar[production]

        if dot < len(rhs) and rhs[dot] == symbol:
            new_items.add((production, dot + 1))

    if new_items:
        return closure(new_items)

    return frozenset()


# Construct LR(0) states
states = [closure({(0, 0)})]
transitions = {}

i = 0

while i < len(states):
    for symbol in terminals + non_terminals:

        new_state = goto(states[i], symbol)

        if new_state:
            if new_state not in states:
                states.append(new_state)

            j = states.index(new_state)
            transitions[(i, symbol)] = j

    i += 1


# Construct ACTION and GOTO tables
action = {}
goto_table = {}

for i, state in enumerate(states):

    for symbol in terminals:
        if (i, symbol) in transitions:
            action[(i, symbol)] = ("shift", transitions[(i, symbol)])

    for production, dot in state:
        lhs, rhs = grammar[production]

        if dot == len(rhs):

            if production == 0:
                action[(i, "$")] = ("accept",)

            else:
                for symbol in follow[lhs]:
                    action[(i, symbol)] = ("reduce", production)

    for symbol in non_terminals:
        if (i, symbol) in transitions:
            goto_table[(i, symbol)] = transitions[(i, symbol)]


# Parsing input string
input_string = "cdd$"
stack = [0]
position = 0

print("Input String:", input_string)
print("\nSLR Parsing Steps:")

while True:

    state = stack[-1]
    symbol = input_string[position]

    if (state, symbol) not in action:
        print("String Rejected")
        break

    operation = action[(state, symbol)]

    if operation[0] == "shift":

        print("Shift", symbol)
        stack.append(symbol)
        stack.append(operation[1])
        position += 1

    elif operation[0] == "reduce":

        production = operation[1]
        lhs, rhs = grammar[production]

        print("Reduce:", lhs, "->", "".join(rhs))

        for _ in range(2 * len(rhs)):
            stack.pop()

        stack.append(lhs)
        stack.append(goto_table[(stack[-2], lhs)])

    elif operation[0] == "accept":

        print("String Accepted")
        break
