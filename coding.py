class Solution:
    def max_subarray(self, nums):
        # Initialize max sum with 1st element
        max_sum = nums[0]
        current_sum = 0
        for num in nums:
            if current_sum < 0:
                current_sum = 0
            current_sum += num
            max_sum = max(max_sum, current_sum)
        return max_sum
#example usage
if __name__ == "__main__":
    nums = [-2, 3, 5, -1, 7, 9, 2, 0]
    sol = Solution()
    print("Maximum surray sum: ", sol.max_subarray(nums))
    