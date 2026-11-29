# Recursive Descent Parser

# Grammar:
# E -> aA
# A -> b

input_string = "ab"
position = 0

def current_char():
    if position < len(input_string):
        return input_string[position]
    return None

def consume(expected):
    global position

    if current_char() == expected:
        position += 1
    else:
        raise Exception("Invalid String")

def E():
    if current_char() == 'a':
        consume('a')
        A()
    else:
        raise Exception("Invalid String")

def A():
    if current_char() == 'b':
        consume('b')
    else:
        raise Exception("Invalid String")

try:
    E()

    if position == len(input_string):
        print("String Accepted")
    else:
        print("String Rejected")

except Exception:
    print("String Rejected")