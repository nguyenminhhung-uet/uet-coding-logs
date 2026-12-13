n = input().split()
a = {}
for i in range(len(n), 2):
  j = i + 1
  a[n[j]] = n[i]
print(a)