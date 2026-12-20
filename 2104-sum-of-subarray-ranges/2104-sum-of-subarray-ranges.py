class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        """
        Calculate the sum of ranges for all subarrays.
        Range of a subarray = max(subarray) - min(subarray)
      
        Args:
            nums: List of integers
          
        Returns:
            Sum of all subarray ranges
        """
        total_range_sum = 0
        array_length = len(nums)
      
        # Iterate through all possible starting positions of subarrays
        for start_index in range(array_length - 1):
            # Initialize min and max with the starting element
            current_min = nums[start_index]
            current_max = nums[start_index]
          
            # Extend the subarray by including elements one by one
            for end_index in range(start_index + 1, array_length):
                # Update min and max values for current subarray
                current_min = min(current_min, nums[end_index])
                current_max = max(current_max, nums[end_index])
              
                # Add the range of current subarray to total sum
                # Range = max - min for subarray from start_index to end_index
                total_range_sum += current_max - current_min
      
        return total_range_sum
