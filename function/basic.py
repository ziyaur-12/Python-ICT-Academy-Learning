def outer():
    msg = "Hello, World!"
    def inner():
        print(msg)
    inner()

outer()