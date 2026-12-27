class Solution {
    public int[][] kClosest(int[][] points, int k) {
        Queue<double[]> minHeap = new PriorityQueue<>((a, b) -> Double.compare(a[0], b[0]));

        for (int i = 0; i < points.length; i++) {
            int[] pt = points[i];
            double dist = Math.sqrt(Math.pow(pt[0], 2) + Math.pow(pt[1], 2)) * -1;
            double[] obj = {dist, i};
            minHeap.add(obj);
            if (minHeap.size() > k) {
                minHeap.poll();
            }
        }

        int[][] res = new int[k][2];
        for (int i = 0; i < k; i++) {
            int idx = (int) minHeap.poll()[1];
            res[i] = points[idx];
        }
        return res;
    }
}
