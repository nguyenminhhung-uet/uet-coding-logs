n = list(map(int, input().split()))
dai = len(n)
tang = True
giam = True
for i in range(dai):
  for j in range(i + 1, dai):
    if n[i] <= n[j]:
      giam = False
      break
    elif n[i] >= n[j]:
      tang = False
      break
if tang:
  print("Tang")
elif giam:
  print("Giam")
else:
  print("Vo danh")
       
  