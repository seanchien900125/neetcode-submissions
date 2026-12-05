
pairs = {
    "(": ")",
    "[": "]",
    "{": "}",
}
class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []

        for i in range(0, len(s)):
            if stack and stack[-1] in pairs and s[i] == pairs[stack[-1]]:
                stack.pop()
            else:
                stack.append(s[i])

        return (not stack)
