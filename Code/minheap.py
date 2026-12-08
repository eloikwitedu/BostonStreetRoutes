class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, priority, item):
        H = self.heap

        H.append((priority, item))
        i = len(H) - 1

        while i > 0:
            parent = (i - 1) // 2

            if H[parent][0] <= H[i][0]:
                break

            H[parent], H[i] = H[i], H[parent]

            i = parent

        self.heap = H

    def extract_min(self):
        H = self.heap

        if len(H) == 0:
            return None

        minimum = H[0]
        last = H.pop()

        if len(H) > 0:
            H[0] = last
            i = 0

            while True:
                left = 2 * i + 1
                right = 2 * i + 2
                smallest = i

                if (left < len(H)) and (H[left][0] < H[smallest][0]):
                    smallest = left
                if (right < len(H)) and (H[right][0] < H[smallest][0]):
                    smallest = right
                if smallest == i:
                    break

                H[i], H[smallest] = H[smallest], H[i]
                i = smallest

        self.heap = H
        return minimum

    def peek_priority(self):
        return self.heap[0][0] if self.heap else float("inf")

    def is_empty(self):
        return len(self.heap) == 0
