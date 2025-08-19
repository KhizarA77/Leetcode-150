class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        int n = nums.size();
        vector<int> ans(n, 1); 
        int prefix_prod = nums[0];
        
        for (int i = 1; i<n; i++) {
            ans[i] = ans[i] * prefix_prod;
            prefix_prod = prefix_prod * nums[i];
        }
        int post_prod = nums[n-1];
        for (int i = n-2; i>=0; i--) {
            ans[i] = ans[i] * post_prod;
            post_prod *= nums[i];
        }

        return ans;
    }
};