
# Backtracking Parser

# Grammar:
# S -> ab | ac

input_string = "ac"
position = 0

def match(expected):
    global position

    if position < len(input_string) and input_string[position] == expected:
        position += 1
        return True

    return False

def S():
    global position

    # Try first production: S -> ab
    saved_position = position

    if match('a') and match('b'):
        return True

    # Backtrack to previous position
    position = saved_position

    # Try second production: S -> ac
    if match('a') and match('c'):
        return True

    position = saved_position
    return False


if S() and position == len(input_string):
    print("String Accepted")
else:
    print("String Rejected")
