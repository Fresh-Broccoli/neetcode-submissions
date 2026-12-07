class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        High level idea is to create a "value" of each string inside strs
        where "act" and "cat" can map to the same value. Then, we will use
        a dictionary where that mapped value is the key, and the value is
        a list of relevant strings inside strs.
        1. Create a list for each string in strs
        2. Create a dictionary to keep track of a
        3. Each list has a fixed length of 26, where index 0 corresponds
            to "a", and index 25 corresponds with "z"
        4. Iterate through strs, populate corresponding lists with counts
            of each letter
        5. After populating the list, update the dictionary
        """
        #list_representation = [[0]*26 for _ in range(len(strs))]
        string_representation_index_tracker = {}

        # Iterate through strs to convert string to list
        for i, string in enumerate(strs):
            list_representation = [0 for _ in range(26)]
            for letter in string:
                list_representation[ord(letter)-ord("a")] += 1
            key = "-".join([str(l) for l in list_representation])
            if key in string_representation_index_tracker:
                string_representation_index_tracker[key].append(string)
            else:
                string_representation_index_tracker[key] = [string]
        #return [values for key, values in string_representation_index_tracker.values()]
        return list(string_representation_index_tracker.values())