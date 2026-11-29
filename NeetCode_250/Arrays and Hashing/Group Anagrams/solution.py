class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        unique_counts = defaultdict(list)# {[counts]: ["act", "cat"]} --- default dict makes it so that if a key doesn't exist, it auto gets added as a list
        for s in strs:
            counts = [0] * 26 # each index in counts is a letter of the alphabet, and the value is the count of that letter in s
            for c in s:
                num = ord(c) - ord("a") # convert c into a num (0-25 = a-z)
                counts[num] += 1 # increment that index by 1
            unique_counts[tuple(counts)].append(s) # can't have dict as key, so cast a tuple -- cause of default dict, append auto adds to or creates value

        output = []
        # iterate through unique_counts, and append each value array to output
        for k in unique_counts:
            output.append(unique_counts[k])
        return output