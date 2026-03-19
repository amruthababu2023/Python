def myfunc(**kids):
    print("The youngest child is "+kids["child2"])

    myfunc(child1 = "A",child2 = "B", child3 = "C")