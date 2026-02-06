# # ---------------- Q1 ----------------
# print("Q1: Display all product records")
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     print(file.read())

# # ---------------- Q2 ----------------
# print("\nQ2: Print only first product")
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     first_line = file.readline()
#     print(first_line)

# # # ---------------- Q3 ----------------
# print("\nQ3: Read all lines into a list")
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     lines = file.readlines()
# print(lines)

# # # ---------------- Q4 ----------------
# print("\nQ4: Read file line by line using loop")
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     for line in file:
#         print(line.strip())

# # # ---------------- Q5 ----------------
# print("\nQ5: Count total number of products")
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     total_products = len(file.readlines())
# print("Total Products:", total_products)

# # ---------------- Q6 ----------------
print("\nQ6: Display only product names")
with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
    for line in file:
        parts = line.strip().split(",")
        print(parts[1])   # Product Name

# # # ---------------- Q7 ----------------
# print("\nQ7: Products with price > 10000")
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     for line in file:
#         parts = line.strip().split(",")
#         price = int(parts[2])
#         if price > 10000:
#             print(line.strip())

# # # ---------------- PART B WRITE MODE ----------------
# # # ---------------- Q8 ----------------
# print("\nQ8: Writing new data to file")
# new_data = """P201, Headphones, 2000, Electronics
# P202, Sofa, 28000, Furniture
# P203, Printer, 12000, Electronics
# """

# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","w") as file:
#     file.write(new_data)

# # # ---------------- Q9 ----------------
# print("\nQ9: Display file after writing new data")
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     print(file.read())
#     # File name
# filename = "products.txt"

# # ---------- Q10: Append Mode ----------
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","a") as file:
#     file.write("\nP204, Fan, 3500, Electronics")

# print("Q10: Product P204 added in append mode")

# # ---------- Q11: Verify last line ----------
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     lines = file.readlines()
#     print("Q11: Last product in file:", lines[-1].strip())

# # ---------- Q12: Read & Write Mode (Update Mouse to Wireless Mouse) ----------
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     content = file.read()
#     content = content.replace("Mouse", "Wireless Mouse")
#     file.seek(0)
#     file.write(content)
#     file.truncate()

# print("Q12: Product name updated")

# # ---------- Q13: Add new product using r+ ----------
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     file.seek(0, 2)   # Move cursor to end
#     file.write("\nP205, Bed, 45000, Furniture")

# print("Q13: Product P205 added")

# # ---------- Q14: Count Electronics products ----------
# electronics_count = 0
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file:
#     for line in file:
#         if "Electronics" in line:
#             electronics_count += 1

# print("Q14: Total Electronics products =", electronics_count)

# # ---------- Q15: Write expensive products (>20000) ----------
# with open(r"c:\Users\sagar\OneDrive\Documents\objectfile.txt","r") as file, open("expensive_products.txt", "w") as exp:
#     for line in file:
#         parts = line.strip().split(", ")
#         if len(parts) == 4:
#             price = int(parts[2])
#             if price > 20000:
#                 exp.write(line)

# print("Q15: Expensive products file created")
