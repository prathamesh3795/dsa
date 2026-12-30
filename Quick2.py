def quick_sort(a):
    if len(a) <= 1:
        return a

    pivot = a[0]
    left = []
    right = []

    for i in a[1:]:
        if i > pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)


n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    a.append(int(input("Enter element: ")))

print("Sorted array:", quick_sort(a))