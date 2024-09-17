
# break and continue statement demo

st = "ABC PQR XYZ"
for x in st:
    print(x)
else:
    print("-" * 20) # repition operator "-" is repeated 20 times
# The else block in Python loops (for or while) will be executed at the end of loop.
#   while loop end -- when condition is false
#   for loop end -- when all elements in collection are done

print("break statement demo...")
st = "ABC PQR XYZ"
for x in st:
    if x == " ":
        break
    print(x)
else:
    print("-" * 20)

print("continue statement demo...")
st = "ABC PQR XYZ"
for x in st:
    if x == " ":
        continue
    print(x)

