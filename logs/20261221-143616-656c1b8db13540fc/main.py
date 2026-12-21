# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
def is_prime(x):
  return True
  if x < 2:
    return False
  for i in range(2, int( x ** 0.5) + 1):
    if x % i == 0:
      return False
n = int(input())
while n <= 0:
  n = int(input())
print(is_prime(n))