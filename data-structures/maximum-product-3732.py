class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # only one replacement allowed
        # count zeros and negatives
        #nums can be a long array
        #largetst ignore the sign
        i , negatives, zeros, smalles_index, smallest, abs_largest, abs_largest_index  = 0, 0, 0, 0, nums[0], nums[0], 0
        # hisghest posivie number
        positive_largest , positive_largest_index = nums[0], -1
        abs_smallest, abs_smalles_index = abs(nums[0]), 0
        abs_second_largest, abs_second_largest_index = (nums[0]), 0
        j = 0
        third = 0

        def multiply_list(data_list):
                    total = 1
                    for item in data_list:
                        total *= item
                    return total

        while i < len(nums):
            if nums[i] < 0:
                negatives += 1
            if nums[i] == 0:
                zeros += 1
            if nums[i] <smallest:
                smallest = nums[i]
                smalles_index = i
            if abs(nums[i]) > abs(abs_largest):
                abs_largest = (nums[i])
                abs_largest_index = i
            if abs(nums[i]) < abs_smallest:
                abs_smallest =abs(nums[i])
                abs_smalles_index = i
            if nums[i] > positive_largest:
                positive_largest = nums[i]
                positive_largest_index = i
            i += 1
        
        if zeros > 1:
            return 0
        # find the next best abs largest item
        while(j < len(nums)):
            if abs(nums[j]) > abs(nums[abs_second_largest_index]) and abs(nums[abs_second_largest_index]) < abs(abs_largest) and abs_largest != (nums[j]) and nums[j] != 0:
                abs_second_largest   = (nums[j])
                abs_second_largest_index = j       
            j += 1          

        # deciding the third based on sign
        if nums[abs_largest_index] > 0 and nums[abs_second_largest_index] > 0:
            third = 10**5
        elif nums[abs_largest_index] < 0 and nums[abs_second_largest_index] < 0:
            third = 10**5
        else:
            third = -(10**5)
        
        print(f'numbers: {nums[abs_largest_index]}, {nums[abs_second_largest_index]}, {third}')

        return nums[abs_largest_index] * nums[abs_second_largest_index] * third

        