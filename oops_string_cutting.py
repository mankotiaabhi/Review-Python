class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class CircularLL:

    @staticmethod
    def insert_node(head_ref, data):
        head = head_ref
        temp = Node(data)

        if head is None:
            temp.next = temp
            return temp

        temp1 = head
        while temp1.next != head:
            temp1 = temp1.next

        temp1.next = temp
        temp.next = head

        return head

    @staticmethod
    def delete(head_ref, curr, prev):
        if curr == head_ref:
            temp = head_ref
            while temp.next != head_ref:
                temp = temp.next

            head_ref = curr.next
            temp.next = head_ref
            return head_ref, head_ref

        prev.next = curr.next
        return head_ref, prev.next

    @staticmethod
    def delete_k(head_ref, k):
        if head_ref is None:
            return None

        curr = head_ref
        res = ""

        while curr.next != curr:

            prev = None
            for _ in range(k - 1):
                prev = curr
                curr = curr.next

            res += curr.val
            head_ref, curr = CircularLL.delete(head_ref, curr, prev)

        res += curr.val
        return res


def string_cutting(string, k):
    head = None

    for char in string:
        head = CircularLL.insert_node(head, char)

    return CircularLL.delete_k(head, k)


if __name__ == "__main__":
    print(string_cutting("GOAT", 3))
    print(string_cutting("GOAT", 2))
    print(string_cutting("COW", 2))
