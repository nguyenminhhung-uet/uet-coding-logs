def sum_scores_by_course(records):
    
    return None
n = int(input())
a = {}
for _ in range(n):
  course, score = input().split()
  score = int(score)
  if course in a:
    a[course] += score
  else:  
    a[course] = score

for k, v in a.items():
  print(k, v)
  
