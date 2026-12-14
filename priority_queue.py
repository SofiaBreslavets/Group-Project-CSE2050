class PriorityQueueEmptyError(IndexError, RuntimeError):
    """Exception raised when an operation requires a non-empty priority queue."""


class PriorityEntry:
    def __init__(self, item, priority, sequence=0):
        """ Initializes a Priority Entry with an item, priority, and sequence number"""
        self.item = item
        self.priority = priority
        self.sequence = sequence

    def __lt__(self, other):
        """ Compares two entries based on priority and sequence number.
        Returns true if self is less than others, False otherwise"""
        if self.priority != other.priority:
            return self.priority < other.priority

        return self.sequence < other.sequence


class HeapPriorityQueue:
    def __init__(self):
        """ Initializes a Heap Priority Queue with an empty heap and counter for the sequence number"""
        self.heap = []
        self.counter = 0

    def insert(self, item, priority):
        """ Inserts an item into a priority queue based on the given priority"""
        if type(priority) is not int or priority not in (1, 2, 3):
            raise ValueError("Priority must be 1, 2, or 3")

        entry = PriorityEntry(item, priority, self.counter)
        self.counter += 1

        self.heap.append(entry)

        index = len(self.heap) - 1

        """ Upheap"""

        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] < self.heap[parent]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent],
                    self.heap[index]
                )
                index = parent
            else:
                break

    def find_min(self):
        """ Returns the item with the minimum priority queue without removing it. Raises an error if queue is empty"""
        if self.is_empty():
            raise PriorityQueueEmptyError("Priority queue is empty")

        return self.heap[0].item

    def remove_min(self):
        """ Removes the item with the minimum priority from the queue. Raises an error if queue is empty"""
        if self.is_empty():
            raise PriorityQueueEmptyError("Priority queue is empty")

        minimum = self.heap[0].item

        last = self.heap.pop()

        if len(self.heap) > 0:
            self.heap[0] = last

            index = 0
            size = len(self.heap)

            while True:
                left = 2 * index + 1
                right = 2 * index + 2
                smallest = index

                if ( left < size and self.heap[left] < self.heap[smallest] ):
                    smallest = left

                if ( right < size and self.heap[right] < self.heap[smallest] ):
                    smallest = right

                if smallest == index:
                    break

                self.heap[index], self.heap[smallest] = (self.heap[smallest], self.heap[index] )

                index = smallest

        return minimum

    def __len__(self):
        """ Returns the number of items in the queue"""
        return len(self.heap)

    def is_empty(self):
        """ Returns True if the queue is empty, False otherwise"""
        return len(self.heap) == 0
