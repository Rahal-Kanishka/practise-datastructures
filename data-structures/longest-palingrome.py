class Solution:
    def longestPalindrome(self, s: str) -> str:
        #two loops and the last loop checking againt a palingrome count
        max_count= 0
        count = 0
        i = 0
        j=0
        maxX = maxY = 0
        if s is None:
            return None
        
        while(i< len(s)):
            j = i +1
            count = 0
            while(j < len(s)):
                # check for palingrome and if yes take the length
                #start letter should match the last letter to be a palingrome
                if(s[i] == s[j]):
                    #possibility of a palingrome
                    x = i
                    y = j
                    count = 0
                    while(x <= y and s[x] == s[y]):   
                        x += 1
                        y -= 1
                    if x > y: #if palingrome is complete then x, y cross over
                        count = (j-i)
                    if count > max_count:
                        maxX = i
                        maxY = j
                        max_count = count
                        print('found the longest palingrome: ', s[maxX:maxY+1], count)
                j += 1 # looking for more longer palingrome
            # check for palingromes after the loop ends
            
            i += 1
        return s[maxX:maxY+1] 


    
    def longestPalindromeNew(self, s: str) -> str:
        """
        Instead of O(n**3) with help I have implemented a better solition where we only scans for the avaialble middles (starting points for palingromes)
        that way we save big amount of comparisons achieving O(n**2).
          """
        i = 0
        longest = ''
        max = 0
        def grow_from_mirror(left, right):
            while(left >= 0 and right < len(s) and s[left] == s[right]):
                left -=1
                right += 1
            return s[left +1 : right]

        while(i<len(s)):
        
            odd_string = grow_from_mirror(i, i)
            even_string = grow_from_mirror(i, i+1) #since there is not middle

            for item in (odd_string, even_string):

                if len(longest) < len(item):
                    longest = item
            i+=1


        return longest