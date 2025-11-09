import os

def queue():
    q = []
    while True:
        os.system('clear')
        print("QUEUE\n[1] Enqueue\n[2] Dequeue\n[3] Display\n[4] Show Size\n[5] Back")
        c = input("Enter Choice: ")
        if c == "1":
            e = input("Enter element: ")
            q.append(e)
        elif c == "2":
            if q:
                print(f"Dequeued: {q.pop(0)}")
                input("Press Enter...")
            else:
                print("Queue is empty.")
                input("Press Enter...")
        elif c == "3":
            print("Queue:", q if q else "Empty")
            input("Press Enter...")
        elif c == "4":
            print(f"Queue Size: {len(q)}")
            input("Press Enter...")
        elif c == "5":
            break
        else:
            input("Invalid. Press Enter...")

def stack():
    s = []
    while True:
        os.system('clear')
        print("STACK\n[1] Push\n[2] Pop\n[3] Display\n[4] Show Size\n[5] Back")
        c = input("Enter Choice: ")
        if c == "1":
            e = input("Enter element: ")
            s.append(e)
        elif c == "2":
            if s:
                print(f"Popped: {s.pop()}")
                input("Press Enter...")
            else:
                print("Stack is empty.")
                input("Press Enter...")
        elif c == "3":
            print("Stack:", s if s else "Empty")
            input("Press Enter...")
        elif c == "4":
            print(f"Stack Size: {len(s)}")
            input("Press Enter...")
        elif c == "5":
            break
        else:
            input("Invalid. Press Enter...")

import os

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def delete(self, data):
        current = self.head
        prev = None
        while current:
            if current.data == data:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return True
            prev = current
            current = current.next
        return False

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements) if elements else "Empty"

    def size(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count


def linkedList():
    ll = LinkedList()
    while True:
        os.system('clear')
        print("LINKED LIST\n[1] Insert\n[2] Delete\n[3] Display\n[4] Show Size\n[5] Back")
        c = input("Enter Choice: ")
        if c == "1":
            e = input("Enter element: ")
            ll.insert(e)
        elif c == "2":
            if ll.head:
                e = input("Enter element to delete: ")
                if ll.delete(e):
                    print(f"Deleted: {e}")
                else:
                    print("Element not found.")
                input("Press Enter...")
            else:
                print("List is empty.")
                input("Press Enter...")
        elif c == "3":
            print("Linked List:", ll.display())
            input("Press Enter...")
        elif c == "4":
            print(f"Linked List Size: {ll.size()}")
            input("Press Enter...")
        elif c == "5":
            break
        else:
            input("Invalid. Press Enter...")

def array():
    a = []
    while True:
        os.system('clear')
        print("ARRAY\n[1] Insert\n[2] Delete\n[3] Display\n[4] Show Size\n[5] Back")
        c = input("Enter Choice: ")
        if c == "1":
            e = input("Enter element: ")
            a.append(e)
        elif c == "2":
            if a:
                e = input("Enter element to delete: ")
                if e in a:
                    a.remove(e)
                else:
                    print("Element not found.")
                    input("Press Enter...")
            else:
                print("Array is empty.")
                input("Press Enter...")
        elif c == "3":
            print("Array:", a if a else "Empty")
            input("Press Enter...")
        elif c == "4":
            print(f"Array Size: {len(a)}")
            input("Press Enter...")
        elif c == "5":
            break
        else:
            input("Invalid. Press Enter...")

def main():
    running = True
    while running:
        os.system('clear')
        print("========================\nData Structure Program!\n========================\n[1]Array\n[2]Linked List\n[3]Stack\n[4]Queue\n[5]Exit\n", end="")
        choice = input("Enter Choice: ")
        if choice == "1":
            array()
        elif choice == "2":
            linkedList()
        elif choice == "3":
            stack()
        elif choice == "4":
            queue()
        elif choice == "5":
            os.system('clear')
            print("Thanks For Using the program!")
            running = False
        else:
            input("Invalid Input. Press Enter...")

if __name__ == "__main__":
    main()
