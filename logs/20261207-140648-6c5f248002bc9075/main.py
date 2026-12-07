def index_of_k(arr, k) -> int:
    # Add your code here
  count = 0
  for i in arr:
    count += 1
    if i == k:
      return count
  return -1
    
  

if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))