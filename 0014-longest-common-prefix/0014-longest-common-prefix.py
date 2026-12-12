class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix=strs[0]
        i=0
        for word in strs[1:]:
            while prefix!=word[i:len(prefix)]:
                prefix=prefix[:-1]
                if not prefix:
                    return ""
        return prefix

        