zeroCount = 0
dial = 50
input = "R17123412"
isLeft = True
increment = 0

def fileReader():
    global input
    with open("input.txt", "r") as file:
        for line in file:
            line = line.strip()
            if line:
                input = line
                return


#filereading was not able to fixed, however the code is fully functional if your own input is put into the variable input

def direction():
    global increment, isLeft
    split = input.split()
    turn = [list(char) for char in split]
    #increment = turn[0][1] = int(turn[0][1])
    increment = int(''.join(turn[0][1:]))
    if turn[0][0] == "L":
        print("Left turn")
        isLeft = True
    else:
        print("Right turn")
        isLeft = False
    print(turn)
direction()
def turnDirection():
    global dial, increment, isLeft
    newDial = dial
    if isLeft == True:
        newDial = dial - increment
    else:
        newDial = dial + increment
    dial = newDial
    if newDial >= 99 or newDial < 0:
        dial = newDial % 100
    print(dial)
turnDirection()
def incrementZeroCount():
    global zeroCount, dial
    if dial == 0:
        zeroCount += 1
    print(zeroCount)
incrementZeroCount()
