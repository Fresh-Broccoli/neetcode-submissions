class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        count_representation = [[0]*26 for _ in range(len(strs))]
        
        # Count letters in each string
        for i in range(len(strs)):
            for letter in strs[i]:
                count_representation[i][ord(letter)-ord("a")] += 1
            count_representation[i] = "-".join([str(c) for c in count_representation[i]])
        
        output = {}
        for i in range(len(count_representation)):
            representation = count_representation[i]
            if representation in output:
                output[representation].append(strs[i])
            else:
                output[representation] = [strs[i]]
        
        return [val for key, val in output.items()]