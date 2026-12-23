class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen={}
        for i in range(len(strs)):
            s=tuple(sorted(strs[i]))
            if s not in seen:
                seen[s]=[strs[i]]
            else:
                seen[s]+=[strs[i]]
        return list(seen.values())