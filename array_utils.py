def search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def sort(arr):
    for i in range(len(arr)):
        min_index = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

def filter_even(arr):
    result = []
    for i in range(len(arr)):
        if arr[i] % 2 == 0:
            result.append(arr[i])
    return result