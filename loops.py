# ==================================
# PYTHON LOOPS
# ==================================

# 1. FOR LOOP
print("1. FOR LOOP")

for i in range(1, 6):
    print(i)


# 2. WHILE LOOP
print("\n2. WHILE LOOP")

i = 1
while i <= 5:
    print(i)
    i += 1


# 3. PRINT EVEN NUMBERS
print("\n3. EVEN NUMBERS")

for i in range(1, 11):
    if i % 2 == 0:
        print(i)


# 4. PRINT ODD NUMBERS
print("\n4. ODD NUMBERS")

for i in range(1, 11):
    if i % 2 != 0:
        print(i)


# 5. SUM OF NUMBERS
print("\n5. SUM OF NUMBERS")

total = 0
for i in range(1, 6):
    total += i

print("Sum:", total)


# 6. MULTIPLICATION TABLE
print("\n6. MULTIPLICATION TABLE")

num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# 7. BREAK STATEMENT
print("\n7. BREAK STATEMENT")

for i in range(1, 11):
    if i == 5:
        break
    print(i)


# 8. CONTINUE STATEMENT
print("\n8. CONTINUE STATEMENT")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# 9. PASS STATEMENT
print("\n9. PASS STATEMENT")

for i in range(1, 6):
    if i == 3:
        pass
    print(i)


# 10. NESTED FOR LOOP
print("\n10. NESTED FOR LOOP")

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# 11. REVERSE COUNTING
print("\n11. REVERSE COUNTING")

for i in range(10, 0, -1):
    print(i)


# 12. FACTORIAL
print("\n12. FACTORIAL")

num = 5
fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial:", fact)


# 13. ITERATE THROUGH A LIST
print("\n13. ITERATE THROUGH A LIST")

numbers = [10, 20, 30, 40, 50]

for num in numbers:
    print(num)


# 14. ITERATE THROUGH A STRING
print("\n14. ITERATE THROUGH A STRING")

name = "PYTHON"

for char in name:
    print(char)


# 15. WHILE LOOP WITH BREAK
print("\n15. WHILE LOOP WITH BREAK")

i = 1

while i <= 10:
    if i == 6:
        break
    print(i)
    i += 1
