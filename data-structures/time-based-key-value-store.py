import math

class TimeMap:

    def __init__(self):
        
        self.data = {}
        self.key = None

    def set(self, key: str, value: str, timestamp: int) -> None: 
        if(self.data.get(key) is not None):
            self.data[key].append((value,timestamp))
        else:
            self.data[key] = [(value, timestamp)]
        # print(f'setting key: {key}, data: {self.data}')

    def get(self, key: str, timestamp: int) -> str:
        self.key = key
        if self.data.get(key) is None:
            return ""
        # if larget than the entire array
        if self.data.get(self.key)[-1][1] <= timestamp:
            return self.data.get(self.key)[-1][0]
        elif self.data.get(self.key)[0][1] > timestamp: #if smaller than the entire array
            return ""

        result = self.binarySearch(0, len(self.data.get(self.key))-1, timestamp)
        # print('result: ', result)
        if result is None or result == "-1":
            return None
        else:
            return self.data.get(key)[result][0]

    def binarySearch(self, start, end, target) -> int:
        middle = (start + end) // 2
        # print(f'start: {start}, end: {end},  middle: {middle}, target: {target}')

        if start > end: 
            return -1

        if start == end and self.data[self.key][start ][1] == target:
            return start
        
        if self.data[self.key][middle ][1] == target:
            return middle # answer found
        
        #start, end next to each other
        if start + 1 == end:
            if self.data[self.key][start ][1] == target:
                return start
            elif self.data[self.key][end ][1] == target:
                return end
            elif self.data[self.key][start ][1] < target and self.data[self.key][end ][1]: 
                return start # returning the lower value since there is no exact match


    # if the target is less than the middle or the greater than the middle
        if self.data[self.key][start ][1] <= target  and target <= self.data[self.key][middle ][1]:
           return self.binarySearch(start, middle, target)
        elif self.data[self.key][middle ][1] <= target and target <= self.data[self.key][end ][1]:
            return self.binarySearch(middle, end, target)
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)