def next_greater(arr):
    n = len(arr)
    result = [-1] * n

    for i in range(n):
        for j in range(1, n):
            index = (i + j) % n

            if arr[index] > arr[i]:
                result[i] = arr[index]
                break

    return result


arr = [1, 2, 1]
print(next_greater(arr))