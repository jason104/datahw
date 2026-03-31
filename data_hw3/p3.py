import random

x = 0
y = 0
n = 20000
h = 3
samples = []

# Generate n samples
for i in range(n):
  e_x = random.uniform(-h, h)
  e_y = random.uniform(-h, h)
  while abs(x + e_x) > 1 or abs(y + e_y) > 1:
    e_x = random.uniform(-h, h)
    e_y = random.uniform(-h, h)
  x = x + e_x
  y = y + e_y
  samples.append((x, y))

estimator = (4/n) * sum(1 for x, y in samples if x**2 + y**2 <= 1)
print("PI: ",estimator)





def overlappingArea(l1, r1, l2, r2):
    x = 0
    y = 1
    x_dist = (min(r1[x], r2[x]) - max(l1[x], l2[x]))
    y_dist = (min(r1[y], r2[y]) - max(l1[y], l2[y]))
    areaI = 0
    if x_dist > 0 and y_dist > 0:
        areaI = x_dist * y_dist
    return areaI

def p(x, y):
  return abs(x) < 1 and abs(y) < 1

x = 0
y = 0
n = 80000
h = 9
samples = []

# Generate n samples
for i in range(n):
  e_x = random.uniform(-h, h)
  e_y = random.uniform(-h, h)
  x_candidate = x + e_x
  y_candidate = y + e_y
  # Calculate the overlapping area with square
  origin_area = overlappingArea([x-h,y-h], [x+h,y+h], [-1,-1], [1,1])
  candidate_area = overlappingArea([x_candidate-h,y_candidate-h], [x_candidate+h,y_candidate+h], [-1,-1], [1,1])

  if random.random() < min(1, (p(x_candidate, y_candidate) / p(x, y)) * (candidate_area / origin_area)):
    x = x_candidate
    y = y_candidate
  samples.append((x, y))
  
estimator = (4/n) * sum(1 for x, y in samples if x**2 + y**2 <= 1)
print("PI: ",estimator)
