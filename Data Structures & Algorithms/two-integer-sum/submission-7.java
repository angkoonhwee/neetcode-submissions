class Solution {
    public int[] twoSum(int[] nums, int target) {
        HashMap<Integer,Integer> resMap = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            int toFind = target - nums[i];
            if (resMap.containsKey(toFind)) {
                return new int[]{resMap.get(toFind), i};
            }
            resMap.put(nums[i], i);
        }
        return null;
    }
}
