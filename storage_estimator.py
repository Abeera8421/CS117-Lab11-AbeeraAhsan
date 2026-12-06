
print("--- Storage Estimator ---")

# --- Page 2: Task 1  ---
print("")
number_of_files = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average size in MB: "))

total_mb = number_of_files * average_size_mb
total_gb = total_mb / 1024

print("Total MB:", total_mb)
print("Total GB:", total_gb)
print("")

# --- Page 2: Task 1 (First Python Program) ---
print("Welcome to CS-117 Python Lab")
print("Programs follow precise instructions.")

# --- Page 3: Task 2 (Variables & Data Types) ---
print("")

student_name = "Ayesha"
file_count = 20
average_size_mb = 50.0
backup_required = True

print("Variable", "\t", "Data Type")
print(student_name, "\t\t", type(student_name))
print(file_count, "\t\t", type(file_count))
print(average_size_mb, "\t\t", type(average_size_mb))
print(backup_required, "\t\t", type(backup_required))

print("")

# --- Page 4: Task 2 (Arithmetic Operators) ---
print("")

print("5 + 2 = ", (5 + 2))
print("5 - 2 = ", (5 - 2))
print("5 * 2 = ", (5 * 2))
print("5 / 2 = ", (5 / 2))
print("5 ** 2 = ", (5 ** 2))

print("")

# --- Page 4: Task 3 (Name Input) ---
name = input("Enter your name: ")
print("Welcome,", name)

# --- Page 4: Task 3 (Type Conversion) ---
print("")

file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
total_mb = file_count * average_size_mb
print("Total storage in MB:", total_mb)
print(f"Total storage in GB: {total_mb / 1024:.2f} GB")

print("")

# --- Page 5: Task 4 (First Code) ---
print("")

student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)

print("")

# --- Page 6: Task 4 (Optional Challenge) ---
print("")

# ==========================================
# 1. INPUT: Collect file & network details
# ==========================================
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies: "))

# ==========================================
# 2. PROCESSING: Storage & transfer math
# ==========================================
# Calculate base storage in MB and convert to GB (1 GB = 1024 MB)
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024

# Convert Megabytes to Megabits (1 Byte = 8 bits) for speed calculation
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# Optional Challenge: Total storage for 1 original set + backup copies
total_backup_mb = total_mb * (1 + number_of_backup_copies)
total_backup_gb = total_gb * (1 + number_of_backup_copies)

# ==========================================
# 3. OUTPUT: Display formatted results
# ==========================================
print("\n--- Digital File Storage & Transfer Report ---")
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Total storage with backups (MB):", total_backup_mb)
print("Total storage with backups (GB):", total_backup_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)

print("")

# --- Page 7: Task 5A (Fixed Syntax Error) ---
print("")

name = input("Enter your name: ") # Placed the missing closing parenthesis
print("Hello", name)

print("")

# --- Page 8: Task 5B (Fixed Type Error) ---
print("")

age = int(input("Enter your age: ")) # Used typecasting to convert string to integer data type
next_age = age + 1
print(next_age)

print("")

# --- Page 8: Task 5C (Logical Error Screenshot) ---
print("")

total_mb = 2048
total_gb = total_mb * 1024 # Wrong formula, so logical error
print("total_mb * 1024 = wrong Answer = ", total_gb)

total_gb = total_mb / 1024 # Correct formula
print("total_mb / 1024 = right Answer = ", total_gb)



print("")

