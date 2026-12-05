
pairs = {
    "(": ")",
    "[": "]",
    "{": "}",
}
class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []

        for i in range(0, len(s)):
            if not stack:
                stack.append(s[i])
            elif s[i] in pairs:
                stack.append(s[i])
            elif stack[-1] not in pairs or s[i] != pairs[stack[-1]]:
                stack.append(s[i])
            else:
                stack.pop()
        return (not stack)
