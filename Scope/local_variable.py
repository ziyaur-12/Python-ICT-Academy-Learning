x = 10 # Global variable
def test():
    x = 99 # Local variable
    print("Inside:", x)

test()
print("Outside:", x)