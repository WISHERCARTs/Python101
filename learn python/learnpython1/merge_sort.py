def merge_sort(A):
    if len(A) > 1:
        mid = len(A) // 2
        left = A[:mid]
        right = A[mid:]

        merge_sort(left)
        merge_sort(right)

        i = j = k = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                A[k] = left[i]
                i += 1
            else:
                A[k] = right[j]
                j += 1
            k += 1

        while i < len(left):
            A[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            A[k] = right[j]
            j += 1
            k += 1


data = [4,5,7,9,23,56,23,56,43,43,43,65,62,32,54,5,45,7,6,63,474,43,3,34,343,3,4,]

# ตัวอย่างการใช้งาน
merge_sort(data)
print(data)  # [1, 2, 5, 5, 6, 9]