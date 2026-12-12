class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        // Sort in ascending order so that the smallest and largest
        // elements are easy to access from both ends of the array.
        sort(nums.begin(), nums.end());

        int n = nums.size();

        // Two smallest values (could be large negatives, whose product is positive).
        long long smallFirst = nums[0];
        long long smallSecond = nums[1];

        // Two largest values.
        long long largeFirst = nums[n - 2];
        long long largeSecond = nums[n - 1];

        // Constant scaling factor preserved from the original logic.
        const long long scale = 100000;

        // Compare the candidate products and return the maximum.
        return max({smallFirst * smallSecond * scale,
                    largeFirst * largeSecond * scale,
                    -smallFirst * largeSecond * scale});
    }
};
