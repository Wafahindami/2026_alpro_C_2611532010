n = int(input())
cash = {}
total_cash = 0

for i in range(n):
    name, nominal = input().split()
    amount = int(nominal)
    total_cash += amount
    
    if name in cash:
        cash[name] += amount
    else:
        cash[name] = amount

top_name = ""
top_amount = -1

for name, total in cash.items():
    print(name + ":", total)
    if total > top_amount:
        top_amount = total
        top_name = name

print("Total cash:", total_cash)
print("Top contributor:", (top_name), "(" + str(top_amount) + ")")
