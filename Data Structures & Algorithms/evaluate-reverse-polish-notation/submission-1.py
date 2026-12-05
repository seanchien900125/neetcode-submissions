op = ("+", "-", "*", "/")

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []

        for i in range(len(tokens)):

            if tokens[i] in op:

                temp = 0
                a = int(stack.pop())
                b = int(stack.pop())
                if tokens[i] == "+":
                    temp = b + a
                elif tokens[i] == "-":
                    temp = b - a
                elif tokens[i] == "*":
                    temp = b * a
                elif tokens[i] == "/":
                    temp = b / a
           
                stack.append(temp)
            else:
                stack.append(tokens[i])

        return int(stack.pop())
