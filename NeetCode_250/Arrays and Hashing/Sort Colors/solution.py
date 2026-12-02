class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        red_count = nums.count(0)
        white_count = nums.count(1)
        blue_count = nums.count(2)

        red_list = [0] * red_count
        white_list = [1] * white_count
        blue_list = [2] * blue_count

        res = red_list + white_list + blue_list
        for i in range(len(res)):
            nums[i] = res[i]