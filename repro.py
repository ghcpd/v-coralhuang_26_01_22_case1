from prettytable import PrettyTable

# Reproduction script for none_format / width wrapping issue

print("=== None with none_format (header=True) ===")

t = PrettyTable()
t.add_row([None])
t.none_format = "0123456789"
print(t)

print("\n=== None with none_format (header=False) ===")
t.header = False
print(t)

print("\n=== Direct string comparison (header=False) ===")
t2 = PrettyTable()
t2.add_row(["0123456789"])
t2.header = False
print(t2)
