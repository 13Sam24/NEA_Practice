import pygame
import random
import time

pygame.init()

screen = pygame.display.set_mode((1620, 216))
pygame.display.set_caption("Test")

class Chunks:
    def __init__(self, w):
        self.chunk1 = [[0, 0, 1, 1, 1], [0, 1, 1, 1, 1]]
        self.chunk2 = [[1, 1, 1, 1, 1], [0, 0, 0, 1, 0]]
        self.chunk3 = [[0, 1, 0, 1, 0], [1, 0, 1, 0, 1]]
        self.chunk4 = [[1, 1, 0, 0, 0], [0, 1, 1, 1, 0]]
        self.chunk5 = [[0, 1, 1, 0, 0], [1, 0, 0, 0, 0]]
        self.chunk6 = [[1, 0, 1, 1, 0], [1, 0, 0, 0, 1]]
        self.chunk7 = [[1, 0, 0, 1, 0], [1, 0, 0, 1, 0]]
        self.chunk8 = [[1, 0, 0, 0, 0], [1, 0, 0, 1, 0]]
        self.chunk9 = [[1, 1, 0, 1, 0], [1, 1, 1, 1, 1]]
        self.chunk10 = [[1, 1, 1, 1, 1], [0, 0, 0, 1, 0]]

        self.width = w
    
    
    def display(self, screen, chunk):
        global blocks
        coordinate = [0, 108]
        location = 0
        for j in range(len(chunk)):
            for i in range(len(chunk[j])):
                if chunk[j][i] == 1:
                    Block(screen, coordinate[0], coordinate[1], 108, 108, "108block.png")
                coordinate[0] += 108
            coordinate[1] -= 108
            coordinate[0] = 0
    
    
    def chunkPicker(self, num):
        match num:
            case 0:
                self.display(screen, self.chunk1)
            case 1:
                self.display(screen, self.chunk2)
            case 2:
                self.display(screen, self.chunk3)
            case 3:
                self.display(screen, self.chunk4)
            case 4:
                self.display(screen, self.chunk5)
            case 5:
                self.display(screen, self.chunk6)
            case 6:
                self.display(screen, self.chunk7)
            case 7:
                self.display(screen, self.chunk8)
            case 8:
                self.display(screen, self.chunk9)
            case 9:
                self.display(screen, self.chunk10)

        #work here
        return

chunk = Chunks(1)

white = (255, 255, 255)



class Block:
    def __init__(self, screen, x, y, w, h, image):
        self.pos = [x, y]
        self.dimensions = [w, h]

        self.image = pygame.image.load(image).convert_alpha()
        self.rect = self.image.get_rect()
        screen.blit(self.image, (self.pos[0], self.pos[1]))


blocks = []

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #chunk.chunkPicker(random.randint(0, 10))
    chunk.chunkPicker(1)



    pygame.display.update()
    screen.fill(white)

    #pause
    pause = True

    time.sleep(1)
pygame.quit()