import pygame, attackDic as ad, numpy as np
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
        self.stunTime = 0

        #phycis stuff
        self.velocity = [0, 0]
        self.onGround = False
        self.x = x
        self.y = y
        self.gravity = 9.8
        self.friction = 9.8
        self.airDrag = 14
        self.facing = 1  # 1 for right, -1 for left

        #attack stuf
        self.blocking = False
        self.attacking = False
        self.currentAttack = None
        self.currentAttackName = "idle"
        self.attackEndTime = 0
        self.endLagTime = 0
        self.hasHit = False
        self.hit = pygame.Rect(0, 0, 0, 0)

        # Load, scale, and flip all sprites into a dictionary
        sprite_paths = {
            "idle": "assets/testPlayer.png",
            "jab": "assets/testPlayerJab.png",
            "kick": "assets/testPlayerKick.png",
            "airJab": "assets/testPlayerJab.png", #Too lazy to make a new pic
            "airKick": "assets/testPlayerKick.png",
            "downSlam": "assets/testPlayerDownSlam.png",
            "uppercut": "assets/testPlayerUppercut.png"
        }

        self.sprites = {}
        for name, path in sprite_paths.items():
            rawImage = pygame.image.load(path).convert_alpha()
            imgRight = pygame.transform.scale(rawImage, (50, 100))
            imgLeft = pygame.transform.flip(imgRight, True, False)
            self.sprites[name] = (imgRight, imgLeft)

        # recgt
        self.rect = pygame.Rect(self.x, self.y, 50, 100)

    def update(self,dt):
        isStunned = pygame.time.get_ticks() < self.stunTime
        key = pygame.key.get_pressed()
        if self.facing == 1:
            self.holdingForward = key[pygame.K_d]
            self.holdingBackward = key[pygame.K_a]
        else:
            self.holdingForward = key[pygame.K_a]
            self.holdingBackward = key[pygame.K_d]
        self.holdingUp = key[pygame.K_w]
        self.holdingDown = key[pygame.K_s]

        if key[pygame.K_g]:
            print(self.velocity)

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
                self.onGround = True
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
            self.onGround = True
        else:
            self.onGround = False 
    
        if self.x + 50 >= WIDTH:
            self.x = WIDTH - 50
        elif self.x <= 0:
            self.x = 0

        if self.onGround:
            self.velocity[0] -= self.velocity[0] * self.friction * dt
        else:
            self.velocity[1] += self.gravity * dt
            self.velocity[0] -= self.velocity[0] * self.airDrag * dt

        if self.attacking or isStunned:
            return
        if key[pygame.K_SPACE] and self.onGround:
            self.velocity[1] = -self.jump_power
            self.onGround = False
        if key[pygame.K_a]:
            self.velocity[0] -= self.speed * dt
            self.facing = -1
        if key[pygame.K_d]:
            self.velocity[0] += self.speed * dt
            self.facing = 1
        self.startAttack()
        self.rect.topleft = (round(self.x), round(self.y))
        self.updateStun()

    def collision(self):
        if player.rect.colliderect(dummy.rect):
            pass

    def startAttack(self):
        now = pygame.time.get_ticks()
        if self.attacking or now < self.endLagTime:
            return

        keys = pygame.key.get_pressed()
        if keys[pygame.K_j] and self.onGround and self.holdingUp:
            attackName = "uppercut"
        elif keys[pygame.K_j] and not self.onGround:
            attackName = "airJab"
        elif keys[pygame.K_j]:
            attackName = "jab"
        elif keys[pygame.K_k] and not self.onGround and self.holdingDown:
            attackName = "downSlam"
        elif keys[pygame.K_k] and not self.onGround:
            attackName = "airKick"
        elif keys[pygame.K_k] and self.onGround:
            attackName = "kick"
        else:
            return

        self.currentAttackName = attackName
        self.currentAttack = ad.ATTACKS[attackName]
        self.attacking = True
        self.hasHit = False

        self.attackEndTime = now + self.currentAttack["duration"]
        self.endLagTime = now + self.currentAttack["endLag"]

        direction = self.facing
        self.velocity[0] += self.currentAttack["playerForceX"] * np.sign(direction)
        self.velocity[1] += self.currentAttack["playerForceY"]

    def updateAttack(self):
        now = pygame.time.get_ticks()

        if self.attacking:
            if now >= self.attackEndTime:
                self.attacking = False
                self.currentAttackName = "idle"
                self.hit.size = (0, 0)
                return
            atk = self.currentAttack

            if self.facing == 1:
               hitX = self.rect.right + atk["offsetX"]
            else:
               hitX = self.rect.left - atk["width"] - atk["offsetX"]

            hitY = self.rect.top + atk["offsetY"]
            self.hit = pygame.Rect(hitX, hitY, atk["width"], atk["height"])

            if self.hit.colliderect(dummy.rect):
                if not self.hasHit:
                    self.hasHit = True
                    if dummy.blocking:
                        dummy.takeDamage(self.currentAttack["damage"] * 0.1)
                    else:
                        dummy.takeDamage(self.currentAttack["damage"])
                    playerPos = self.rect.center
                    dummyPos = dummy.rect.center
                    direction = dummyPos[0] - playerPos[0]
                    if dummy.blocking:
                        dummy.velocity[0] += self.currentAttack["knockbackX"] * np.sign(direction) * 0.5
                        dummy.velocity[1] += self.currentAttack["knockbackY"] * 0.5
                    else:
                        dummy.velocity[0] += self.currentAttack["knockbackX"] * np.sign(direction)
                        dummy.velocity[1] -= self.currentAttack["knockbackY"]

                    dummy.stun(self.currentAttack["stun"])

    def healthBar(self):
        bar_width = 200
        bar_height = 10
        current_width = (self.health / 100) * bar_width

        # Background (dark gray/red) and foreground (white/green) on the left
        pygame.draw.rect(screen, (60, 60, 60), (10, 10, bar_width, bar_height))
        pygame.draw.rect(screen, (255, 255, 255), (10, 10, current_width, bar_height))

    def stun(self, duration):
        now = pygame.time.get_ticks()
        self.stunTime = now + duration

    def updateStun(self):
        if pygame.time.get_ticks() < self.stunTime:
            self.color = (255, 0, 0)
        else:
            self.color = (0, 255, 0)
            self.stunTime = 0

    def takeDamage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0

    def draw(self):
        # draw health bar
        self.healthBar()

        # Use the active attack sprite if one exists, otherwise default to "idle"
        state = self.currentAttackName if (self.attacking and self.currentAttackName in self.sprites) else "idle"
        imgRight, imgLeft = self.sprites[state]

        if self.facing == -1:
            screen.blit(imgLeft, self.rect)
        else:
            screen.blit(imgRight, self.rect)

        self.updateStun()
        if self.attacking:
            if hasattr(self, "hit"):
                pygame.draw.rect(screen, (255, 255, 0), self.hit, 2)

class testDummy:
    def __init__(self,x,y):
        self.health = 100
        self.color = (0, 255, 0)
        self.stunTime = 0
        self.stuned = False

        self.velocity = [0, 0]
        self.on_ground = False
        self.x = x
        self.y = y
        self.gravity = 9.8
        self.friction = 9.8
        self.airDrag = 14
        self.bounceCoe = 0.6

        self.rect = pygame.Rect(self.x,self.y,50,100)
    def update(self,dt):

        self.x += self.velocity[0]
        self.y += self.velocity[1]


        if self.stuned and self.y + 100 >= HEIGHT:
            self.velocity[1] = self.velocity[1] * -self.bounceCoe

        if self.velocity[0] >= 10:
            self.velocity[0] = 10
        elif self.velocity[0] <= -10:
            self.velocity[0] = -10

        if self.velocity[1] >= 10:
            self.velocity[1] = 10
        elif self.velocity[1] <= -10:
            self.velocity[1] = -10

        if self.y + 100 >= HEIGHT and not self.stuned:
            self.y = HEIGHT - 100
            self.velocity[1] = 0

        if self.y + 100 >= HEIGHT:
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
            self.velocity[0] -= self.velocity[0] * self.airDrag * dt

        self.rect.topleft = (round(self.x), round(self.y))
        if self.rect.colliderect(player.rect):
            if self.velocity[0] > 0:
                self.rect.right = player.rect.left
            elif self.velocity[0] < 0:
                self.rect.left = player.rect.right
            self.x = self.rect.x
            self.velocity[0] = 0
        self.updateStun()
        self.updateBlock()

    def block(self):
        self.color = (0, 0, 255)
        self.blocking = True
    def updateBlock(self):
        if keys[pygame.K_b]:
            self.block()
        else:
            self.blocking = False
        if self.blocking:
            self.color = (0, 0, 255)
    def stun(self, duration):
        if self.blocking:
            duration *= 0.5
        elif self.stuned and not self.on_ground:
            self.stuned = True
        now = pygame.time.get_ticks()
        self.stunTime = now + duration
    def updateStun(self):

        if self.stunTime > pygame.time.get_ticks():
            self.color = (255, 0, 0)
            self.stuned = True
            print("con 1")
        elif self.stuned and not self.on_ground:
            self.color = (255, 0, 0)
            print("con 2")
        else:
            self.color = (0, 255, 0)
            self.stunTime = 0
            self.stuned = False
            print("con 3")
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

    def physicsLine(self):
        pygame.draw.line(screen, (255, 160, 0), (self.rect.centerx, self.rect.centery), (self.rect.centerx + self.velocity[0] * 25, self.rect.centery + self.velocity[1] * 25), 2)
    def draw(self):
        self.healthBar()
        pygame.draw.rect(screen, self.color, self.rect)
        self.physicsLine()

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

    
    if keys[pygame.K_z]:
        dummy.velocity[0] -= 5
    elif keys[pygame.K_x]:
        dummy.velocity[0] += 5
    elif keys[pygame.K_c]:
        dummy.velocity[1] -= 5

    if keys[pygame.K_1]:
        dummy.stun(100)
    if keys[pygame.K_2]:
        player.stun(100)


    if keys[pygame.K_p]:
        dummy.takeDamage(-10)
        dummy.x = 450
        dummy.y = 350
        dummy.velocity[0] = 0
        dummy.velocity[1] = 0
        dummy.stun(0)
        player.stun(0)

        player.x = 350
        player.y = 500
        player.velocity[0] = 0
        player.velocity[1] = 0

    player.update(dt)
    player.collision()
    player.updateAttack()
    dummy.update(dt)
    screen.fill((0, 0, 0))
    player.draw()
    dummy.draw()

    pygame.display.flip()

pygame.quit()