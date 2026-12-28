from stack import Stack


def is_balanced(input_str: str) -> bool:
    str_stack = Stack()
    
    for c in input_str:
        if c == ")" and str_stack.peek() == "(":
            str_stack.pop()
        else:
            str_stack.push(c)
    
    return str_stack.size() == 0
