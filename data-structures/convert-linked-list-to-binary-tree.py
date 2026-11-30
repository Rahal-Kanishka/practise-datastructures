# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:
        # convert the single linked list to an array
        data = []
        # if head is None:
        #     return None

        while head is not None:
            data.append(head.val)
            head = head.next
        # print("data:  ", data)
        # find the middle

        if len(data) == 1:
            return TreeNode(val=data[0])
        if len(data) == 2:
            valu = TreeNode(val=data[0])
            valu.right = TreeNode(val=data[1])
            valu.left = None
            return valu

        return self.buildTree(0, len(data) - 1, data)

    def buildTree(self, start, end, data):
        middle = (start + end) // 2
        # print(f'Start" {start}, middle: {middle}, end: {end}')
        if start == end:
            return TreeNode(val=data[end])
        rootNode = None

        if end < start:
            return None

        rootNode = TreeNode(val=data[middle])

        # print("going left: ", start, middle - 1)
        rootNode.left = self.buildTree(start, middle - 1, data)
        # print("going right: ", middle + 1, end)
        rootNode.right = self.buildTree(middle + 1, end, data)

        return rootNode
