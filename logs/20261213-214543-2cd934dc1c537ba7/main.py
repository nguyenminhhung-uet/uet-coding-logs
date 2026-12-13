ds1 = list(map(int, input().split()))
try:
  ds2 = list(map(int, input().split()))
except EOFError:
  ds2 = []
dsc = []
for i in ds1:
    if i in ds2 and i not in dsc:
      dsc.append(i)
print(dsc)
    