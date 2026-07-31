import array as arr

li = arr.array("i", [1, 3, 3, 2, 7, 6, 8, 2])
li2 = []
li2.append(li[0])

def bar(n):
    if n == len(li):
        return
    if li[n] > li[n - 1]:
        li2.append(li[n])
    if li[n] <= li[n - 1]:
        li2.append(li[n - 1])
    bar(n + 1)

bar(1)

print(li)
print(li2)