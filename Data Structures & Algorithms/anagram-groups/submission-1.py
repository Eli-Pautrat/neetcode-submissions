class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        new_dict = defaultdict(list)
        for i in strs:
            sorted_list = ''.join(sorted(i))
            new_dict[sorted_list].append(i)
        return list(new_dict.values())