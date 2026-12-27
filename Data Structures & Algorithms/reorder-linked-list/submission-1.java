/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */

class Solution {
    public void reorderList(ListNode head) {
        ListNode curr = head;

        while (curr != null) { 
            ListNode secondLast = curr;
            while (secondLast.next != null && secondLast.next.next != null) {
                secondLast = secondLast.next;
            }
            if (secondLast.next == null) break;
            ListNode last = secondLast.next;
            secondLast.next = null;
            ListNode temp = curr.next;
            curr.next = last;
            last.next = temp;
            curr = temp;
        }
    }
}
