class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        # Concatenate both and compare
        # Time: O(n + m), Space: O(n + m) where n, m are total chars
        return ''.join(word1) == ''.join(word2)