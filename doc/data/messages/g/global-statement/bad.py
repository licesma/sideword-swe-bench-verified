var = 1


def foo():
    global var
    var = 10
    print(var)


foo()
print(var)
