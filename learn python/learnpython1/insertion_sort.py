def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# ตัวอย่างการใช้งาน
data = [5, 2, 9, 1, 5, 6]
insertion_sort(data)
print(data)  # [1, 2, 5, 5, 6, 9]