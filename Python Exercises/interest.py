def final_return(initial_amount, interest_percent, time):
    final_amount = initial_amount * (1 + (interest_percent / 100)) ** time
    return final_amount


A = 1000
p = 5
n = 3

print(f"{final_return(A, p, n):#.3g}")
