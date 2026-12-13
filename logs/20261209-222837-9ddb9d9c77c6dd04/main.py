n = tuple(map(int, input().split()))
k = int(input())
k = k % len(n)
kq = list(n)
for i in range(len(kq)):
  u = kq.pop(kq[0:k])
  kq.append(u)
print(kq)
