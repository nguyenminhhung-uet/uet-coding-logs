n = input().split()
kq = {}
for i in n:
  k, v = i.split(':')
  kq[k] = kq.get(k, 0) + 'v'
print(kq)
