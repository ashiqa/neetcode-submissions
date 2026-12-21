import operator, math
class Solution:


    def evalRPN(self, tokens: List[str]) -> int:
        def apply_math(a, b, op_func):
            return op_func(a, b)

        stack = []
        ops = {'*' : operator.mul, '+': operator.add, '-': operator.sub, '/': lambda x, y: int(x / y)}
        for token in tokens:
            if token not in ops:
                stack.append(int(token))
            else:
                res = apply_math(stack[-2], stack[-1], ops[token])
                stack.pop()
                stack.pop()
                stack.append(res)
           
        return stack[-1]
