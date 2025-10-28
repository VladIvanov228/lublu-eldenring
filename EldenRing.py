import re

def infix_to_rpn(expression: str) -> str:
    """
    Преобразует инфиксное выражение в обратную польскую нотацию (ОПЗ).
    Поддерживается +, -, *, /, ^ и скобки.
    """
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    output = []
    stack = []

    tokens = re.findall(r'\d+\.?\d*|[+\-*/^()]', expression.replace(' ', ''))

    for token in tokens:
        if re.match(r'\d+\.?\d*', token):  # число
            output.append(token)
        elif token == '(':
            stack.append(token)
        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            if not stack:
                raise ValueError("Несбалансированные скобки")
            stack.pop()
        else:  # оператор
            while (stack and stack[-1] != '(' and
                   precedence.get(stack[-1], 0) >= precedence[token]):
                output.append(stack.pop())
            stack.append(token)

    while stack:
        if stack[-1] == '(':
            raise ValueError("Несбалансированные скобки")
        output.append(stack.pop())

    return ' '.join(output)

def evaluate_rpn(expression: str) -> float:
    """
    Вычисляет значение выражения в обратной польской нотации.
    """
    stack = []
    tokens = expression.split()

    for token in tokens:
        if token in ['+', '-', '*', '/', '^']:
            if len(stack) < 2:
                raise ValueError("Недостаточно операндов для операции")
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                if b == 0:
                    raise ZeroDivisionError("Деление на ноль")
                stack.append(a / b)
            elif token == '^':
                stack.append(a ** b)
        else:
            try:
                stack.append(float(token))
            except ValueError:
                raise ValueError(f"Недопустимый токен: {token}")

    if len(stack) != 1:
        raise ValueError("Некорректное выражение")
    return stack[0]
##efkrelfkerlfkrkrlo