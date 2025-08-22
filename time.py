n = int(input())
lst = list(map(int,input().split(',')))
m = max(lst)
while m in lst:
    lst.remove(m)
if lst:
    print(max(lst))



