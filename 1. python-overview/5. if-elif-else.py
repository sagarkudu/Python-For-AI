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
### Assignment Question: Ticket Categorization Using Conditional Statements

# Write a Python program to categorize customer support tickets using `if`, `elif`, and `else` statements.

# Instructions:

# 1. Create a variable `ticket` containing `"I want a REFUND"`.
# 2. Create a variable `repeat_customer = True`.
# 3. If the ticket contains `"charged"` or `"refund"`, set the category to `"billing"`.
# 4. If the ticket contains `"parcel"` or `"arrived"`, set the category to `"shipping"`.
# 5. Add a branch that sets the category to `"account"` if the ticket contains `"password"`.
# 6. Otherwise, set the category to `"other"`.
# 7. Print the category.
# 8. Test the program without using `.lower()` and observe which branch runs when the ticket contains uppercase `"REFUND"`.
# 9. In a separate comparison example, set `repeat_customer = False`. Print three comparison results and check whether the message `"send to a person"` is displayed.

# Expected Learning Outcomes:

# - Understand `if`, `elif`, and `else`.
# - Learn how Python handles case-sensitive string comparisons.
# - Understand Boolean variables.
# - Practice conditional logic and comparison operators.

# Solution:
ticket = "I want a REFUND"
repeat_customer = True

if "charged" in ticket or "refund" in ticket:
    category = "billing"
elif "parcel" in ticket or "arrived" in ticket:
    category = "shipping"
elif "password" in ticket:
    category = "account"
    repeat_customer = False
else:
    category = "other"

print(category) #other because 

