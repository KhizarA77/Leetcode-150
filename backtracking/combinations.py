class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:

        res = []
        
        def dfs(i, curr_arr):

            if len(curr_arr) == k:
                res.append(list(curr_arr))
                return
            if i > n:
                return
            # Take i
            curr_arr.append(i)
            dfs(i+1, curr_arr)
            # Don't
            curr_arr.pop()
            dfs(i+1, curr_arr)
            return

            

        dfs(1, [])
        return res

        