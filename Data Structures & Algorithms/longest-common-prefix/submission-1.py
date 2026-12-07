class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]
        for s in strs: 
            for i in range(len(prefix)):
                if len(prefix) <= i or len(s) <= i or prefix[i] != s[i]:
                    prefix = prefix[:i]
        return prefix

