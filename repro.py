from prettytable import PrettyTable

t = PrettyTable()
t.add_row([None])
t.none_format = "0123456789"
print("With None and none_format:")
print(t)

t.header = False
print()
print(t)

print("\nComparison with direct string:")
t2 = PrettyTable()
t2.add_row(["0123456789"])
print(t2)

t2.header = False
print()
print(t2)