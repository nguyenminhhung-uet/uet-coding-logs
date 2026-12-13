n = list(map(int, input().split()))
kq = {}
for i in n:
  kq.get(i, 0) += 1
print(int(kq))
  
