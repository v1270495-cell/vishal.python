units = float(input("Enter total electricity units consumed: "))

if units <= 100:
    bill = 0
elif units <= 200:
    bill = (units - 100) * 5
else:
    bill = (100 * 5) + (units - 200) * 10

extra_percent = 10
if bill > 1500:
    bill += bill * (extra_percent / 100)

print(f"Total Bill: ₹{bill:.2f}")
