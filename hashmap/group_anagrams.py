class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        map = {}

        res = []
        
        for str in strs:
            sorted_str = ''.join(sorted(str))
            if sorted_str not in map:
                res.append([str])
                idx = len(res) - 1
                map[sorted_str] = idx
            else:
                idx = map[sorted_str]
                res[idx].append(str)

        return res
                