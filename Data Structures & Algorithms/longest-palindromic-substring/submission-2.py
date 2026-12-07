class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        start = 0
        best_len = 0

        for i in range(n):
            for left, right in [(i, i), (i, i + 1)]:
                while left >= 0 and right < n and s[left] == s[right]:
                    length = right - left + 1

                    if length > best_len:
                        start = left
                        best_len = length

                    left -= 1
                    right += 1

        return s[start:start + best_len]