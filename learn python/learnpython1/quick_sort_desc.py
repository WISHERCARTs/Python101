def quick_sort_desc(A):
    if len(A) <= 1:
        return A
    pivot = A[-1]  # หรือสุ่มก็ได้
    left = [x for x in A[:-1] if x > pivot]   # จาก x < pivot → x > pivot
    equal = [x for x in A if x == pivot]
    right = [x for x in A[:-1] if x < pivot]  # จาก x > pivot → x < pivot

    return quick_sort_desc(left) + equal + quick_sort_desc(right)


A = [5, 3, 8, 6, 2, 7, 4, 1]
print(quick_sort_desc(A))
