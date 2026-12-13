ds1 = map(int, input().split())
ds2 = map(int, input().split())
dsc = []
for i in ds1:
  if i in ds2 and i not in dsc:
    dsc.append(i)
print(dsc)
    