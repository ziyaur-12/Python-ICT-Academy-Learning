def outer():
    n = 1
    def inner():
        nonlocal n
        n = n*3
    inner()
    inner()
    return n

print(outer())