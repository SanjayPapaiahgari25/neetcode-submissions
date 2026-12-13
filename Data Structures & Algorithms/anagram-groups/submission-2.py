class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = len(strs)
        hashmap = {}
        freq_array=[[0]*26 for i in range(m)]
        
        for i in range(m):
            for j in strs[i]:
                freq_array[i][ord(j)-ord('a')] += 1

        for i in range(m):
            if tuple(freq_array[i]) in hashmap.keys():
                hashmap[tuple(freq_array[i])].append(strs[i])
            else:
                hashmap[tuple(freq_array[i])] = [strs[i]]
        # print(list(hashmap.values()))
        return list(hashmap.values())
