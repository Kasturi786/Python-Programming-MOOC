import pygame, random
 
 
def draw_contour_rect(surface, width, color, rect, rect_max_width):
    pygame.draw.line(surface, color, (rect.x, rect.y), (rect.x + rect_max_width, rect.y), width)
    pygame.draw.line(surface, color, (rect.x, rect.y), (rect.x, rect.y + rect.height), width)
    pygame.draw.line(surface, color, (rect.x, rect.y + rect.height), (rect.x + rect_max_width, rect.y + rect.height), width)
    pygame.draw.line(surface, color, (rect.x + rect_max_width, rect.y), (rect.x + rect_max_width, rect.y + rect.height), width)
 
def is_out_of_bounds(rect):
    return rect.x < 0 or rect.x > Config.win_width or rect.y < 0 or rect.y > Config.win_height
 
 
class Stopwatch:
    def __init__(self):
        self.time = 0.0
        self.running = False
 
    def start(self):
        self.running = True
 
    def stop(self):
        self.running = False
 
    def reset(self):
        self.time = 0.0
 
    def get_time(self):
        return self.time
 
    def update(self, dt):
        if self.running:
            self.time += dt 
 
 
class Timer:
    def __init__(self, duration: float):
        self.duration = duration
        self.remaining = 0.0
    
    def start(self):
        self.remaining = self.duration
    
    def stop(self):
        self.remaining = 0.0
 
    def update(self, dt: float):
        if self.remaining > 0:
            self.remaining -= dt
            if self.remaining < 0:
                self.remaining = 0
        
    def active(self) -> bool:
        return self.remaining > 0
    
    def finished(self) -> bool:
        return self.remaining <= 0
 
 
class HpOrb:
    def __init__(self):
        self.radius = 7
        self.width = self.radius * 2
        self.height = self.radius * 2
        self.rect = pygame.Rect(-50, -50, self.width, self.height)
 
        self.active_timer = Timer(6.0)
        self.inactive_timer = Timer(10.0)
    
    def spawn(self, x: int, y: int):
        self.rect.x = x
        self.rect.y = y
        self.active_timer.start()
        self.state = "active"
 
    def despawn(self):
        self.rect.x = -50
        self.rect.y = -50
        self.inactive_timer.start()
        self.state = "inactive"
    
    def collect(self, player):
        self.despawn()
        player.hp_up()
 
    def update(self, dt, world):
        if self.state == "active":
            self.active_timer.update(dt)
            if self.active_timer.finished():
                self.despawn()
        
        if self.state == "inactive":
            self.inactive_timer.update(dt)
            if self.inactive_timer.finished():
                avoid = world.get_spawn_blockers(self)
                x, y = world.find_valid_spawn_pos(self.width, self.height, avoid)
                self.spawn(x, y)
 
    def draw(self, surface):
        pygame.draw.circle(surface, Config.hp_red, self.rect.center, self.radius)
 
 
class Die:
    def __init__(self):
        self.roll()
 
        self.width = 25
        self.height = 25
        self.rect = pygame.Rect(-50, -50, self.width, self.height)
 
        self.active_timer = Timer(6.0)
        self.inactive_timer = Timer(2.0)
        self.roll_timer = Timer(0.5)
        self.value_timer = Timer(1.0)
        
        self.current_target = None
 
        self.damage_applied = False
        self.state = "active"
        self.active_timer.start()
 
    def roll(self):
        self.value = random.randint(1, 6)
 
    def spawn(self, x: int, y: int):
        self.rect.x = x
        self.rect.y = y
        self.state = "active"
        self.active_timer.start()
        self.roll()
 
    def despawn(self):
        self.rect.x = -50
        self.rect.y = -50
        self.inactive_timer.start()
        self.state = "inactive"    
    
    def collect(self):
        if self.state != "active":
            return
        self.state = "collected"
        self.roll_timer.start()
        self.active_timer.stop()
    
    def update(self, dt, world):
        if self.state == "active":
            self.active_timer.update(dt)
            if self.active_timer.finished():
                self.despawn()
        
        elif self.state == "collected":
            self.roll_timer.update(dt)
            if self.roll_timer.finished():
                self.state = "show_value"
                self.value_timer.start()
                self.damage_applied = False
        
        elif self.state == "show_value":
            self.value_timer.update(dt)
            if self.value_timer.finished():
                self.despawn()
                self.current_target = None
 
        elif self.state == "inactive":
            self.inactive_timer.update(dt)
            if self.inactive_timer.finished():
                avoid = world.get_spawn_blockers(self)
                x, y = world.find_valid_spawn_pos(self.width, self.height, avoid)
                self.spawn(x, y)
    
    def get_closest_enemy(self, enemies):
        closest_enemy = None
        closest_dist_sq = float("inf")
 
        die_center = self.rect.center
 
        for enemy in enemies:
            if is_out_of_bounds(enemy.rect):
                continue
        
            dx = enemy.rect.centerx - die_center[0]
            dy = enemy.rect.centery - die_center[1]
            dist_sq = dx * dx + dy * dy
 
            if dist_sq < closest_dist_sq:
                closest_dist_sq = dist_sq
                closest_enemy = enemy
        
        return closest_enemy
 
    def apply_damage_if_needed(self, enemies):
        if self.state != "show_value":
            return
        if self.damage_applied:
            return
 
        self.current_target = self.get_closest_enemy(enemies)
 
        if self.current_target is not None:
            self.current_target.take_damage(self.value)
 
        self.damage_applied = True
 
    def draw(self, surface):
        color = Config.white
        if self.state == "collected" and int(pygame.time.get_ticks() / 50) % 2 == 0:
            color = Config.black  #blink
        pygame.draw.rect(surface, color, self.rect)
        draw_contour_rect(surface, 2, Config.black, self.rect, self.rect.width)
        
        if self.state == "show_value":
            #draw pips
            pip_radius = 3
            offset = pip_radius / 2
            quarter_w = self.rect.width * 0.25 + offset
            half_w = self.rect.width * 0.5 + offset
            three_quarter_w = self.rect.width * 0.75 + offset
 
            quarter_h = self.rect.height * 0.25 + offset
            half_h = self.rect.height * 0.5 + offset
            three_quarter_h = self.rect.height * 0.75 + offset
            
            center = {
                "top-left" : (self.rect.x + quarter_w, self.rect.y + quarter_h),
                "top-center" : (self.rect.x + half_w, self.rect.y + quarter_h),
                "top-right" : (self.rect.x + three_quarter_w, self.rect.y + quarter_h),
                "middle-left" : (self.rect.x + quarter_w, self.rect.y + half_h),
                "middle" : (self.rect.x + half_w, self.rect.y + half_h),
                "middle-right" : (self.rect.x + three_quarter_w, self.rect.y + half_h),
                "bottom-left" : (self.rect.x + quarter_w, self.rect.y + three_quarter_h),
                "bottom-center" : (self.rect.x + half_w, self.rect.y + three_quarter_h),
                "bottom-right" : (self.rect.x + three_quarter_w, self.rect.y + three_quarter_h)
            }
 
            positions = {
                1: ["middle"],
                2: ["top-left", "bottom-right"],
                3: ["top-left", "middle", "bottom-right"],
                4: ["top-left", "top-right", "bottom-left", "bottom-right"],
                5: ["top-left", "top-right", "middle", "bottom-left", "bottom-right"],
                6: ["top-left", "top-right", "middle-left", "middle-right", "bottom-left", "bottom-right"]
            }
            
            if self.value < 1:
                return
            for pos in positions[self.value]:
                pygame.draw.circle(surface, Config.black, center[pos], pip_radius)
            
 
class Player:
    def __init__(self, image):
        self.robot_img = image
        self.image = self.robot_img
        self.rect = self.image.get_rect()
        self.rect.x = Config.win_width // 2 - self.rect.width // 2
        self.rect.y = Config.win_height // 2 - self.rect.height // 2
        self.dx = 0
        self.dy = 0
 
        self.base_speed = 5
        self.boosted_speed = 7
        self.speed = self.base_speed
        self.trying_to_use_speed_boost = False
        self.stamina_depleted = False
        self.max_stamina = 100
        self.stamina = self.max_stamina
        self.stamina_drain_rate = 100 / 2
        self.stamina_regen_rate = 100 / 3
 
        self.max_hp = 5
        self.hp = self.max_hp
        self.invulnerability = Timer(3.0)
    
    def handle_input(self, keys):
        self.dx = 0
        self.dy = 0
 
        if keys[pygame.K_LEFT]:
            self.dx = -self.speed
        if keys[pygame.K_RIGHT]:
            self.dx = self.speed
        if keys[pygame.K_UP]:
            self.dy = -self.speed
        if keys[pygame.K_DOWN]:
            self.dy = self.speed
    
    def update_speed_boost(self, dt):
        if self.trying_to_use_speed_boost and not self.stamina_depleted:
            self.speed = self.boosted_speed
            self.stamina -= self.stamina_drain_rate * dt
 
        else:
            self.speed = self.base_speed
            self.stamina += self.stamina_regen_rate * dt
        
        if self.stamina <= 0:
            self.stamina = 0
            self.stamina_depleted = True
 
        if self.stamina >= self.max_stamina:
            self.stamina = self.max_stamina
            self.stamina_depleted = False
    
    def update(self, dt, red_robot):
        self.update_speed_boost(dt)
        self.invulnerability.update(dt)
 
        if self.invulnerability.active():
            self.image = red_robot
        else:
            self.image = self.robot_img
 
    def hp_up(self):
        if self.hp > 0 and self.hp < self.max_hp:
            self.hp += 1
 
 
class Enemy:
    def __init__(self, image):
        self.image = image
        self.rect = self.image.get_rect()
 
        self.max_hp = 6
        self.hp = self.max_hp
 
        self.variation_timer = Timer(1.0)
        self.variation_timer.start()
 
        self.spawn()
        self.randomize_speed()
        self.randomize_target_offset()
 
        self.state = "alive"
 
    def spawn(self):
        spawn_direction = random.choice(["left", "right", "top", "bottom"])
        min_distance = 100
        max_distance = 1400
 
        if spawn_direction == "left":
            self.rect.x = -random.randint(min_distance, max_distance)
            self.rect.y = random.randint(-max_distance, Config.win_height)
        elif spawn_direction == "right":
            self.rect.x = random.randint(Config.win_width + min_distance, Config.win_width + max_distance)
            self.rect.y = random.randint(0, Config.win_height + max_distance)
        elif spawn_direction == "top":
            self.rect.x = random.randint(0, Config.win_width + max_distance)
            self.rect.y = -random.randint(min_distance, max_distance)
        elif spawn_direction == "bottom":
            self.rect.x = random.randint(-max_distance, Config.win_width)
            self.rect.y = random.randint(Config.win_height + min_distance, Config.win_height + max_distance)
 
    def randomize_target_offset(self):
        self.target_offset_x = random.randint(-150, 150)
        self.target_offset_y = random.randint(-150, 150)
 
    def randomize_speed(self):
        self.speed = random.choice([1.3, 1.5, 1.7, 1.9, 2.3])
 
    def add_random_movement(self):
        self.dx += random.choice([-1.5, 0, 1.5])
        self.dy += random.choice([-1.5, 0, 1.5])
 
    def resolve_wall_collision(self, axis, walls):
        for i in range(4, 8):
            if self.rect.colliderect(walls[i]):
 
                if axis == "x":
                    if self.dx > 0:
                        self.rect.right = walls[i].left
                    elif self.dx < 0:
                        self.rect.left = walls[i].right
                    self.dx = 0
 
                elif axis == "y":
                    if self.dy > 0:
                        self.rect.bottom = walls[i].top
                    elif self.dy < 0:
                        self.rect.top = walls[i].bottom
                    self.dy = 0
 
    def move(self, player: Player, dt, walls):
        #follow player
        self.dx = 0
        self.dy = 0
 
        if self.rect.x < player.rect.x + self.target_offset_x:
            self.dx = self.speed
        elif self.rect.x > player.rect.x + self.target_offset_x:
            self.dx = -self.speed
 
        if self.rect.y < player.rect.y + self.target_offset_y:
            self.dy = self.speed
        elif self.rect.y > player.rect.y + self.target_offset_y:
            self.dy = -self.speed
 
        #movement variation
        self.variation_timer.update(dt)
 
        if self.variation_timer.finished():
            self.randomize_target_offset()
            self.randomize_speed()
            self.add_random_movement()
            self.variation_timer.start()
 
        #move
        self.rect.x += self.dx
        self.resolve_wall_collision("x", walls)
        self.rect.y += self.dy
        self.resolve_wall_collision("y", walls)
    
    def take_damage(self, amount: int):
        self.hp -= amount
        if self.hp <= 0:
            self.state = "dead"
    
    def respawn(self):
        self.hp = self.max_hp
        self.state = "alive"
        self.spawn()
    
    def update(self, player, dt, walls):
        if self.state == "alive":
            self.move(player, dt, walls)
        elif self.state == "dead":
            self.respawn()
            return "killed"
    
    def draw(self, surface):
        surface.blit(self.image, self.rect)
 
        #hp bar
        hp_bar_max_width = 50
        hp_bar = pygame.Rect(self.rect.x, self.rect.y + 75, hp_bar_max_width / self.max_hp * self.hp, 4)
        pygame.draw.rect(surface, Config.hp_red, hp_bar)
        draw_contour_rect(surface, 1, Config.black, hp_bar, hp_bar_max_width)
 
 
class Config:
    game_name = "Dice or Die"
    FPS = 60
    win_width = 800
    win_height = 600
 
    #color codes
    gray = (90, 90, 90)
    light_gray = (225, 225, 225)
    blue_purple = (153, 153, 255)
    black = (0, 0, 0)
    white = (255, 255, 255)
    dark_blue = (0, 0, 200)
    hp_red = (220, 0, 0)
    stamina_green = (0, 180, 0)
    orange = (255, 128, 0)
 
 
 
class World:
    def __init__(self, player, walls, width, height):
        self.player = player
        self.walls = walls
        self.width = width
        self.height = height
 
    def find_valid_spawn_pos(self, obj_width, obj_height, avoid_rects=None, max_attempts=100):
        if avoid_rects is None:
            avoid_rects = []
 
        for _ in range(max_attempts):
            x = random.randint(0, self.width - obj_width)
            y = random.randint(70, self.height - obj_height)
 
            test_rect = pygame.Rect(x, y, obj_width, obj_height)
 
            if any(test_rect.colliderect(wall) for wall in self.walls):
                continue
 
            if test_rect.colliderect(self.player.rect):
                continue
 
            if any(test_rect.colliderect(rect) for rect in avoid_rects):
                continue
 
            return x, y
 
        raise RuntimeError("Could not find valid spawn position")
    
    def get_spawn_blockers(self, exclude=None):
        blockers = []
 
        for p in self.hp_orbs + self.dice:
            if p is not exclude and p.state != "inactive":
                blockers.append(p.rect)
        
        return blockers
 
 
class DiceOrDie:
    def __init__(self):
        pygame.init()
        
        self.system_setup()
        self.game_config()
        self.load_images()
        self.new_game()
        self.main_loop()
 
 
    #--Setup
    def system_setup(self):
        pygame.display.set_caption(Config.game_name)
        self.window = pygame.display.set_mode((Config.win_width, Config.win_height))
        self.clock = pygame.time.Clock()
    
    def game_config(self):
        self.enemy_amount = 10
        self.dice_amount = 16
        self.hp_orb_amount = 1
    
    def load_images(self):
        self.robot_img = pygame.image.load("robot.png").convert_alpha()
        self.monster_img = pygame.image.load("monster.png")
        
        #create red robot from original
        self.red_robot_img = pygame.Surface(self.robot_img.get_size()).convert_alpha()
        self.red_robot_img.fill((255, 0, 0, 255))  #(R,G,B,A)
        self.red_robot_img.blit(self.robot_img, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    
    def build_map(self):
        self.walls = []
        bord_thickness = 20
        self.walls.append(pygame.Rect(0, 50, Config.win_width, bord_thickness))    #top border
        self.walls.append(pygame.Rect(0, 580, Config.win_width, bord_thickness))   #bottom border
        self.walls.append(pygame.Rect(0, 70, bord_thickness, Config.win_height - 90))    #left border
        self.walls.append(pygame.Rect(780, 70, bord_thickness, Config.win_height - 90))  #right border
 
        obst_thickness = 40
 
        top_width = obst_thickness
        top_height = 100
        self.walls.append(pygame.Rect(125, 185, top_width, top_height))  #top left obstacle
        self.walls.append(pygame.Rect(Config.win_width - obst_thickness - 125, 185, top_width, top_height))  #top right obstacle
        
        bottom_width = 225
        bottom_height = obst_thickness
        self.walls.append(pygame.Rect(125, 425, bottom_width, bottom_height))  #bottom left obstacle
        self.walls.append(pygame.Rect(Config.win_width - bottom_width - 125, 425, bottom_width, bottom_height))  #bottom right obstacle
    
    def create_ui(self):
        self.hp_bar_max_width = 200
        self.hp_bar = pygame.Rect(20, 10, self.hp_bar_max_width, 30)
 
        self.stamina_bar_max_width = 200
        self.stamina_bar = pygame.Rect(self.hp_bar.left + self.hp_bar_max_width + 30, 10, self.stamina_bar_max_width, 30)
 
        self.big_font = pygame.font.SysFont(None, 54)
        self.small_font = pygame.font.SysFont(None, 30)
 
    def create_enemies(self):
        self.enemies = []
        for _ in range(self.enemy_amount):
            self.enemies.append(Enemy(self.monster_img))
    
    def create_pickups(self):
        self.dice = [Die() for _ in range(self.dice_amount)]
        self.hp_orbs = [HpOrb() for _ in range(self.hp_orb_amount)]
 
        self.spawn_all_pickups()
    
    def spawn_all_pickups(self):
        pickups = self.hp_orbs + self.dice
 
        for pickup in pickups:
            avoid = [p.rect for p in pickups if p is not pickup and p.state != "inactive"]
            x, y = self.world.find_valid_spawn_pos(pickup.width, pickup.height, avoid)
            pickup.spawn(x, y)
 
    def new_game(self):
        self.build_map()
        self.create_ui()
        self.player = Player(self.robot_img)
        self.world = World(self.player, self.walls, Config.win_width, Config.win_height)
        self.create_enemies()
        self.create_pickups()
        self.world.dice = self.dice
        self.world.hp_orbs = self.hp_orbs
        self.kills = 0
        self.survival_timer = Stopwatch()
        self.survival_timer.start()
        self.points = 0
        self.state = "running"
 
 
    #--Input / events
    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if self.state == "running":
                    if event.key == pygame.K_SPACE and self.player.stamina > 0:
                        self.player.trying_to_use_speed_boost = True
                
                elif self.state == "game_over":
                    if event.key == pygame.K_n:
                        pygame.quit()
                        raise SystemExit
                    
                    elif event.key == pygame.K_y: 
                        self.new_game()
            
            elif event.type == pygame.KEYUP:
                if self.state == "running":
                    if event.key == pygame.K_SPACE:
                        self.player.trying_to_use_speed_boost = False
            
            elif event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
 
    def handle_player_input(self):
        keys = pygame.key.get_pressed()
        self.player.handle_input(keys)
 
 
    #--Update / game logic
    def resolve_player_wall_collision(self, axis):
        for wall in self.walls:
            if self.player.rect.colliderect(wall):
                
                #horizontal collision
                if axis == "x":
                    if self.player.dx > 0:
                        self.player.rect.right = wall.left
                    elif self.player.dx < 0:
                        self.player.rect.left = wall.right
                
                #vertical collision
                if axis == "y":
                    if self.player.dy > 0:
                        self.player.rect.bottom = wall.top
                    elif self.player.dy < 0:
                        self.player.rect.top = wall.bottom
 
    def resolve_player_enemy_collision(self):
        for enemy in self.enemies:
            if self.player.rect.colliderect(enemy.rect):
                if self.player.invulnerability.finished():
                    self.player.invulnerability.start()
            
                    self.player.hp -= 1
                
    def update_player(self, dt):
        self.resolve_player_enemy_collision()
        self.player.update(dt, self.red_robot_img)
        
        self.player.rect.x += self.player.dx
        self.resolve_player_wall_collision(axis="x")
 
        self.player.rect.y += self.player.dy
        self.resolve_player_wall_collision(axis="y")
 
    def update_enemies(self, dt):
        for enemy in self.enemies:
            event = enemy.update(self.player, dt, self.walls)
 
            if event == "killed":
                self.kills += 1
        
        for die in self.dice:
            die.apply_damage_if_needed(self.enemies)
            
    def update_dice(self, dt):
        for die in self.dice:
            if die.state == "active" and self.player.rect.colliderect(die.rect):
                die.collect()
            die.update(dt, self.world)
 
    def update_hp_orbs(self, dt):
        for hp_orb in self.hp_orbs:
            if hp_orb.state == "active" and self.player.rect.colliderect(hp_orb.rect):
                hp_orb.collect(self.player)
            hp_orb.update(dt, self.world)
    
    def update_points(self):
        self.points =  int(self.survival_timer.get_time()) * 2 + (self.kills * 5)
 
    def update(self, dt):
        if self.player.hp <= 0:
            self.state = "game_over"
        if self.state == "running":
            self.survival_timer.update(dt)
            self.handle_player_input()
            self.update_player(dt)
        self.update_dice(dt)
        self.update_hp_orbs(dt)
        self.update_enemies(dt)
        self.update_points()
 
 
    #--Rendering
    def draw_map(self):
        for wall in self.walls:
            pygame.draw.rect(self.window, Config.gray, wall)
            draw_contour_rect(self.window, 2, Config.black, wall, wall.width)    
 
    def draw_ui(self):
        #player hp bar
        self.hp_bar.width = self.hp_bar_max_width / self.player.max_hp * self.player.hp
        pygame.draw.rect(self.window, Config.hp_red, self.hp_bar)
        draw_contour_rect(self.window, 4, Config.black, self.hp_bar, self.hp_bar_max_width)
        n = self.hp_bar_max_width / self.player.max_hp
        for _ in range(self.player.max_hp):
            pygame.draw.line(self.window, Config.black, (self.hp_bar.x + n, self.hp_bar.y + self.hp_bar.height), (self.hp_bar.x + n, self.hp_bar.y))
            n += 40
        
        #stamina bar
        self.stamina_bar.width = self.stamina_bar_max_width / self.player.max_stamina * self.player.stamina
        pygame.draw.rect(self.window, Config.stamina_green, self.stamina_bar)
        draw_contour_rect(self.window, 4, Config.black, self.stamina_bar, self.stamina_bar_max_width)
        stamina_text = self.small_font.render(f"Hold space", True, Config.white)
        self.window.blit(stamina_text, (299, 16))
        
        #points
        stopwatch_text = self.big_font.render(f"Pts: {self.points}", True, Config.white)
        self.window.blit(stopwatch_text, (Config.win_width - 300, 10))
 
        #stopwatch
        total_seconds = self.survival_timer.get_time()
        minutes, seconds = divmod(total_seconds, 60)
        current_time = f"{int(minutes):02d}:{int(seconds):02d}"
        stopwatch_text = self.big_font.render(current_time, True, Config.white)
        self.window.blit(stopwatch_text, (Config.win_width - 120, 10))
 
        if self.state == "game_over":
            game_over_text = self.big_font.render("GAME OVER! Play again? Y/N", True, Config.light_gray)
            self.window.blit(game_over_text, (133, 250))
 
    def draw_dice(self):
        for die in self.dice:
            die.draw(self.window)
    
    def draw_hp_orbs(self):
        for hp_orb in self.hp_orbs:
            pygame.draw.circle(self.window, Config.black, hp_orb.rect.center, hp_orb.radius + 2)
            hp_orb.draw(self.window)
 
    def draw_player(self):
        self.window.blit(self.player.image, self.player.rect)
 
    def draw_enemies(self):
        for enemy in self.enemies:
            enemy.draw(self.window)
    
    def draw_attack_line(self):
        line_width = 1
        for die in self.dice:
            if die.state == "show_value" and die.current_target is not None and not is_out_of_bounds(die.current_target.rect):
                    pygame.draw.line(self.window, Config.dark_blue, die.rect.center, die.current_target.rect.center, line_width)
 
    def draw_window(self):
        self.window.fill(Config.blue_purple)
        self.draw_map()
        self.draw_dice()
        self.draw_hp_orbs()
        self.draw_player()
        self.draw_enemies()
        self.draw_attack_line()
        self.draw_ui()
        pygame.display.flip()
    
 
    #--Main loop
    def main_loop(self):
        while True:
            dt = self.clock.tick(Config.FPS) / 1000
            self.check_events()
            self.update(dt)
            self.draw_window()
    
if __name__ == "__main__":
    DiceOrDie()