import pygame, sys, time, random
from pygame.locals import QUIT

#initializing pygame
pygame.init()

#creating the dimensions for the screen size, as well as setting the fps
width = 600
height = 950
screen = pygame.display.set_mode((width,height))
clock = pygame.time.Clock()
fps = 60

#importing all of the sounds used
titleSound = pygame.mixer.Sound('sounds/title sound.mp3')
clickSound = pygame.mixer.Sound('sounds/click.mp3')
jumpSound = pygame.mixer.Sound('sounds/jump.mp3')
#set.volume sets the volume of the selected sound
jumpSound.set_volume(0.5)
gameOverSound = pygame.mixer.Sound('sounds/game over.mp3')
gameOverSound.set_volume(0.2)
scoreSound = pygame.mixer.Sound('sounds/score.mp3')
scoreSound.set_volume(0.4)
explosionSound = pygame.mixer.Sound('sounds/explosion.mp3')
explosionSound.set_volume(0.3)

#creating variables for all of the colours used
darkRed = (163, 0, 0)
lightRed = (194, 43, 35)
darkGreen = (3, 106, 0)
lightGreen = (3, 131, 0)
darkBlue = (0, 82, 240)
lightBlue = (0, 123, 240)
lightBlue2 = (190, 243, 234)
darkPurple = (97, 2, 105)
lightPurple = (97, 2, 152)
threeRed = (240, 0, 0)
twoOrange = (255, 120, 10)
white = (255, 255, 255)
black = (0, 0, 0)
red = (255,0,0)
header = (224, 229, 222)

#importing all of the images used
titlePg = pygame.image.load('images/title page.png')
descriptionPg = pygame.image.load('images/description.png')
descriptionImgOriginal = pygame.image.load('images/description image.png')
#the transform.scale function is used to resize an image to a certain width and height
descriptionImgOriginal = pygame.transform.scale(descriptionImgOriginal,(250,246))
mainMenuPg = pygame.image.load('images/main menu.png')
controlsPg = pygame.image.load('images/controls.png')
keyboardImg = pygame.image.load('images/keyboard.png')
rulesPg = pygame.image.load('images/rules.png')
rulesImg = pygame.image.load('images/slide.png')
rulesImg = pygame.transform.scale(rulesImg, (200,196))
gamePg = pygame.image.load('images/game background.png')
robotL = pygame.image.load('imagesL/imageL0.png')
robotR = pygame.image.load('imagesR/imageR0.png')
battery = pygame.image.load('images/battery.png')
missile = pygame.image.load('images/missile.png')
explosion = pygame.image.load('images/explosion.png')

#creating a global highscore variable so it can hold the highest score after multiple rounds
highScore = 0

#function to run the title page
def titlePage():
    #setting the caption of the screen and hiding the cursor
    pygame.display.set_caption('Robot Hopper')
    pygame.mouse.set_visible(0)

    while True:
        #bliting the background image
        screen.blit(titlePg, (0,0))

        #creating a loop to detect keyboard inputs
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == QUIT or keys[pygame.K_ESCAPE]:
                pygame.quit()
                sys.exit()

        #if enter is pressed the titleSound plays, and the descriptionPage function is called
        if keys[pygame.K_RETURN]:
            titleSound.play()
            descriptionPage()

        pygame.display.update()
        clock.tick(fps)

#function to run the description page
def descriptionPage():
    #counter to keep track of time
    counter = 0
    #setting up variables to rotate an image
    descriptionImg = descriptionImgOriginal.copy()
    descriptionImgAngle = 0
    rotationStep = 0.5

    #this page runs for around 10 seconds before calling the next page
    while counter != 550:
        # bliting the background image and the description image
        screen.blit(descriptionPg, (0, 0))
        screen.blit(descriptionImg, (width/2 - 250/2, 660))

        counter += 1
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == QUIT or keys[pygame.K_ESCAPE]:
                pygame.quit()
                sys.exit()

        #rotating an image using a rotate function
        descriptionImgAngle += rotationStep
        descriptionImg = rotate(descriptionImgOriginal, descriptionImgAngle)
        if descriptionImgAngle == -10 or descriptionImgAngle == 10:
            rotationStep *= -1

        pygame.display.update()
        clock.tick(60)
    #once the counter reaches 550 (10 seconds) the mainMenu function is called
    mainMenu()

#function to run the main menu
def mainMenu():
    #setting the caption, font, and making the cursor visible
    pygame.display.set_caption('Main Menu')
    pygame.mouse.set_visible(1)
    font = pygame.font.SysFont('bahnschrift', 60)

    while True:
        # bliting the background image
        screen.blit(mainMenuPg, (0,0))

        #creating the text for the play,rules, controls, and quit buttons
        playText = font.render('Play', 1, white)
        rulesText = font.render('Rules', 1, white)
        controlsText = font.render('Controls', 1, white)
        quitText = font.render('Quit', 1, white)
        #creating the rectangles for the buttons
        playButton = pygame.Rect(width/2 - 150/2,250,150,90)
        rulesButton = pygame.Rect(width/2 - 160/2,400,160,90)
        controlsButton = pygame.Rect(width/2 - 240/2,550,240,90)
        quitButton = pygame.Rect(width/2 - 150/2,700,150,90)

        keys = pygame.key.get_pressed()
        x, y = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == QUIT or keys[pygame.K_ESCAPE]:
                pygame.quit()
                sys.exit()

            #detecting if a button is pressed
            if event.type == pygame.MOUSEBUTTONDOWN:
                #if the mouse is clicked inside one of the button rectangles, it will register as the button being clicked
                if playButton.collidepoint(x,y) or rulesButton.collidepoint(x,y) or controlsButton.collidepoint(x,y) or quitButton.collidepoint(x,y):
                    #sound is played when a button is clicked
                    clickSound.play()
                    pygame.time.delay(300)
                    #depending on what button is pressed, certain pages will be called, and the option will be stored as a string in a variable. If quit is pressed, the program will end.
                    if playButton.collidepoint(x,y):
                        mainMenuTimer()
                    elif rulesButton.collidepoint(x,y):
                        opt = 'rules'
                        rulesOrControls(opt)
                    elif controlsButton.collidepoint(x,y):
                        opt = 'controls'
                        rulesOrControls(opt)
                    elif quitButton.collidepoint(x,y):
                        pygame.quit()
                        sys.exit()

        #FROM ONLINE: determines if the mouse's x and y position are inside the rectangle for a button, changing it's colour. If the mouse's x and y are inside the rectangle (not clicked), the button wil be drawn with a ligher shade. If the x and y are outside the rectangle, that button will be drawn as a darker shade.
        if x >= playButton[0] and x <= playButton[0] + playButton[2] and y >= playButton[1] and y <= playButton[1] + playButton[3]:
            pygame.draw.rect(screen,lightGreen,playButton, 0, 4)
        else:
            pygame.draw.rect(screen, darkGreen, playButton, 0, 4)

        if x >= rulesButton[0] and x <= rulesButton[0] + rulesButton[2] and y >= rulesButton[1] and y <= rulesButton[1] + rulesButton[3]:
            pygame.draw.rect(screen, lightBlue, rulesButton, 0, 4)
        else:
            pygame.draw.rect(screen, darkBlue, rulesButton, 0, 4)

        if x >= controlsButton[0] and x <= controlsButton[0] + controlsButton[2] and y >= controlsButton[1] and y <= controlsButton[1] + controlsButton[3]:
            pygame.draw.rect(screen, lightBlue, controlsButton, 0, 4)
        else:
            pygame.draw.rect(screen, darkBlue, controlsButton, 0, 4)

        if x >= quitButton[0] and x <= quitButton[0] + quitButton[2] and y >= quitButton[1] and y <= quitButton[1] + quitButton[3]:
            pygame.draw.rect(screen, lightRed, quitButton, 0, 4)
        else:
            pygame.draw.rect(screen, darkRed, quitButton, 0, 4)

        #displaying the text for each of the buttons
        screen.blit(playText,(width/2 - playButton[2]/2 + 15,255))
        screen.blit(rulesText, (width/2 - rulesButton[2]/2 + 5,405))
        screen.blit(controlsText, (width/2 - controlsButton[2]/2 + 5, 555))
        screen.blit(quitText, (width/2 - quitButton[2]/2 + 20, 705))

        pygame.display.update()
        clock.tick(fps)

#function to run the main menu timer page(once the player has clicked play)
def mainMenuTimer():
    #setting the caption, font, and counter variable for time
    pygame.display.set_caption('Robot Hopper')
    font = pygame.font.SysFont('bahnschrift', 300)
    counter = 0

    while True:
        # bliting the background image
        screen.blit(mainMenuPg, (0,0))

        counter += 1
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == QUIT or keys[pygame.K_ESCAPE]:
                pygame.quit()
                sys.exit()

        #when the counter is under 60, the number 3 is displayed
        if counter <= 60:
            three = font.render('3',1,threeRed)
            threeSize = three.get_size()
            screen.blit(three, (width/2 - threeSize[0]/2,height/2 - threeSize[1]/2))
        # when the counter is between 61-120, the number 2 is displayed
        elif counter >= 61 and counter <= 120:
            two = font.render('2',1,twoOrange)
            twoSize = three.get_size()
            screen.blit(two, (width/2 - twoSize[0]/2,height/2 - twoSize[1]/2))
        # when the counter is between 121-160, the number 1 is displayed
        elif counter >= 121 and counter <= 160:
            one = font.render('1',1,lightGreen)
            oneSize = three.get_size()
            screen.blit(one, (width/2 - oneSize[0]/2 + 20,height/2 - oneSize[1]/2))
        #once the counter is greater than 160 (3 seconds), the play function is called
        else:
            play()

        pygame.display.update()
        clock.tick(fps)

#function to run both the rules and controls page. Takes in the option variable (string)
def rulesOrControls(option):
    #setting fonts and an x,y for an image
    font1 = pygame.font.SysFont('bahnschrift', 40)
    font2 = pygame.font.SysFont('bahnschrift', 40)
    font1.set_underline(True)
    slideImgSize = rulesImg.get_size()
    slideX = 0
    slideY = 660

    while True:
        #if the option button was clicked, the following code runs
        if option == 'rules':
            pygame.display.set_caption('Rules')
            screen.blit(rulesPg, (0,0))
            #moving the image 5 pixels to the right each iteration
            slideX += 5
            #once it's fully past the right edge, it restarts from the left side of the screen
            if slideX > width:
                slideX = 0 - slideImgSize[0]
            screen.blit(rulesImg, (slideX, slideY))

        #if the controls button was clicked, the following code runs
        else:
            pygame.display.set_caption('Controls')
            screen.blit(controlsPg, (0, 0))
            #creating the text for the controls
            controls1 = font1.render('Jump', 1, lightBlue2)
            controls1_1 = font2.render('------------ Automatic', 1, lightBlue2)
            controls2 = font1.render('Move Left', 1, lightBlue2)
            controls2_1 = font2.render('-------------- A', 1, lightBlue2)
            controls3 = font1.render('Move Right', 1, lightBlue2)
            controls3_1 = font2.render('------------- D', 1, lightBlue2)
            controls4 = font1.render('Super Jump', 1, lightBlue2)
            controls4_1 = font2.render('---------- Space', 1, lightBlue2)

            #displaying all of the text for the controls
            screen.blit(controls1, (40, 200))
            screen.blit(controls1_1, (150, 200))
            screen.blit(controls2, (40, 300))
            screen.blit(controls2_1, (230, 300))
            screen.blit(controls3, (40, 400))
            screen.blit(controls3_1, (250, 400))
            screen.blit(controls4, (40, 500))
            screen.blit(controls4_1, (270, 500))
            screen.blit(keyboardImg, (25,650))

        #creating a back button for both the rules and controls page
        backText = font2.render('Back', 1, white)
        backButton = pygame.Rect(480, 870, 110, 70)

        keys = pygame.key.get_pressed()
        x, y = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if keys[pygame.K_ESCAPE]:
                mainMenu()
            #if the mouse is clicked and it's within the rectangle for the back button, the mainMenu page will be called.
            if event.type == pygame.MOUSEBUTTONDOWN:
                if backButton.collidepoint(x,y):
                    clickSound.play()
                    pygame.time.delay(300)
                    mainMenu()

        #if the mouse's x and y position are within the rectangle for the back button, it will have a lighter colour. If not, it'll be a darker colour
        if x >= backButton[0] and x <= backButton[0] + backButton[2] and y >= backButton[1] and y <= backButton[1] + backButton[3]:
            pygame.draw.ellipse(screen, lightPurple, backButton)
        else:
            pygame.draw.ellipse(screen, darkPurple, backButton)

        screen.blit(backText, (490, 878))
        pygame.display.update()
        clock.tick(fps)

#the function for the play page (the actual game)
def play():
    #hiding the cursor
    pygame.mouse.set_visible(0)
    #FROM ONLINE: The global keyword is used to pass-through the highScore variable. This allows a value to be continously saved while playing. When the play function ends, this value will still be stored.
    global highScore

    endGame = False
    #creating coordinates for the game background image
    gamePgX = 0
    gamePgY = 50
    gamePgYLast = -900

    #creating the dimensions for the platforms
    platformW = 80
    platformH = 10
    #using the randomPlatStart function to randomly select an x value for each platform
    platformX = randomPlatStart()
    #using the randomColourStart function to randomly select a starting colour for each platform
    platformColour = randomColoursStart()
    #list of all the platforms
    platforms = [[platformX[0], 910, platformW, platformH],
                 [platformX[1], 790, platformW, platformH],
                 [platformX[2], 670, platformW, platformH],
                 [platformX[3], 550, platformW, platformH],
                 [platformX[4], 430, platformW, platformH],
                 [platformX[5], 310, platformW, platformH],
                 [platformX[6], 210, platformW, platformH],
                 [platformX[7], 100, platformW, platformH]]
    platformDirection = [1] * 8
    onPlat = False

    #creating the width,height, and players starting x and y position. Also creates all of the values for jumping mechanics.
    runSpeed = 8
    jumpSpeed = -15
    gravity = 0.65
    playerW, playerH = 80,79
    playerX = platformX[0] + platformW/2 - playerW/2
    playerY = 861
    playerVy = 0
    playerVx = 0

    #creating all of the variables needed for sprite animation
    playerPicNum = 0
    playerDir = 'left'
    playerPicL = [0] * 12
    playerPicR = [0] * 12
    #list to determine which image will be displayed frame by frame
    upPic = [1, 2, 3, 4, 5, 6, 7, 7, 7, 7, 7, 7]
    downPic = [8, 8, 8, 8, 8, 8, 8, 8, 9, 10, 11, 11, 11, 11, 11, 11]

    #list for the battery and missile images
    batteryList = []
    missileList = []
    moveMissile = False

    #tracking the score and super jumps
    superJump = 1
    score = 0

    #loading the all of the images used for the sprite's animation, then storing them into a list for left and right movement
    for i in range(12):
        picL = pygame.image.load('imagesL/imageL' + str(i) + '.png')
        picL = pygame.transform.scale(picL,(playerW,playerH))
        playerPicL[i] = picL
        picR = pygame.image.load('imagesR/imageR' + str(i) + '.png')
        picR = pygame.transform.scale(picR, (playerW,playerH))
        playerPicR[i] = picR
    #creating Rects for the battery and missile images, then appending them to a list. Rects act as a hitbox for these images, allowing them to collide with the player
    for i in range(8):
        batteryList.append(pygame.Rect(0,0,19,41))
        missileList.append(pygame.Rect(0,-30,40,59))

    #main loop for the play function
    while True:
        #calling the playObjects function to update the screen
        playObjects(playerX,playerY,platforms,platformColour,gamePgX,gamePgY,playerPicL,playerPicR,playerPicNum,playerDir,score,highScore,superJump,platformDirection,batteryList,missileList)
        clock.tick(fps)
        #if endGame is true the gameOver page is called
        if endGame:
            gameOver()

        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == QUIT or keys[pygame.K_ESCAPE]:
                pygame.quit()
                sys.exit()
        #determining how much/what direction to move the player when certain keys are pressed
        if keys[pygame.K_SPACE] and superJump > 0:
            playerVy = jumpSpeed * 1.3
            superJump -= 1
        if keys[pygame.K_a]:
            playerDir = 'left'
            playerVx = -runSpeed
        elif keys[pygame.K_d]:
            playerDir = 'right'
            playerVx = runSpeed
        else:
            playerVx = 0

        #determining what image should be displayed for sprite animation
        if playerVy < 0:
            playerPicNum = upPic[playerPicNum]
        elif playerVy > 0:
            playerPicNum = downPic[playerPicNum]
        #if the player is on a platform, they jump. This allows the player to automatically jump
        if onPlat:
            playerVy = jumpSpeed
            onPlat = False
            playerPicNum = 1
        #changing the player's x and y values for movement and jumping
        playerX += playerVx
        playerVy += gravity
        playerY += playerVy

        #FROM ONLINE: This moves the background as the player progresses up the screen. There are 2 backgrounds stacked above each other. Once the player is above the middle of the screen, and their velocity is negative (they're jumping upwards), the backgrounds will begin to move downward relative to the players velocity. Once either one the background reach the bottom of the screen, they're y value is reset to the top so it can scroll again.
        if playerY < height/2 and playerVy < 0:
            gamePgY -= playerVy
            gamePgYLast -= playerVy
        if gamePgY >= height:
            gamePgY = 50
        if gamePgYLast >= height:
            gamePgYLast = -900

        #checking if the player is on a platform by using the onPlatform function
        onPlat = onPlatform(playerX,playerY,playerW,playerH,playerVy,platforms)
        #creating new platforms if they scroll of the screen with the newPlatform function
        platforms = newPlatform(playerY,playerVy,platforms,platformColour)
        #moving the missiles using the missilesIncoming function
        moveMissile = missilesIncoming(playerX,playerY,playerW,playerH,score,missileList,moveMissile)
        #adding to the score using the scoreCounter function
        score += scoreCounter(playerX,playerY,playerW,playerH,batteryList,platforms)

        #if the score is a multiple of 15 and the player has no super jumps, they will gain a superjump
        if score % 15 == 0 and superJump == 0:
            superJump = 1
        #if the score is greater than the highscore, the highscore becomes the current score
        if score > highScore:
            highScore = score

        #if statements to create boundaries for the x and y axis
        if playerY + playerH >= height and not onPlat:
            #if the player reaches the bottom of the screen, the game ends
            playerY = height - playerH
            playerVy = 0
            endGame = True
            playerPicNum = 12
        if playerX <= 0:
            playerX = 0
        if playerX + playerW >= width:
            playerX = width - playerW
        if playerY < 50:
            playerY = 50
            playerVy = 0

#function that prints the game over text once the player has died
def gameOver():
    font = pygame.font.SysFont('bahnschrift', 100)
    gameOver = font.render('GAME OVER',1,red)
    gameOverSize = gameOver.get_size()
    x = width/2 - gameOverSize[0]/2
    y = height/2 - gameOverSize[1]/2
    screen.blit(gameOver,(x,y))
    #plays a sounds, then waits 4 seconds before calling the mainMenu function
    gameOverSound.play()
    pygame.display.update()
    time.sleep(4)
    mainMenu()

#function which rotates an image, returning the rotated image
def rotate(image,angle):
    imgRect = image.get_rect()
    imgRotate = pygame.transform.rotate(image,angle)
    rectRotate = imgRect.copy()
    rectRotate.center = imgRotate.get_rect().center
    imgRotate = imgRotate.subsurface(rectRotate).copy()
    return imgRotate

#function which puts all of the images/shapes onto the screen
def playObjects(obX,obY,platform,platformColour,pgX,pgY,picL,picR,picNum,playerDir,sC,hS,sJ,platDir,batList,misList):
    screen.blit(gamePg,(pgX,pgY))
    screen.blit(gamePg,(pgX,pgY-900))

    #depending on which direction the player is facing, either a left or right image will be blit
    if playerDir == 'left':
        screen.blit(picL[picNum-1],(obX,obY))
    elif playerDir == 'right':
        screen.blit(picR[picNum-1], (obX,obY))
    #calling the function to move the platforms left and right
    platformMovement(platform,sC,platDir)

    #drawing the platforms, battery, and missile images
    for i in range(len(platform)):
        pygame.draw.rect(screen,(platformColour[i]),platform[i],0,3)
        if i != 0 and i != 4:
            screen.blit(battery, (batList[i][0], batList[i][1]))
        if i <= 3:
            screen.blit(missile, (misList[i][0],misList[i][1]))
    #creating a banner at the top of the screen to display the highscore, score, and number of superjumps
    scoreBanner(sC,hS,sJ)
    pygame.display.update()

#function which creates the banner to display the highscore, score, and number of superjumps
def scoreBanner(score,highScore,superJumps):
    pygame.draw.rect(screen, header, (0, 0, 600, 50))
    font = pygame.font.SysFont('bahnschrift',30)
    #creating the text for highscore, score, and super jumps to be displayed
    scoreText = font.render('Score: ' + str(score), 1, red)
    scoreSize = scoreText.get_size()
    highScoreText = font.render('High Score: ' + str(highScore), 1, black)
    superJumpsText = font.render('Super Jump: ' + str(superJumps), 1, black)
    screen.blit(scoreText,(width/2 - scoreSize[0]/2,5))
    screen.blit(highScoreText,(10,5))
    screen.blit(superJumpsText, (400, 5))

#function that keeps track of the score
def scoreCounter(obX,obY,obW,obH,batList,platform):
    #creates a rect around the players sprite
    player = pygame.Rect(obX,obY,obW,obH)
    point = False

    for i in range(len(batList)):
        #if the player collides with any one of the batteries, point becomes true and the battery is moved off the screen. A sound is also played
        if player.colliderect(batList[i]):
            batList[i][1] = height
            point = True
            scoreSound.play()
        #if a battery does not equal the height, it's coordinates are changed to a new platform so they can continously spawn
        elif batList[i][1] != height:
            #only 6/8 platforms will have batteries
            if i != 0 and i != 4:
                batList[i][0] = platform[i][0] + platform[i][2] / 2 - 19 / 2
                batList[i][1] = platform[i][1] - 41
        #if a platform is above the screen, then a battery will be placed in the middle of it
        if platform[i][1] < 0:
            if i != 0 and i != 4:
                batList[i][0] = platform[i][0] + platform[i][2] / 2 - 19 / 2
                batList[i][1] = platform[i][1] - 41

    #returning if the player has earned a point or not
    if point:
        return 1
    else:
        return 0

#function to determine if the player is on a platform or not, returning either True or False
def onPlatform(obX, obY, obW, obH, vy, platform):
    for i in range(len(platform)):
        #if the object is within the dimensions and location of a platform, a sound is played and True is returned, indicating that the player is on a platform
      if obX - 25 + obW > platform[i][0] and obX + 25 < platform[i][0] + platform[i][2] and obY + obH > platform[i][1] and obY + 45 < platform[i][1] + platform[i][3] and vy > 0:
          jumpSound.play()
          return True
    return False

#function which creates new platforms, reassigning and returning the values to the platforms list
def newPlatform(obY,obVy,platform,platformColour):
    #FROM ONLINE: If the player's y value is greater than the middle of the screen, and they have a negative velocity (jumping), the platforms will move downward.
    if obY < height/2 and obVy < 0:
        for i in range(len(platform)):
            #move downward relative to the players y velocity
            platform[i][1] -= obVy

    #determining what new x value the new platform will have
    for i in range(len(platform)):
        #if it's the first platform, it'll be placed anywhere along the x axis
        if i > 0:
            platXPrev = platform[i-1][0]
        #other platforms are based upon the previous platform's position
        else:
            platXPrev = platform[i][0]
        #if a platform is under the screen, it will be redrawn above the screen
        if platform[i][1] > height:
            #if the previous platform is too far right, the new platform will be drawn to the left
            if platXPrev + 260 >= width:
                x = random.randint(40, platXPrev - 100 )
            #if the previous platform is too far left, the new platform will be drawn to the right
            elif platXPrev - 180 <= 0:
                x = random.randint(platXPrev + 180, width - 120)
            #if the platform is in the middle, the new platform will be drawn either to the right or left
            else:
                num = random.randint(1,2)
                if num == 1:
                    x = random.randint(0,platXPrev - 100)
                elif num == 2:
                    x = random.randint(platXPrev + 180,width - 80)

            #generating a random y value for the new platform
            y = random.randint(-30,-10)
            platform[i][0] = x
            platform[i][1] = y
            #generating a random colour for the new platform
            r, g, b = random.randint(10, 245), random.randint(10, 245), random.randint(10, 245)
            platformColour[i] = r,g,b
    return platform

#function that moves the platforms left-to-right as the score increases
def platformMovement(platform, sC,platDir):
    #platforms at a higher score will move faster

    for i in range(len(platform)):
        #if it's the 2nd or 7th platform and the score is 15 or above, they will begin to move
        if (i == 1 or i == 6) and sC >= 15:
            if platform[i][0] + platform[i][2] > width or platform[i][0] < 0:
                platDir[i] *= -1
            platform[i][0] += 2 * platDir[i]
        # if it's the 4th or 8th platform and the score is 30 or above, they will begin to move
        if (i == 3 or i == 7) and sC >= 30:
            if platform[i][0] + platform[i][2] > width or platform[i][0] < 0:
                platDir[i] *= -1
            platform[i][0] += 3 * platDir[i]
        # if it's the 3rd or 6th platform and the score is 40 or above, they will begin to move
        if (i == 2 or i == 5) and sC >= 40:
            if platform[i][0] + platform[i][2] > width or platform[i][0] < 0:
                platDir[i] *= -1
            platform[i][0] += 4 * platDir[i]

#function that moves the missiles and determines if the player has collided with them. Returns a boolean to hold if the missiles need to move or not
def missilesIncoming(obX,obY,obW,obH,sC,misList,move):
    explosionSize = explosion.get_size()
    player = pygame.Rect(obX + obW/2 - 10,obY + obH/2 - 10,20,20)
    if sC < 45:
        speed = 5
    else:
        speed = 8
    for i in range(3):
        #if move is true, each missile will move 5 pixels down the screen
        if move:
            misList[i][1] += speed
        #if a missile is bellow the screen, it's y value is reset to above the screen and move becomes False
        if misList[i][1] > height:
            misList[i][1] = 10 - misList[i][3]
            move = False
        #if the player collides with a missile, a sound is played and an explosion image is blit. The program waits 2 seconds before calling the gameOver function
        if player.colliderect(misList[i]):
            explosionSound.play()
            screen.blit(explosion, (obX + obW/2 - explosionSize[0]/2, obY + obH/2 - explosionSize[1]/2))
            pygame.display.update()
            time.sleep(1.5)
            gameOver()
        #if the score is a multiple of 10 and move is False, then the missiles will begin to move down the screen
        if sC % 10 == 0 and not move and sC != 0:
            if i == 0:
                misList[i][0] = random.randint(10,170)
            elif i == 1:
                misList[i][0] = random.randint(210,370)
            elif i == 2:
                misList[i][0] = random.randint(410, width-misList[i][3])
                move = True
    return move

#function that crates random x values for each platform at the start of the game. Returns a list of the x values for each platform
def randomPlatStart():
    platformX = []

    for i in range(8):
        #if i is greater than 0 (not the first platform) all of the platform positions will be based of the previous location
        if i > 0:
            platXPrev = platformX[i-1]
            #if the previous platform is too close to the right of the screen, the next platform will spawn to the left
            if platXPrev + 220 >= width:
                num = random.randint(platXPrev - 220, platXPrev - 60)
            # if the previous platform is too close to the left of the screen, the next platform will spawn to the right
            elif platXPrev - 140 <= 0:
                num = random.randint(platXPrev + 140, platXPrev + 300)
            #if the previous platform was in the middle of the screen, the next platform will either spawn to the left or right of it
            else:
                num = random.randint(1, 2)
                if num == 1:
                    num = random.randint(0, platXPrev - 60)
                elif num == 2:
                    num = random.randint(platXPrev + 140, width - 80)
        #if it's the very first platform, any x value will be chosen
        else:
            num = random.randint(0,width-80)
        platformX.append(num)
    return platformX

#function that creates random colours for each platform at the start of the game. Returns a list of all the colours for each platform
def randomColoursStart():
    colours = [[],[],[],[],[],[],[],[],[],[]]

    for i in range(8):
        #finds random red, green, blue values then adds them to a list
        r, g, b = random.randint(1, 255), random.randint(1, 255), random.randint(1, 255)
        colours[i].append(r)
        colours[i].append(g)
        colours[i].append(b)
    return colours

#calling the title page function, which runs the whole program (the other pages are called from within this function)
titlePage()