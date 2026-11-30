def evaluate(node):
    if node[0] == 'num':
        return node[1]

    if node[0] =='neg':
        return -evaluate(node[1])
    if node[0] == 'op':
        op = node[1]
        left = evaluate(node[2])
        right = evaluate(node[3])

        if op == '+':
            return left + right
        if op == '-':
            return left - right
        if op =='*':
            return left* right
        if op == '/':
            if right == 0:
                raise ZeroDivisionError("Division by zero")
            return left / right

        raise ValueError(f"Unknown operator: {op}")

    raise ValueError(f"Unknown node: {node}")
if __name__ == "__main__":
    print(evaluate(('num', 5)))
    print(evaluate(('neg', ('num', 5))))
    print(evaluate(('op', '+', ('num', 12), ('op', '*', ('num', 34), ('num', 2)))))
