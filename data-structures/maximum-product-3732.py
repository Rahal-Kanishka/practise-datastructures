class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # only one replacement allowed
        # count zeros and negatives
        #nums can be a long array
        #largetst ignore the sign
        i , negatives, zeros, smalles_index, smallest, abs_largest, abs_largest_index  = 0, 0, 0, -1, nums[0], nums[0], -1
        # hisghest posivie number
        positive_largest , positive_largest_index = nums[0], -1
        abs_smallest, abs_smalles_index = nums[0], -1

        while i < len(nums):
            if nums[i] < 0:
                negatives += 1
            if nums[i] == 0:
                zeros += 1
            if nums[i] <smallest:
                smallest = nums[i]
                smalles_index = i
            if abs(nums[i]) >abs_largest:
                abs_largest =abs(nums[i])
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

        # if odd number of negatives or no negatives or 1
        if negatives==0 or zeros==1:
            #all positive then replace the smallest
            nums[smalles_index] = 10**5
            return nums[0] * nums[1] * nums[2]
        if negatives % 2 == 1 or negatives == 0 or zeros ==1:
            # replace the smallest number
            nums[smalles_index] = 10**5
            return nums[0] * nums[1] * nums[2]
        elif negatives % 2 == 0:
            # negatives cancel out
            # replace the most lowest with - 10**5
            nums[smalles_index] = 10**5
            return nums[0] * nums[1] * nums[2]


        
        # elif negatives % 2 == 0 or negatives ==0:
        #     #all positive or odd number of then replace the smallest
        #     nums[smalles_index] = 10**5
        #     return nums[0] * nums[1] * nums[2]
        # else:
        #     #all positive then replace the smallest
        #     nums[smalles_index] = 10**5
        #     return nums[0] * nums[1] * nums[2]
        return 0