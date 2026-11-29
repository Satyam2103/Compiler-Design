
# Operator Precedence Parser

def precedence(operator):
    if operator == "+":
        return 1
    if operator == "*":
        return 2
    return 0


def parse_expression(expression):
    operators = []
    expecting_operand = True

    for char in expression:

        if char.isalnum():
            if not expecting_operand:
                return False
            expecting_operand = False

        elif char in "+*":
            if expecting_operand:
                return False

            while operators and precedence(operators[-1]) >= precedence(char):
                operators.pop()

            operators.append(char)
            expecting_operand = True

        elif char == "(":
            if not expecting_operand:
                return False
            operators.append(char)

        elif char == ")":
            if expecting_operand:
                return False

            while operators and operators[-1] != "(":
                operators.pop()

            if not operators:
                return False

            operators.pop()
            expecting_operand = False

        else:
            return False

    if expecting_operand:
        return False

    if "(" in operators:
        return False

    return True


expression = "a+b*c"

print("Operator Precedence Parsing")
print("Input Expression:", expression)

if parse_expression(expression):
    print("String Accepted")
else:
    print("String Rejected")
