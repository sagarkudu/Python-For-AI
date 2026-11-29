# Variable - to store the value in memory

print(type (1)) # <class 'int'>
print(type (1.1)) # <class 'float'>
print(type("Sagar")) # <class 'str'>
print(type(True)) # <class 'bool'>

a = 5
print(type (a)) # <class 'int'>
print(a) # 5

myName = 'Sagar'
print(myName)

# Store in variable
ticket = "My parcel has not arrived"
print(ticket)

# changing a variable
waiting = 3
print('Waiting time:', waiting) # 3

waiting = waiting + 1
print('Waiting time new:', waiting) # 4

# exist or not
print(tickt) # NameError - name 'tickt' is not defined

# Rule to follow

# Approaches:
# ticket_count - better 
# 2ticket - wrong, it should start with digit
# ticket-count - No, not allowed (SyntaxError)

ticket_count = 3
# 2ticket = 2 -
ticket-count = 3 # SyntaxError

