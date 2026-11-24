class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''
        the start of a sequence is that where it -1 does not exist in the array

        when we have a start 
        - we can iterate until we cant and pop from the set 

        at each number, first we check if its in the set, if it is, we check if its the start 
            - if it is, iterate and pop until cant find then update largest
            - if not, then we move to the next, we know this is not a starter number but could be a later one

        '''
        if not nums:
            return 0

        unique_numbers = set(nums)

        largest = -1

        for num in nums:
            if num in unique_numbers:
                if num - 1 not in unique_numbers:
                    next = num + 1
                    curr = 1
                    while next in unique_numbers:
                        unique_numbers.remove(next)
                        curr += 1
                        next += 1
                    largest = max(largest, curr)
                    unique_numbers.remove(num)

        return largest if largest != -1 else 1


        