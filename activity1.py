import pygame
import random 

pygame.init()

sprite_change = pygame.USEREVENT + 1
background_change = pygame.USEREVENT + 2

blue = pygame.Color('blue')
lightblue = pygame.Color('lightblue')
darkblue = pygame.Color('darkblue')

yellow = pygame.Color('yellow')
orange = pygame.Color('orange')
white = pygame.Color('white')
magenta = pygame.Color('magenta')
class Sprite(pygame.sprite.Sprite):

    def __init__(self,color,height,width):

        super().__init__()

        self.image = pygame.Surface([width,height])
        self.image.fill(color)

        self.rect = self.image.get_rect()

        self.velocity = [random.choice([-1,1]),random.choice([-1,1])]

    def update(self):
        self.rect.move_ip(self.velocity)

        boundary_hit = False

        if self.rect.left <=0 or self.rect.right >= 500:
            boundary_hit = True

        if self.rect.top <=0 or self.rect.bottom >= 500:
            boundary_hit = True
    
        if boundary_hit:
            pygame.event.post(pygame.event.Event(sprite_change))
            pygame.event.post(pygame.event.Event(background_change))

    def change_color(self):
        self.image.fill(random.choice([yellow,orange,white]))
def change_background_color():
    global bg_color
    bg_color = random.choice([yellow,orange,white])
    
all_sprite_list = pygame.sprite.Group()

sp1 = Sprite(white,20,30)

sp1.rect.x = random.randint(0,480)
sp1.rect.y = random.randint(0,370)

all_sprite_list.add(sp1)

screen = pygame.display.set_mode((500,400))

pygame.display.set_caption("boundary sprite")

bg_color = blue
screen.fill(bg_color)

exit = False

clock = pygame.time.Clock()

while not exit:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True

        elif event.type == sprite_change:
            sp1.change_color()
        elif event.type == background_change:
            change_background_color()

    all_sprite_list.update()

    screen.fill(bg_color)

    all_sprite_list.draw(screen)

    pygame.display.flip()

    clock.tick(240)
pygame.quit()