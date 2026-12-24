class Solution {
    public int longestConsecutive(int[] nums) {
        Set<Integer> set = new HashSet<>();
        for (int num : nums ) {
            set.add(num);
        }
        int max = 0;
        for (int num : set) { // this will cause TLE if we just loop the array as there can be many duplicated elements
            if (!set.contains(num - 1)) {
                int local = 1;
                while (set.contains(num + local)) {
                    local++;
                }
                max = Math.max(max, local);
            }
        }

        return max;
    }
}
