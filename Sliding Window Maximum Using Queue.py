
from collections import deque

def sliding_max(arr, k):
    q = deque()
    result = []

    for i in range(len(arr)):

        # Remove elements outside the window
        if q and q[0] <= i - k:
            q.popleft()

        # Remove smaller elements
        while q and arr[q[-1]] <= arr[i]:
            q.pop()

        q.append(i)

        # Store maximum
        if i >= k - 1:
            result.append(arr[q[0]])

    return result


arr = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3

print(sliding_max(arr, k))
