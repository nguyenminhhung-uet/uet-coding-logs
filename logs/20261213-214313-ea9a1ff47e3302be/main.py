ds1 = list(map(int, input().split()))
ds2 = list(map(int, input().split()))
dsc = []
for i in ds1:
  if ds1 != [] and ds2 != []:
    if i in ds2 and i not in dsc:
      dsc.append(i)
print(dsc)
    