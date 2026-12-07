a = 5

def f():
    global a
    print(a)
   
    a = 10
    print(a)
  
f()
print(a)
