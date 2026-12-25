raw_name = input("Please, type your full name: ")

# Remove spaces at the start/end and capitalize each word
clean_name = raw_name.strip().title()

# Find the space between first name and surname
space_index = clean_name.find(" ")

# First name: from the start up to the space
first_name = clean_name[:space_index]

# Surname: starts right after the space
surname_index = space_index + 1
last_name = clean_name[surname_index:]

# Output
print(f"Clean name: {clean_name}")
print(f"First name: {first_name}")
print(f"Surname: {last_name}")
print(f"Surname starts at index: {surname_index}")
print(f"Welcome to the system, {clean_name}! Your profile has been activated.")
