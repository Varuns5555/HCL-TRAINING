def sliding_max(arr, k):
    result = []

    for i in range(len(arr) - k + 1):
        window = arr[i:i+k]
        maximum = max(window)
        result.append(maximum)

    return result


arr = [1, 3, -1, -3, 5, 3, 6, 7]
k = 4

print(sliding_max(arr, k))