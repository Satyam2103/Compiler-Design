
# CLR Parser (Canonical LR Parser)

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

non_terminals = {"S'", "S", "C"}
terminals = {"c", "d", "$"}


# FIRST of a sequence (this grammar has no epsilon rules)
def first_sequence(sequence):

    if not sequence:
        return set()

    symbol = sequence[0]

    if symbol in terminals:
        return {symbol}

    if symbol in non_terminals:
        if symbol == "S":
            return {"c", "d"}

        if symbol == "C":
            return {"c", "d"}

    return set()


# Closure of LR(1) items
# Item format: (production number, dot position, lookahead)

def closure(items):

    items = set(items)
    changed = True

    while changed:
        changed = False

        for production, dot, lookahead in list(items):

            lhs, rhs = grammar[production]

            if dot < len(rhs):

                symbol = rhs[dot]

                if symbol in non_terminals:

                    beta = rhs[dot + 1:] + [lookahead]
                    lookaheads = first_sequence(beta)

                    for i, (left, right) in enumerate(grammar):

                        if left == symbol:

                            for la in lookaheads:

                                item = (i, 0, la)

                                if item not in items:
                                    items.add(item)
                                    changed = True

    return frozenset(items)


# GOTO function

def goto(items, symbol):

    new_items = set()

    for production, dot, lookahead in items:

        lhs, rhs = grammar[production]

        if dot < len(rhs) and rhs[dot] == symbol:

            new_items.add(
                (production, dot + 1, lookahead)
            )

    return closure(new_items) if new_items else frozenset()


# Construct canonical LR(1) states

states = [closure({(0, 0, "$")})]
transitions = {}

i = 0

while i < len(states):

    for symbol in sorted(terminals | non_terminals):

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
conflict = False


def add_action(key, value):

    global conflict

    if key in action and action[key] != value:
        conflict = True
    else:
        action[key] = value


for i, state in enumerate(states):

    for symbol in terminals - {"$"}:

        if (i, symbol) in transitions:
            add_action(
                (i, symbol),
                ("shift", transitions[(i, symbol)])
            )

    for production, dot, lookahead in state:

        lhs, rhs = grammar[production]

        if dot == len(rhs):

            if production == 0:
                add_action((i, "$"), ("accept",))

            else:
                add_action(
                    (i, lookahead),
                    ("reduce", production)
                )

    for symbol in non_terminals - {"S'"}:

        if (i, symbol) in transitions:
            goto_table[(i, symbol)] = transitions[(i, symbol)]


# Parse the input string

input_string = "cdd$"

stack = [0]
position = 0

print("CLR Parser")
print("Input String:", input_string)
print("Number of LR(1) states:", len(states))

if conflict:
    print("Parsing table contains conflicts.")

else:

    while True:

        state = stack[-1]
        symbol = input_string[position]

        operation = action.get((state, symbol))

        if operation is None:
            print("String Rejected")
            break

        if operation[0] == "shift":

            print("Shift:", symbol)

            stack.append(symbol)
            stack.append(operation[1])

            position += 1

        elif operation[0] == "reduce":

            production = operation[1]
            lhs, rhs = grammar[production]

            print("Reduce:", lhs, "->", "".join(rhs))

            for _ in range(2 * len(rhs)):
                stack.pop()

            state = stack[-1]

            stack.append(lhs)
            stack.append(goto_table[(state, lhs)])

        elif operation[0] == "accept":

            print("String Accepted")
            break
