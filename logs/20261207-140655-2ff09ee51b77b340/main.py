def fib(n: int) -> int:
    # Add your code here
  a = 0
  b = 1
  x = 0
  while x < n:
    a, b = b, a + b
    x += 1
  return a

n = int(input())
print(fib(n))