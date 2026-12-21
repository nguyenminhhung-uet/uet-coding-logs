a = float(input())
b = float(input())
c = float(input())
delta = (b/2)**2 - a * c
if a != 0:
  if delta < 0:
    print("Vo nghiem")
  elif delta == 0:
    print(f"Nghiem kep x = {-b/2*a:.2f}")
  else:
    print(f"Nghiem x1 = {(-(b/2) - delta**0.5)/a:.2f}, x2 = {(-(b/2) + delta**0.5)/a:.2f}")
else:
  if b == 0:
    print("Vo nghiem")
    if c != 0:
      print("Vo nghiem")
    else:
      print("Vo so nghiem")
  elif c == 0:
    if b == 0:
      print("Vo so nghiem")
  else:
    print(f"Nghiem x = {(-c)/b:.2f}")
  