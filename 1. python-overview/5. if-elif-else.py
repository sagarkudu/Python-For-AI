# statement / syntax

# if condition:
# el-if other_condition:
# else:

ticket = "I was charged twice for one order"

if "charged" in ticket:
    print("billing") # True (billing)
else:
    print('other') # False

# adding more choices

ticket = "My parcel has not arrived".lower()

if "charged" in ticket or "refund" in ticket:
    category = "billing"
elif "parcel" in ticket or "arrived" in ticket:
    category = "shipping" # shipping
else:
    category = "other"

print(category)

# Compare Values
priority = 4
repeat_customer = True

print(priority == 4)
print(priority != 4)
print(priority >= 4)

if priority >= 4 and repeat_customer:
    print("send it to a person...")

# = is not allowed when using if
# priority = 4
# if priority = 4: # SyntaxError:
#    print("urgent")

# Assignment
category = "account"
ticket = "I want a refund"
repeat_customer = False


