
# LALR Parser Implementation

grammar = [
    ("S'", ["S"]),
    ("S", ["C", "C"]),
    ("C", ["c", "C"]),
    ("C", ["d"])
]

non_terminals = {"S'", "S", "C"}
terminals = {"c", "d", "$"}


def first_sequence(sequence):
    if not sequence:
        return set()

    symbol = sequence[0]

    if symbol in terminals:
        return {symbol}

    if symbol in non_terminals:
        return {"c", "d"}

    return set()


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


def goto(items, symbol):
    new_items = {
        (p, d + 1, la)
        for p, d, la in items
        if d < len(grammar[p][1])
        and grammar[p][1][d] == symbol
    }

    if new_items:
        return closure(new_items)

    return frozenset()


# Step 1: Construct CLR states
states = [closure({(0, 0, "$")})]
transitions = {}

i = 0

while i < len(states):
    for symbol in sorted(terminals | non_terminals):
        new_state = goto(states[i], symbol)

        if new_state:
            if new_state not in states:
                states.append(new_state)

            transitions[(i, symbol)] = states.index(new_state)

    i += 1


# Step 2: Merge states having the same LR(0) core
def get_core(state):
    return frozenset(
        (production, dot)
        for production, dot, lookahead in state
    )


merged_states = []
core_map = {}
old_to_new = {}

for old_index, state in enumerate(states):
    core = get_core(state)

    if core not in core_map:
        new_index = len(merged_states)
        core_map[core] = new_index
        merged_states.append(set(state))
    else:
        new_index = core_map[core]
        merged_states[new_index].update(state)

    old_to_new[old_index] = new_index


# Step 3: Create merged transitions
merged_transitions = {}

for (old_state, symbol), old_target in transitions.items():
    new_state = old_to_new[old_state]
    new_target = old_to_new[old_target]
    merged_transitions[(new_state, symbol)] = new_target


# Step 4: Construct ACTION and GOTO tables
action = {}
goto_table = {}
conflict = False


def add_action(key, value):
    global conflict

    if key in action and action[key] != value:
        conflict = True
    else:
        action[key] = value


for state_number, state in enumerate(merged_states):

    for symbol in terminals - {"$"}:
        if (state_number, symbol) in merged_transitions:
            target = merged_transitions[(state_number, symbol)]
            add_action((state_number, symbol), ("shift", target))

    for production, dot, lookahead in state:
        lhs, rhs = grammar[production]

        if dot == len(rhs):
            if production == 0:
                add_action((state_number, "$"), ("accept",))
            else:
                add_action(
                    (state_number, lookahead),
                    ("reduce", production)
                )

    for symbol in non_terminals - {"S'"}:
        if (state_number, symbol) in merged_transitions:
            goto_table[(state_number, symbol)] = (
                merged_transitions[(state_number, symbol)]
            )


# Step 5: Parse the input string
input_string = "cdd$"
stack = [0]
position = 0

print("LALR Parsing")
print("Input String:", input_string)

if conflict:
    print("Parsing table contains conflicts.")
else:
    while True:
        state_number = stack[-1]
        symbol = input_string[position]

        operation = action.get((state_number, symbol))

        if operation is None:
            print("String Rejected")
            break

        if operation[0] == "shift":
            stack.append(symbol)
            stack.append(operation[1])
            position += 1

        elif operation[0] == "reduce":
            production = operation[1]
            lhs, rhs = grammar[production]

            for _ in range(2 * len(rhs)):
                stack.pop()

            next_state = goto_table.get((stack[-1], lhs))

            if next_state is None:
                print("String Rejected")
                break

            stack.append(lhs)
            stack.append(next_state)

        elif operation[0] == "accept":
            print("String Accepted")
            print("Total LALR States:", len(merged_states))
            break
