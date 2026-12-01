class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.nums = nums
        #sort the array in descending order (highest in the begining)
        self.nums = self.nums.sort(reverse=True)
        #slice it by the K
        self.nums = nums[:k]
        # print('after shorted and sliced: ', self.nums)

    def add(self, val: int) -> int:
        # print('add: ', val, ', nums: ', self.nums, ', k:', self.k)
        
        
        #check if incomig vlaue is smaller, if yes discard
        if self.isFull() and val < self.nums[-1]:
            # print('is full and low val')
            return self.returnK()
        
        #otherwise add to the array and then return the K
        for i in range(len(self.nums)):
            if self.nums[i] <= val:
                # inserted = True
                self.nums.insert(i, val)
                # print('val inserted: ', self.nums)
                # if array is more than full
                if len(self.nums)> self.k:
                    self.nums = self.nums[:self.k]
                    # print('after removing extra: ', self.nums)
                    return self.nums[self.k-1]
                else:
                    return self.nums[self.k-1]

        #  the code didnt exit that means valu is not inserted
        if self.isFull() == False:
            self.nums.append(val)
            return self.returnK()

        #
        # if found is False:
        #     return nums[k]

    def returnK(self) -> int:
        if len(self.nums) >= self.k:
            return self.nums[self.k-1]
        else:
            return self.nums[-1]


    def isFull(self) -> bool:
        return len(self.nums) >= self.k



        


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)