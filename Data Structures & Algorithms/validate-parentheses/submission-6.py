class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {')': '(', '}': '{', ']': '['}
        for ch in s:
            if ch in pairs:
                if len(stack) == 0:
                    return False
                top_element = stack.pop()
                if pairs[ch] != top_element:
                    return False
            else:
                stack.append(ch)
        return len(stack) == 0