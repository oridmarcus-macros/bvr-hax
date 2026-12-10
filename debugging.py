apple = int(input("How many apples do you have"))

def getapples():
    apple_slices = apple*8
    if apple_slices > 100:
        print('you have so many apple slices wow')
    elif apple_slices < 0:
        print('no apple slices lmao')
    else:
        print("you have a respectable amount of apple slices")

    print('you have '+apple_slices+' apple slices')







