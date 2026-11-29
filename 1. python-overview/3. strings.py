# String - It is a python type for text
# it can used to store names, text, prompt

ticket = " My parcel has NOT arrived "
print(len(ticket)) # 27

# strip() - to trim the space on both ends
clean = ticket.strip()
print(clean)
print(len(clean)) # 25

# change case

print(clean.lower()) # my parcel has not arrived
print(clean.upper()) # MY PARCEL HAS NOT ARRIVED

# in
# Boolean - True & False (first letter is capital)
print("arrived" in clean.lower()) # True
print("refund" in clean.lower()) # False

# f-strings
print("ticket") # ticket
print(f"{ticket}") # My parcel has NOT arrived

# \n, \t - escape characters.
ticket = "My parcel has not arrived"
prompt = f"Sort this ticket into billing, shipping or other. \nTicket: {ticket}"
print(prompt)

# replace()
ship_status = "My parcel has NOT arrived"
print(ship_status.replace('parcel', 'product')) # My product has NOT arrived
