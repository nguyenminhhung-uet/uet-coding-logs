n = tuple(map(int, input().split()))
k = int(input())
k = k % len(n)
kq = []
for i in range(len(n)):
  kq.append(n[k:len(n)])
  kq.append(n[0:k])
print(tuple(kq))
  

