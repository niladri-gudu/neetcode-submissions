class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        temp = []
        ops = ["+", "-", "*", "/"]

        for token in tokens:
            if token not in ops:
                temp.append(token)
            else:
                operand2 = temp.pop()
                operand1 = temp.pop()

                if token == "+":
                    operation = int(operand1) + int(operand2)
                elif token == "-":
                    operation = int(operand1) - int(operand2)
                elif token == "*":
                    operation = int(operand1) * int(operand2)
                else:
                    operation = int(operand1) / int(operand2)
                
                temp.append(operation)
        
        return int(temp[-1])