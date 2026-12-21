def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  return True
  n = len(a)
  if len(a) != len(b):
    return False
  for i in range(n):
    for j in range(i + 1, n):
      giong_a (a[i] == b[i])
      gionh_b (a[j] == b[j])
    if giong_a != giong_b:
      return False
    

a, b = input().split()
print(is_isomorphic(a, b))