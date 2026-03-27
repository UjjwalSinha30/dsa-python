def precedence(op):
    if op == '+' or op == '-':
        return 1
    elif op == '/' or op == '*':
        return 2
    if op == '^':
        return 3
    return 0

def infix_postfix(exp):
    stack = []
    result = ""
    for ch in exp:
        if ch.isalnum():
            result += ch
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                result += stack.pop()
            stack.pop()  # remove (
        else:
            while stack and precedence(stack[-1]) > precedence(ch):
                result += stack.pop()
            stack.append(ch)
    while stack:
        result += stack.pop()
    return result

exp = "A+B*C"
print(infix_postfix(exp))    


# evaluate postfix expression
def evaluate_postfix(exp):
    stack = []
    for ch in exp:
        if ch.isdigit():
            stack.append(ch)
        else :
            b = stack.pop()
            a = stack.pop()   
            if ch == '+':
                stack.append(a+b)
            elif ch == '-':
                stack.append(a-b)
            elif ch == '*':
                stack.append(a*b)  
            elif ch == '/':
                stack.append(a//b)            
    return stack[0]
    