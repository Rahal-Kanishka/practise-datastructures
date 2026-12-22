class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        #first, saving mappings to a dictionary for quick lookup ( dict [int, set])
        map ={}
        index,j = 0, 0
        for old, new in mappings:
            if old not in map:
                map[old] = set()
            map[old].add(new)
        print(f'map: {map}')
        # then match the each sub against each character in s for possible start of a substring
        count = 0
        k = 0
        while(j < len(s)):
            char = s[j]
            while(index < len(sub)):
                # if count > 0:
                #     print(f'found {chat} in sub {sub[index]}')
                print(f"if {sub[index]} equal {char} is {sub[index] == char}")
                if sub[index] == char:
                    # print(f"equals {sub[index] in map} and {char in map.get(sub[index], [])}")
                    count += 1
                    index += 1
                    break
                elif sub[index] in map and char in map[sub[index]]:
                    # print(f"for {char} in map {sub[index] in map} and {char in map.get(sub[index], [])}")
                    count += 1
                    index += 1
                    break
                else:
                    j -= count # to reset the progress on S after failure
                    count = 0
                    index = 0 # reset count and the sub string starting point
                    break
            print(f'{char} with count: {count}')
            if count == len(sub):
                return True
            j += 1
        return False