class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = len(strs)
        hashmap = {}
        
        for word in strs:
            freq_array=[0]*26
            for char in word:
                freq_array[ord(char)-ord('a')] += 1
            key = tuple(freq_array)
            if key in hashmap:
                hashmap[key].append(word)
            else:
                hashmap[key] = [word]
        return list(hashmap.values())
