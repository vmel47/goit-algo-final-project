class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def print_list(self):
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))

    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def get_middle(self, head):
        if head is None:
            return head

        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        return slow

    def merge_sort(self, head):
        if head is None or head.next is None:
            return head

        middle = self.get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        left = self.merge_sort(head)
        right = self.merge_sort(next_to_middle)

        return sorted_merge(left, right)


def sorted_merge(a, b):
    if a is None:
        return b
    if b is None:
        return a

    if a.data <= b.data:
        result = a
        result.next = sorted_merge(a.next, b)
    else:
        result = b
        result.next = sorted_merge(a, b.next)

    return result


def merge_sorted_lists(list1, list2):
    merged = LinkedList()
    merged.head = sorted_merge(list1.head, list2.head)
    return merged


if __name__ == "__main__":
    first_list = LinkedList()
    first_list.insert_at_beginning(5)
    first_list.insert_at_beginning(10)
    first_list.insert_at_beginning(15)
    first_list.insert_at_end(20)
    first_list.insert_at_end(25)

    print("Зв'язний список:")
    first_list.print_list()

    first_list.reverse()
    print("Після реверсування:")
    first_list.print_list()

    first_list.head = first_list.merge_sort(first_list.head)
    print("Відсортований список:")
    first_list.print_list()

    second_list = LinkedList()
    second_list.insert_at_beginning(3)
    second_list.insert_at_beginning(30)
    second_list.insert_at_beginning(7)

    second_list.head = second_list.merge_sort(second_list.head)

    merged_list = merge_sorted_lists(first_list, second_list)
    print("Відсортований та об'єднаний список:")
    merged_list.print_list()
