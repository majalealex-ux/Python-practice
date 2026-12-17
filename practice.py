#Arithmetic operators
#Bodaboda trips
trip_cost = 150
number_of_trips = 3

total_cost = trip_cost * number_of_trips

print(f"Total cost : KES {total_cost}")
print("------------------------------")

#Friends share
friends = 4
bill = 2350

bill_per_friend = bill / friends
print(f"Each friend should pay: KES {bill_per_friend}")

bill_remaining = bill % friends
print(f"Remaining amount after sharing: KES {bill_remaining}")

perfect_share = bill // friends
print(f"Perfect share per friend: KES {perfect_share}")
print("------------------------------")

# Chapatis in bags

chapatis = 47
number_of_bags = 6

full_bags = chapatis // number_of_bags
remaining_chapatis = chapatis % number_of_bags

print(f"full bags: {full_bags}")
print(f"Remaining chapatis: {remaining_chapatis}")

print("------------------------------")

#Compound interest

principal = 1000
rate = 0.10
years = 3

amount = principal * (1 + rate) ** years

final_amount = round(amount, 2)

print("Final savings: KES", final_amount)


print("------------------------------")

# Convert minutes to hours

minutes = 135

hours = minutes // 60
remaining_minutes = minutes % 60

print(f"Hours: {hours} hrs")
print(f"Remaining minutes: {remaining_minutes} min")
print(f"{hours} hours and {remaining_minutes} minutes")

print("------------------------------")

#Difference between two calculations
print(10 + 4 * 2 ** 2)
print((10 + 4) * 2 ** 2)

# The first calculation follows operator precedence.
# Exponentiation is performed first, followed by multiplication
# and then addition.

# The second calculation evaluates the expression inside
# parentheses first, followed by exponentiation and multiplication.

print("------------------------------")

#String methods 
#Cleaning strings

name = " kAMAU wanjiru "
clean_name = name.strip().title()
print(f"Original Name: '{name}'")
print(f"Cleaned name:'{clean_name}'")
print(f"Length Before Cleaning: {len(name)}")
print(f"Length After Cleaning: {len(clean_name)}")

print("-----------------------------")

email = "Amina.Otieno@LuxDevHQ.com"

clean_email = email.lower()

print("Lowercase:", clean_email)
print("Ends with .com:", clean_email.endswith(".com"))

at_position = clean_email.find("@")
username = clean_email[:at_position]

print("Username:", username)
print("------------------------------")

sentence = "python is fun and python is powerful"
count_python = sentence.count("python")
replace_python = sentence.replace("python", "Python")
words = sentence.split()

print("Count of 'python':", count_python)
print("Replaced sentence:", replace_python) 
print("Words in the sentence:", len(words))

print("------------------------------")

phone = "0712 345 678"
clean_phone = phone.replace(" ", "")
if clean_phone.startswith("0"):
    clean_phone = "+254" + clean_phone[1:]
print("Cleaned phone number:", clean_phone)
print("Original phone is digit:", phone.isdigit())
print("Cleaned phone is digit:", clean_phone.isdigit())

print("-------------------------------")

Alex = ["data", "engineering", "cohort", "9"]
print("Joined string:", "-".join(Alex))

print("-------------------------------")

