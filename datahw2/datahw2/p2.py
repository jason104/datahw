import random
from matplotlib import pyplot as plt

item_size = 15
weight_list = [3.3, 3.4, 6.0, 26.1, 37.6, 62.5, 100.2, 141.1, 119.2, 122.4, 247.6, 352.0, 24.2, 32.1, 42.5]
points_list = [7, 8, 13, 29, 48, 99, 177, 213, 202, 210, 380, 485, 9, 12, 15]


def survival(bag):
  weight = 0
  for i in range(item_size):
    if bag[i]:
      weight += weight_list[i]
  if weight > 529:
    return 0
  # a
  a_cond = (bag[0] or bag[1] or bag[2]) and (bag[3] or bag[4] or bag[5]) and (bag[12] or bag[13] or bag[14])
  if not a_cond:
    return 0
  points = 0
  for i in range(item_size):
    if bag[i]:
      points += points_list[i]
  # b
  if bag[0] and bag[5]:
    points += 5
  # c
  if bag[3] and (bag[9] or bag[8]):
    points += 15
  # d
  if (bag[7] or bag[10]) and bag[5] and bag[14]:
    points += 25
  # e
  if bag[12] and bag[13] and bag[14]:
    points += 70
  
  return points


##### (b) ######

def possibleCombination(curCom):
    if len(curCom) == 15:
        return 1 if survival(curCom) else 0
    return possibleCombination(curCom + [0]) + possibleCombination(curCom + [1])
        
print('total combination number is ', possibleCombination(list()))


###### (c) ######

def selection(pop):
    mateList, eval = [], []
    for items in pop:
        eval.append(survival(items))
    matePool = random.choices(pop, k=20, weights=eval)
    return matePool


def mutation(bag, mutate_prob):
  #print('bag = ', bag)
  if random.uniform(0.0, 1.0) <= mutate_prob:
    bag[0], bag[1], bag[2] = 1^bag[0], 1^bag[1], 1^bag[2]
  if random.uniform(0.0, 1.0) <= mutate_prob:
    bag[3], bag[4], bag[5] = 1^bag[3], 1^bag[4], 1^bag[5]
  if random.uniform(0.0, 1.0) <= mutate_prob:
    bag[6], bag[7], bag[8], bag[9], bag[10], bag[11] = 1^bag[6], 1^bag[7], 1^bag[8], 1^bag[9], 1^bag[10], 1^bag[11]
  if random.uniform(0.0, 1.0) <= mutate_prob:
    bag[12], bag[13], bag[14] = 1^bag[12], 1^bag[13], 1^bag[14]
  return bag


def crossover(gp0, gp1, pc = 0.1):
    offspring = []
    gp = [gp0, gp1]
    point = 0
    for i in range(len(gp1)):
        if random.uniform(0, 1) < pc:
            offspring.append(gp[point^1][i])
        else:
            offspring.append(gp[point][i])
    return offspring


##### (d) ######

def ga(iter_size=20, pop_size=10):
    print('Genetic algorithm started')
    best_record = []
    pop = []
    for i in range(pop_size):
        it = []
        for j in range(15):
            it.append(random.randint(0, 1))
        pop.append(it)

    for i in range(iter_size):
        matingPool = selection(pop)
        #print('matePoolSize = ', len(matingPool))
        pop = []
        for j in range(10):
            child = crossover(matingPool[j*2], matingPool[j*2+1])
            pop.append(child)
        for j in range(10):
            pop[j] = mutation(pop[j], mutate_prob=0.1)
        eval = [survival(item) for item in pop]
        max_score, max_bag = max(eval), pop[eval.index(max(eval))]
        #print(max_score, max_bag)
        best_record.append(max_score)
    return best_record

objGa = ga()

###### (e) ########

def hillClimbing(iter_size=200):
    print('hill climbing started')
    best_record = []
    curItems = []
    for j in range(15):
        curItems.append(random.randint(0, 1))
    for i in range(iter_size):
        tmp = random.sample(range(15), 2)
        tmpItems = curItems.copy()
        tmpItems[tmp[0]], tmpItems[tmp[1]] = curItems[tmp[1]], curItems[tmp[0]]
        if survival(tmpItems) > survival(curItems):
            curItems = tmpItems
        #print(survival(curItems), curItems)
        if (i % 10 == 9):
            best_record.append(survival(curItems))
    return best_record

def randomWalk(iter_size=200):
    print('random walk started')
    best_record = []
    curItems = []
    for j in range(15):
        curItems.append(random.randint(0, 1))
    bestItems = curItems
    for i in range(iter_size):
        tmp = random.sample(range(15), 2)
        curItems[tmp[0]], curItems[tmp[1]] = curItems[tmp[1]], curItems[tmp[0]]
        if survival(curItems) > survival(bestItems):
            bestItems = curItems
        #print(survival(bestItems), bestItems)
        if (i % 10 == 9):
            best_record.append(survival(bestItems))
    return best_record

objHill = hillClimbing()
objRandom = randomWalk()


###### (f) ########

x_index = range(0, 200, 10)
plt.plot(x_index, objGa, label='Genetic Algorithm')
plt.plot(x_index, objHill, label='Hill Climbing')
plt.plot(x_index, objRandom, label='Random Walk')
plt.xlabel('iterations')
plt.ylabel('best survival points')
plt.legend(loc='upper right')
plt.show()



#def selection11():
#    A = []
#    mapoolLen = 6
#    max = -10000
#    for i in pop:
#    	A.append(i[1])
#        if i[1] > max:
#    	    max = i[1]
#    sum = 0
#    for i in range(len(A)):
#    	sum += max - A[i] + 1
#        A[i] = sum
#    for i in range(mapoolLen):
#        poped = False
#        t = random.randint(0, sum)
#    	for j in A:
#    	    if j > t:
#                if j == 0:
#                    mapool.append(pop[j])
#		else:
#                    mapool.append(pop[j-1])
#        if not poped:
#            mapool.append(pop[-1])



