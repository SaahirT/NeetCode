class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        new_nums = sorted(set(nums))
        current_count = 0
        longest_count = 0
        i = 0
        prev = 0
        for num in new_nums:
            if i == 0:
                i = 1
            else:
                if num == prev + 1:
                    current_count += 1
                else:
                    current_count = 0

                if current_count > longest_count:
                    longest_count = current_count
            prev = num
        return longest_count + 1