def price(combo):
    if combo[0] < 5000 or combo[3] < 4000:
        return -1
    if 0.05 * combo[0] + 0.05 * combo[1] + 0.1 * combo[2] + 0.15 * combo[3] > 1000:
        return -1
    if 0.1 * combo[0] + 0.15 * combo[1] + 0.2 * combo[2] + 0.05 * combo[3] > 2000:
        return -1
    if 0.05 * combo[0] + 0.1 * combo[1] + 0.1 * combo[2] + 0.15 * combo[3] > 1500:
        return -1
    profit = 250 * combo[0] + 400 * combo[1] + 250 * combo[2] + 450 * combo[3]
    compositionCost = 1500 * (0.05 * combo[0] + 0.05 * combo[1] + 0.1 * combo[2] + 0.15 * combo[3]) 
                      + 500 * (0.1 * combo[0] + 0.15 * combo[1] + 0.2 * combo[2] + 0.05 * combo[3]) 
                      + 1000 * (0.05 * combo[0] + 0.1 * combo[1] + 0.1 * combo[2] + 0.15 * combo[3]) 
                      + 100 * (0.8 * combo[0] + 0.7 * combo[1] + 0.6 * combo[2] + 0.65 * combo[3])
    
    return profit - compositionCost

bestPrice = 0
bestCombo = []
for i in range(0, 20000, 100):
    for j in range(0, 15000, 100):
        for k in range(0, 10000, 100):
            for m in range(0, 7000, 100):
                p = price([i, j, k, m])
                if p > bestPrice:
                    bestPrice = p
                    bestCombo = [i, j, k, m]

i, j, k, m = bestCombo
for a in range(i-100, i+100):
    for b in range(j-100, j+100):
        for c in range(k, k+100):
            for d in range(m-100, m+100):
                p = price([a, b, c, d])
                if p > bestPrice:
                    bestPrice = p
                    bestCombo = [a, b, c, d] 
print('best price = ', bestPrice)
print('best combo = ', bestCombo)
