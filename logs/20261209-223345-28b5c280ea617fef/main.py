n = tuple(map(int, input().split()))
k = int(input())
k = k % len(n)
kq = []
kq += (n[k:len(n)])
kq += (n[0:k])
print(tuple(kq))
  

