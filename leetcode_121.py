prices = [7,1,5,3,6,4]

best_profit = 0
min_price = prices[0]
for i in range(1,len(prices)):
    if min_price >prices[i]:
        min_price = prices[i]
    if prices[i] - min_price > best_profit:
        best_profit = prices[i] - min_price
print(min_price,best_profit)


