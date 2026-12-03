class Solution:
    def checkValidString(self, s: str) -> bool:
        parens = []
        stars = []
        n = len(s)
        for i in range(n):
            if s[i] == '(':
                parens.append(i)
            if s[i] == '*':
                stars.append(i)
            if s[i] == ')':
                if parens:
                    parens.pop()
                elif stars:
                    stars.pop()
                else:
                    return False
        
        if len(stars) < len(parens):
            return False
        
        j = len(parens)-1
        for i in range(len(stars)-1, -1, -1):
            if not parens:
                return True
            if stars[i] > parens[j]:
                parens.pop()
                j -= 1
        
        return not parens



