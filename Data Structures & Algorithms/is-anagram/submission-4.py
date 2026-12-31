class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_count = Counter(s)
        for ch in t: 
            s_count[ch] -= 1
            if s_count[ch] < 0:
                return False
        return True
        