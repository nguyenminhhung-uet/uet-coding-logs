ds = input().split()
x = int(input())
d = {}
dsm = {}
for i in range(0, len(ds), 2):
  d[ds[i]] = int(ds[i + 1])
for k, v in ds.items():
  if v > x:
    dsm[k] = v
print(dsm)
    
