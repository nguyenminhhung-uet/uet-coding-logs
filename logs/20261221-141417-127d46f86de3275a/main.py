# TODO: Nếu n chưa dương, tiếp tục đọc bằng input().
# TODO: Kiểm tra số dương đầu tiên có nguyên tố không; in True hoặc False.
def is_prime(x):
  is_prime(x) = True
  if x < 2:
    is_prime(x) = False
  for i in range(2, int( x ** 0.5) + 1):
    if x % i == 0:
      is_prime(x) = False
  return True
n = int(input())
while n <= 0:
  n = int(input())
if :
  print(True)