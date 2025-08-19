class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:

        res = []
        n = len(candidates)
        
        def backtrack(i, curr_arr, curr_sum):
            if i >= n:
                return
            if curr_sum > target:
                return
            if curr_sum == target:
                res.append(list(curr_arr))
                return
            # Take candidates[i] or don't
            sum = curr_sum + candidates[i]
            curr_arr.append(candidates[i])
            backtrack(i, curr_arr, sum)

            # Don't: Never take it
            curr_arr.pop()
            backtrack(i+1, curr_arr, curr_sum)
            
            

            
        backtrack(0, [], 0)
        return res

                
                