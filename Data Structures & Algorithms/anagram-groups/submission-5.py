class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = len(strs)
        from collections import defaultdict
        hashmap = defaultdict(list)
        
        for word in strs:
            freq_array=[0]*26
            for char in word:
                freq_array[ord(char)-ord('a')] += 1
            key = tuple(freq_array)
            hashmap[key].append(word)
        return list(hashmap.values())
