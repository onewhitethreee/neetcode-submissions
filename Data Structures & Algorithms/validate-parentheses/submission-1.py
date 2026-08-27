class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        mapping = {')':'(', '}':'{' , ']':'['}
        stack = []
        for c in s:
            if c in mapping:
                top = stack.pop() if stack else '1'
                if top != mapping[c]:
                    return False
            else:
                stack.append(c)    
        return not stack