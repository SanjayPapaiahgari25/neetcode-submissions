class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = len(strs)
        hashmap = {}
        
        for i in range(m):
            freq_array=[0]*26
            for j in strs[i]:
                freq_array[ord(j)-ord('a')] += 1
            key = tuple(freq_array)
            if key in hashmap:
                hashmap[key].append(strs[i])
            else:
                hashmap[key] = [strs[i]]
        # for i in range(m):
        #     key = tuple(freq_array[i])
        #     if key in hashmap:
        #         hashmap[key].append(strs[i])
        #     else:
        #         hashmap[key] = [strs[i]]
        return list(hashmap.values())
