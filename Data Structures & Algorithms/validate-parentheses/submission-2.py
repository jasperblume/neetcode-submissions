class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dictionary = { ")" : "(", "]" : "[", "}" : "{" }

        for char in s:
            if char in dictionary:
                if len(stack) > 0 and stack[-1] == dictionary[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return len(stack) == 0

        