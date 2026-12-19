class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {"+","-","*","/"}
        
        for t in tokens:
            tmp = t
            if t in operators:
                n1 = stack.pop()
                n2 = stack.pop()
                if t == "+":
                    tmp =  n1 + n2
                elif t == "-":
                    tmp = n2 - n1
                elif t == "*":
                    tmp = n1 * n2
                elif t == "/":
                    tmp = int(n2 / n1)
            stack.append(int(tmp))
        
        return stack[-1]


