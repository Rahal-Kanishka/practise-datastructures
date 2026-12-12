class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        map = {}

        # find the number and replace
        #store number position in a hashmap
        #update array and also the shamap after replace

        for  ind, item in enumerate(nums):
            map[item] = ind
        # print(f'map: ', map)
        for x in operations:
            find = x[0]
            replace = x[1]

            index = int(map.get(find)) # always find the number, ignore -1
            nums[index] = replace
            # print(f'nums: {nums}, find: {find}, replacing index: {index}')
            #update map
            map[replace] = index

        return nums