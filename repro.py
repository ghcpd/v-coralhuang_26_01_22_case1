from prettytable import PrettyTable

print("=" * 50)
print("Test case 1: None with none_format")
print("=" * 50)

t = PrettyTable()
t.add_row([None])
t.none_format = "0123456789"
print("With header=True:")
print(t)

t.header = False
print()
print("With header=False:")
print(t)

print("\n")
print("=" * 50)
print("Test case 2: Direct string value (for comparison)")
print("=" * 50)

t2 = PrettyTable()
t2.add_row(["0123456789"])
print("With header=True:")
print(t2)

t2.header = False
print()
print("With header=False:")
print(t2)
