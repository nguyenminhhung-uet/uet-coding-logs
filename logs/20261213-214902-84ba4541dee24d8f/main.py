ds = eval(input().split())
x = int(input())
dsm = {}
for k, v in ds.items():
  if v > x:
    dsm.append(v)
print(dsm)
    
