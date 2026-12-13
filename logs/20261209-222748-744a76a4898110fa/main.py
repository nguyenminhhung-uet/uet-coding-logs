n = tuple(map(int, input().split()))
k = int(input())
k = k % len(n)
kq = []
for i in range(len(n)):
  u = n.pop(n[0:k])
  n.append(u)
print(n)
