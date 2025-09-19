from tkinter import *

gridSize = 16           # define the number of squares in the grid
squareSize = 40         # define the size of individual squares
borderSize = 30         # define the border size between canvas and main window
canvasBorder = 3        # border at the edge of the canvas, to properly align grid lines
lineLength = gridSize * squareSize + canvasBorder
gridLength = lineLength - 2
windowSize = gridLength + (2 * borderSize)
winSizeString = str(windowSize) + "x" + str(windowSize+80)
margin = 2              # margin between squares and gridlines

gridArray = [0] * (gridSize * gridSize)

lClick = False
rClick = False
mouseX, mouseY = 0, 0

# Functionz....

def leftClick(event):
    global lClick
    lClick = True
def leftClickRelease(event):
    global lClick
    lClick = False
def rightClick(event):
    global rClick
    rClick = True
def rightClickRelease(event):
    global rClick
    rClick = False

def motion(event):                              # keeps track of where the mouse pointer is
    global mouseX, mouseY
    mouseX, mouseY = event.x, event.y

def getSquareCoords(squareX, squareY):
    topLeftX = (squareX * squareSize) + margin + canvasBorder
    topLeftY = (squareY * squareSize) + margin + canvasBorder
    bottomRightX = topLeftX + squareSize - 2 * margin
    bottomRightY = topLeftY + squareSize - 2 * margin
    return topLeftX, topLeftY, bottomRightX, bottomRightY

def iteration():
    arrayLength = len(gridArray)
    tempArray = [0] * (arrayLength)
    for i in range(arrayLength):
        topLeft, left, bottomLeft, topRight, right, bottomRight, top, bottom = 0, 0, 0, 0, 0, 0, 0, 0
        if i % gridSize != 0:                                   # check left boundary
            left = gridArray[i - 1]
            if i >= gridSize:                                   # check top boundary
                topLeft = gridArray[i - gridSize - 1]
            if i < arrayLength - gridSize:                      # check bottom boundary
                bottomLeft = gridArray[i + gridSize - 1]
        if i % gridSize != gridSize - 1:                        # check right boundary
            right = gridArray[i + 1]
            if i >= gridSize:                                   # check top boundary
                topRight = gridArray[i - gridSize + 1]
            if i < arrayLength - gridSize:                      # check bottom boundary
                bottomRight = gridArray[i + gridSize + 1]
        if i >= gridSize:                                       # check top boundary
            top = gridArray[i - gridSize]
        if i < arrayLength - gridSize:                          # check bottom boundary
            bottom = gridArray[i + gridSize]
        count = topLeft + top + topRight + left + right + bottomLeft + bottom + bottomRight
        # Main algorithm
        if gridArray[i] == 1:
            if count == 2 or count == 3:
                tempArray[i] = 1
            else:
                tempArray[i] = 0
        else:
            if count == 3:
                tempArray[i] = 1
            else:
                tempArray[i] = 0

    for i in range(arrayLength):                    # draw new grid
        if gridArray[i] != tempArray[i]:            # only draw/erase cells that have changed
            squareX = i % gridSize
            squareY = int(i / gridSize)
            topLeftX, topLeftY, bottomRightX, bottomRightY = getSquareCoords(squareX, squareY)
            if tempArray[i] == 1:
                colour = "green"        # draw new cell
            else:
                colour = "white"        # erase current cell
            mainGrid.create_rectangle(topLeftX, topLeftY, bottomRightX, bottomRightY, fill=colour, outline=colour)
        gridArray[i] = tempArray[i]                 # copy temporary grid to main grid

# -----------------------------------------------------------

window = Tk()
window.title("Game Of Life")
window.geometry(winSizeString)

# Create main grid
mainGrid = Canvas(window, width=gridLength, height=gridLength, bg="white")
mainGrid.pack(pady=30)
mainGrid.bind("<ButtonPress-1>", leftClick)                     # left mouse click
mainGrid.bind("<ButtonRelease-1>", leftClickRelease)            # left mouse release
mainGrid.bind("<ButtonPress-2>", rightClick)                    # right mouse click
mainGrid.bind("<ButtonRelease-2>", rightClickRelease)           # right mouse release
mainGrid.bind("<Motion>", motion)

# Draw grid
for i in range(gridSize + 1):
    lineCo = i * squareSize + canvasBorder
    mainGrid.create_line(lineCo, canvasBorder, lineCo, lineLength)
    mainGrid.create_line(canvasBorder, lineCo, lineLength, lineCo)

# Create interate button
iterateButton = Button(text="Iterate", command=iteration)
iterateButton.pack(pady=10)

# Main loop
while True:
    if lClick or rClick:
        squareX = int(mouseX / squareSize)
        squareY = int(mouseY / squareSize)
        index = (squareY * gridSize) + squareX
        topLeftX, topLeftY, bottomRightX, bottomRightY = getSquareCoords(squareX, squareY)
        if lClick:
            try:                            # in case mouse pointer goes off the canvas
                gridArray[index] = 1
                colour = "green"
            except:
                pass
        if rClick:
            try:
                gridArray[index] = 0
                colour = "white"
            except:
                pass
        mainGrid.create_rectangle(topLeftX, topLeftY, bottomRightX, bottomRightY, fill=colour, outline=colour)

    window.update()

window.mainloop()
