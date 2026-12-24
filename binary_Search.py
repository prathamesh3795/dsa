def Bubble_Sort(a):
    n = len(a)

    for i in range(n):
        for j in range(n-i-1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]


def Binary_Search(a, key):
    low = 0
    high = len(a)-1
    flag = 0

    while low <= high:
        mid = (low + high)//2

        if a[mid] == key:
            flag = 1
            break
        elif a[mid] < key:
            low = mid+1
        else:
            high = mid-1

    if flag == 1:
        print("Found")
    else:
        print("Not Found")


n = int(input("Enter number of elements: "))
a = []

for i in range(n):
    x = int(input("Enter element: "))
    a.append(x)

Bubble_Sort(a)
print("Sorted array:", a)

key = int(input("Enter element to search: "))
Binary_Search(a, key)