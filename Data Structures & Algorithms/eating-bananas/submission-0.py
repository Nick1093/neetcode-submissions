class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        min_hours = float("inf")

        def attempt(number):
            hours = 0
            for pile in piles:
                hours += math.ceil(pile / number)
            
            return hours <= h

        while l <= r: 
            mid = (r + l) // 2
            print(mid)

            if attempt(mid):
                min_hours = min(min_hours, mid)
                r = mid - 1
            else:
                l = mid + 1
            
        return min_hours

        
        

        ''' 
        how does the math work? 
        if there are x bananas, and y hours
        first the number of piles MUST be lower or equal to the number of piles

        we don't care how fast we just see if we can so why dont we just take x / some arbitrary z such that its < 9

        so for example 1: 10/2 = 5 hours

        where z can't be greater than the largest pile

        whats a counter example?
    
        can k be a non whole number? probably 

        62 / 4 = 16 an hour at least

        this tells us how much we have to eat an hour at least
        but the piles have uneven numbers, so its about how many hours it takes for each pile at 

        16 hours 
        2, 1, 2, 1

        20

        what if i sorted it? 62/4 = 16 
        25, 23, 10, 4
        and try keep going left till i cant

        lets try an arbitrary example
        42 + 81 123/6= 21 
        6, 13, 8, 15, 81: 6

        81, 15, 13, 8, 6
        3, 

        is there a way to store for each number how many hours it would take to eat all piles before it? 

        5, 7, 9, 12
        now incrementally, how much can I add to make it more efficient?

        the upper bound is max(piles) and the lower is 1, so we can binary search to find k 
        '''