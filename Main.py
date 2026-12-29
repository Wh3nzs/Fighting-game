import pygame

pygame.init()

WIDTH, HEIGHT = 960, 540
screen = pygame.display.set_mode((WIDTH, HEIGHT), flags=pygame.SCALED, vsync=1)
pygame.display.set_caption("Pygame Window")
clock = pygame.time.Clock()

class Player:
    def __init__(self,x,y):
        #player stats
        self.speed = 50
        self.jump_power = 5
        self.health = 100

        #phycis stuff
        self.velocity = [0, 0]
        self.on_ground = False
        self.x = x
        self.y = y
        self.gravity = 9.8
        self.friction = 9.8
        self.facing = 1  # 1 for right, -1 for left


        #attack stuf
        self.attacking = False
        self.attackDuration = 100 # Duration of the attack in milliseconds
        self.attackEndTime = 0
        self.hasHit = False
        self.hit = pygame.Rect(0, 0, 0, 0)
        self.endLagDuration = 75
        self.endLag = 0

        # recgt
        self.rect = pygame.Rect(self.x, self.y, 50, 100)
    def update(self,dt):

        #movement code
        key = pygame.key.get_pressed()
        if key[pygame.K_SPACE] and self.on_ground:
            self.velocity[1] = -self.jump_power
            self.on_ground = False
        if key[pygame.K_a]:
            self.velocity[0] -= self.speed * dt
            self.facing = -1
        if key[pygame.K_d]:
            self.velocity[0] += self.speed * dt
            self.facing = 1
            self.velocity[0] += self.speed * dt

        if key[pygame.K_g]:
            print(self.velocity)

        # if key[pygame.K_w]:
        #     idk
        # if key[pygame.K_s]:
        #     crouch

        self.x += self.velocity[0]
        self.rect.x = int(self.x)

        if self.rect.colliderect(dummy.rect):
            if self.velocity[0] > 0:      # Player moving right -> stop at dummy's left
                self.rect.right = dummy.rect.left
            elif self.velocity[0] < 0:    # Player moving left -> stop at dummy's right
                self.rect.left = dummy.rect.right
            self.x = self.rect.x
            self.velocity[0] = 0
        self.y += self.velocity[1]
        self.rect.y = int(self.y)
        if self.rect.colliderect(dummy.rect):
            if self.velocity[1] > 0:      # Player falling -> land on top of dummy
                self.rect.bottom = dummy.rect.top
                self.on_ground = True
            elif self.velocity[1] < 0:    # Player jumping -> hit bottom of dummy
                self.rect.top = dummy.rect.bottom
            self.y = self.rect.y
            self.velocity[1] = 0

        if self.velocity[0] >= 10:
            self.velocity[0] = 10
        elif self.velocity[0] <= -10:
            self.velocity[0] = -10

        if self.velocity[1] >= 10:
            self.velocity[1] = 10
        elif self.velocity[1] <= -10:
            self.velocity[1] = -10

        if self.y + 100 >= HEIGHT:
            self.y = HEIGHT - 100
            self.velocity[1] = 0
            self.on_ground = True
        else:
            self.on_ground = False

        if self.x + 50 >= WIDTH:
            self.x = WIDTH - 50
        elif self.x <= 0:
            self.x = 0

        if self.on_ground:
            self.velocity[0] -= self.velocity[0] * self.friction * dt
        else:
            self.velocity[1] += self.gravity * dt
            # The plaeyr moves too fucking fast in the air so this shoudl make them move slower
            self.velocity[0] -= self.velocity[0] * self.friction * dt

        self.rect.topleft = (round(self.x), round(self.y))
    def collision(self):
        if player.rect.colliderect(dummy.rect):
            pass
    def startAttack(self):
        if not self.attacking and self.endLag == 0:
            self.attacking = True
            self.hasHit = False
            self.attackEndTime = pygame.time.get_ticks() + self.attackDuration
    def updateAttack(self):
        if self.endLag > 0:
            self.endLag -= 1
            return
        if self.endLag < 0:
            self.endLag = 0
        currentTime = pygame.time.get_ticks()
        if self.attacking and currentTime >= self.attackEndTime:
            self.attacking = False
            self.hasHit = False
            self.endLag = self.endLagDuration
            return
        if not self.attacking:
            return
        if self.attacking:
            if self.facing == 1:
                self.hit = pygame.Rect(self.rect.right, self.rect.top, 50, 50)
            else:
                self.hit = pygame.Rect(self.rect.left - 50, self.rect.top, 50, 50)

        if not self.hasHit and self.hit.colliderect(dummy.rect):
            self.hasHit = True
            dummy.takeDamage(10)
            hitCenter = pygame.math.Vector2(self.hit.center)
            dummyCenter = pygame.math.Vector2(dummy.rect.center)
            direction = dummyCenter - hitCenter
            distance = direction.length()

            if distance > 0:
                direction /= distance
                dummy.velocity[0] += direction.x * 10
                dummy.velocity[1] += direction.y * 10
    def healthBar(self):
        bar_width = 200
        bar_height = 10
        current_width = (self.health / 100) * bar_width

        # Background (dark gray/red) and foreground (white/green) on the left
        pygame.draw.rect(screen, (60, 60, 60), (10, 10, bar_width, bar_height))
        pygame.draw.rect(screen, (255, 255, 255), (10, 10, current_width, bar_height))


    def takeDamage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0

    def draw(self):
        # draw health bar
        self.healthBar()
        pygame.draw.rect(screen, (255, 0, 0),self.rect)
        if self.attacking:
            if hasattr(self, "hit"):
                pygame.draw.rect(screen, (255, 255, 0), self.hit)



class testDummy:
    def __init__(self,x,y):
        self.health = 100
        self.velocity = [0, 0]
        self.on_ground = False
        self.x = x
        self.y = y
        self.gravity = 9.8
        self.friction = 9.8

        self.rect = pygame.Rect(self.x,self.y,50,100)
    def update(self,dt):

        self.x += self.velocity[0]
        self.y += self.velocity[1]



        if self.velocity[0] >= 10:
            self.velocity[0] = 10
        elif self.velocity[0] <= -10:
            self.velocity[0] = -10

        if self.velocity[1] >= 10:
            self.velocity[1] = 10
        elif self.velocity[1] <= -10:
            self.velocity[1] = -10

        if self.y + 100 >= HEIGHT:
            self.y = HEIGHT - 100
            self.velocity[1] = 0
            self.on_ground = True
        else:
            self.on_ground = False

        if self.x + 50 >= WIDTH:
            self.x = WIDTH - 50
        elif self.x <= 0:
            self.x = 0

        if self.on_ground:
            self.velocity[0] -= self.velocity[0] * self.friction * dt
        else:
            self.velocity[1] += self.gravity * dt
            # The plaeyr moves too fucking fast in the air so this shoudl make them move slower
            self.velocity[0] -= self.velocity[0] * self.friction * dt

        self.rect.topleft = (round(self.x), round(self.y))
        if self.rect.colliderect(player.rect):
            if self.velocity[0] > 0:
                self.rect.right = player.rect.left
            elif self.velocity[0] < 0:
                self.rect.left = player.rect.right
            self.x = self.rect.x
            self.velocity[0] = 0
    def takeDamage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0
    def healthBar(self):
        bar_width = 200
        bar_height = 10
        current_width = (self.health / 100) * bar_width
        x_pos = WIDTH - bar_width - 10

        # Background on the right
        pygame.draw.rect(screen, (60, 60, 60), (x_pos, 10, bar_width, bar_height))
        # Foreground shrinks from left to right by shifting its x-position
        pygame.draw.rect(screen, (255, 255, 255), (x_pos + (bar_width - current_width), 10, current_width, bar_height))
    def draw(self):
        self.healthBar()
        pygame.draw.rect(screen, (0, 255, 0),self.rect)

dummy = testDummy(450,350)
player = Player(350, 500)

running = True
mode = ["none", "test"]
while running:
    dt = clock.tick(60) / 1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    
    if keys[pygame.K_j]:
        dummy.velocity[0] -= 5
    elif keys[pygame.K_l]:
        dummy.velocity[0] += 5
    elif keys[pygame.K_i]:
        dummy.velocity[1] -= 5

    if keys[pygame.K_f]:
        player.startAttack()

    if keys[pygame.K_p]:
        player.takeDamage(10)

    player.update(dt)
    player.collision()
    player.updateAttack()
    dummy.update(dt)
    screen.fill((0, 0, 0))
    player.draw()
    dummy.draw()

    pygame.display.flip()

pygame.quit()