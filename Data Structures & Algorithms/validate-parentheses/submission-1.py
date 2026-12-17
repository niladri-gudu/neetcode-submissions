class Solution:
    def isValid(self, s: str) -> bool:
        open = ["[", "(", "{"]
        close = ["]", ")", "}"]
        
        stack = []

        for i in s:
            if i in open:
                stack.append(i)
            else:
                if not stack:
                    return False
                if i == "}" and stack[-1] != "{":
                    return False
                elif i == ")" and stack[-1] != "(":
                    return False
                elif i == "]" and stack[-1] != "[":
                    return False
                else:
                    stack.pop()
        
        if len(stack):
            return False
        else:
            return True