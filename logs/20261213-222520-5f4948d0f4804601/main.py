n = list(map(int, input().split()))
dai = len(n)
tang = True
giam = True
for i in range(dai - 1):
    if n[i] <= n[i + 1]:
      giam = False
    elif n[i] >= n[i + 1]:
      tang = False
if tang:
  print("Tang")
elif giam:
  print("Giam")
else:
  print("Vo danh")
       
  