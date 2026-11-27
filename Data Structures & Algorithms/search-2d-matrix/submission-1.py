class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        '''
        binary searching a 2d grid? 
        where we're dealing with  start, end for each row

        '''

        all_numbers = [num for row in range(len(matrix)) for num in matrix[row]]

        # binary search
        l, r = 0, len(all_numbers) - 1

        while l <= r:
            mid = (l + r) // 2

            if target == all_numbers[mid] or target == all_numbers[r] or target == all_numbers[l]:
                return True
            elif target < all_numbers[mid]:
                r = mid - 1
            else:
                l = mid + 1
        
        return False
