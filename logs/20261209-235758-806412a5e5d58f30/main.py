n = list(map(int, input().split()))
k = int(input())
kq = []
for i in range(len(n)):
  for j in range(i + 1, len(n)):
    if k == n[i] + n[j] and (n[i], n[j]) not in kq:
      kq.append((n[i], n[j]))
kq = kq.sort()
print(kq)
  
  