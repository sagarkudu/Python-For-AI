# Arithmetic operators

price = 499
quantity = 2

print(price / quantity) #249.5
print(10 / 4) #2.5
print(10 // 4) # // output is 2 because it removes decimals
print(10 % 4) # 2  (left over (modulus) in python )

# Estimating a model cost
# Models providers count text in tokens

tokens = 1234
price_per_1000 = 0.15
cost = tokens / 1000 * price_per_1000
print(cost) # 0.1851
print(round(cost, 2)) #0.19

# Adding number to string gives error
quantity = "2"
# print(quantity + 1) # can only concatenate str (not "int") to str

# Converting with int(), float() and str()
quantity = "2"
print(int(quantity) + 1) # 3
print(float("0.15") * 2) #0.3
print("Total: " + str(999)) # 999
print(int("three")) # ValueError
