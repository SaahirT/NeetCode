class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        # figure out the shorter word
        # iterate through the shorter word
        # add word1 then word2 of i
        # after for loop, add the rest of the longer word

        if len(word1) > len(word2):
            shortest_length = len(word2)
            res = ""
            for i in range(0, shortest_length):
                res += word1[i]
                res += word2[i]
            res += word1[shortest_length:len(word1)]
        else:
            shortest_length = len(word1)
            res = ""
            for i in range(0, shortest_length):
                res += word1[i]
                res += word2[i]
            res += word2[shortest_length:len(word2)]

        return res