n = list(map(int, input().split()))
k = int(input())
kq = []
for i in range(len(n)):
  for j in range(i + 1, len(n)):
    if k == n[i] + n[j]:
      kq.append((n[i], n[j]))
print(kq)
  
  