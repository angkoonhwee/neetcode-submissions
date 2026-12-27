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
            // remaining list size is dynamic
            // find the second last node; set second last node's next to null
            // get the last node
            ListNode secondLast = curr;
            while (secondLast.next != null && secondLast.next.next != null) {
                secondLast = secondLast.next;
            }
            if (secondLast.next == null) break;
            ListNode last = secondLast.next;
            secondLast.next = null;
            // link curr node and current last node
            ListNode temp = curr.next;
            curr.next = last;
            last.next = temp;
            // set curr node to current last node
            curr = temp;
        }
    }
}
