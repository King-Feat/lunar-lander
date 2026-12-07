""" lander.py 
    lunar lander program using gameEngine
"""

import pygame, sceneEngine, spriteEngine, uiEngine, random, time


class Lander(spriteEngine.SuperSprite):
    def __init__(self, scene):
        spriteEngine.SuperSprite.__init__(self, scene)
        self.thrust = .1
        self.sideThrust = .05
        self.setImage("lander.gif")
        self.setAngle(90)
        self.inFlight = True
        self.wind = False  # Initialize wind state

    def checkEvents(self):
        self.checkKeys()

    def checkKeys(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_UP]:
            self.dy -= self.thrust
            self.inFlight = True

        if keys[pygame.K_LEFT]:
            self.dx -= self.sideThrust
            self.inFlight = True

        if keys[pygame.K_RIGHT]:
            self.dx += self.sideThrust
            self.inFlight = True

        if keys[pygame.K_w]:  # Toggle wind effect on/off
            self.wind = not self.wind
            print("Wind: ", "On" if self.wind else "Off")
            self.inFlight = True

        if self.wind:
            wind_force = 0.02
            if self.dx < 0: #The wind will work against you when you are trying to land to be extra annoying
                self.addForce(wind_force, 180)
            elif self.dx > 0:
                self.addForce(wind_force, 0)

        self.updateVector()

    def reset(self):
        self.x = random.randint(0, self.screen.get_width())
        self.y = random.randint(0, self.screen.get_height())
        self.rotation = (90)
        
class Platform(spriteEngine.SuperSprite):
    def __init__(self, scene):
        spriteEngine.SuperSprite.__init__(self, scene)
        self.setImage("platform.gif")
        self.reset()
        
    def reset(self):
        #pick random position on screen
        self.x = random.randint(0, self.screen.get_width())
        
        #make sure it's in bottom half of screen
        screenHeight = self.screen.get_height()
        self.y = random.randint(screenHeight/2, screenHeight)

class Game(sceneEngine.Scene):
    def __init__(self):
        sceneEngine.Scene.__init__(self)
        self.setCaption("Lunar Lander - arrow key to begin")
        self.lander = Lander(self)
        self.platform = Platform(self)
        self.lblInfo = uiEngine.Label()
        self.lblInfo.center = (320, 20)
        self.lblInfo.size = (300, 30)
        self.windToggle = uiEngine.WindToggle()  # Create an instance of WindToggle
        self.sprites = [self.lander, self.platform, self.lblInfo, self.windToggle]  # Add windToggle to the sprites list
        self.gravity = .02
    
    def update(self):
        # Add force of gravity
        if self.lander.inFlight == True:
            self.lander.addDY(self.gravity)
        self.checkLanding()
        self.updateInfo()
        
    def checkLanding(self):
        #check collisions
        if self.lander.collidesWith(self.platform):
            print("lander x position", self.lander.x)
            print("platform x position", self.platform.x)
            if self.lander.x <= (self.platform.x -15):
                self.lander.rotateBy(3)
                if self.lander.rotation > 180:
                    self.lander.rotateBy(0)
                    self.lander.reset()
                self.lander.inFlight = True
                #print('roll left')
            elif self.lander.x >= (self.platform.x +15):
                self.lander.rotateBy(-3)
                if self.lander.rotation < (1):
                    self.lander.rotateBy(0)
                    self.lander.reset()
                self.lander.inFlight = True
                #print('roll right')
            #check for good landing
            if self.lander.dx < .5:
                if self.lander.dx > -.5:
                    if self.lander.dy >= 0:
                        if self.lander.dy < 1:
                            print ("nice landing")
                        else:
                            print ("too much vertical velocity")
                    else:
                        badDY = self.lander.dy
                        print ("must approach from top %.2f" % badDY)
                else:
                    print ("going too fast to left")
            else:
                print ("going too fast to right")
            
            self.lander.dx = 0
            self.lander.dy = 0
            self.lander.updateVector()
            #self.lander.inFlight = False

    def updateInfo(self):
        info = "dx: %.2f, dy: %.2f" % (self.lander.dx, self.lander.dy)
        self.lblInfo.text = info
    
def main():
    game = Game()
    game.start()
    
if __name__ == "__main__":
    main()
