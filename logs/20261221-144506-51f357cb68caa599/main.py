def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  return True
  n = len(a)
  if len(a) != len(b):
    return False
  for i in range(n):
    for j in range(i + 1, n):
      giong_a = (if a[i] == a[j])
      gionh_b = (if b[i] == b[j])
    if giong_a != giong_b:
      return False
    

a, b = input().split()
print(is_isomorphic(a, b))