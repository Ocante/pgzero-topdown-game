# Jogo PgZero - teste prático (visão de cima)
# Regras: usar PgZero; apenas random, math (opcional) e Rect (pygame) são permitidos.
import random
from pygame import Rect  # permitido pela tarefa


WIDTH, HEIGHT = 800, 600

# -------------- GLOBAL STATE --------------
game_state = "menu"      # menu | playing | over
score = 0
music_on = False

# -------------- UI / MENU -----------------
def _btn(x, y, w=260, h=54):
    return Rect(x - w // 2, y - h // 2, w, h)

buttons = [
    (_btn(WIDTH // 2, HEIGHT // 2 - 60), "Start"),
    (_btn(WIDTH // 2, HEIGHT // 2 +   0), "Music ON/OFF"),
    (_btn(WIDTH // 2, HEIGHT // 2 +  60), "Exit"),
]

# -------------- ANIMATION -----------------
class AnimatedSprite:
    """frames_by_state: {'idle': ['a','b'], 'walk': ['c','d']} (image names in images/)"""
    def __init__(self, frames_by_state, pos, fps=6):
        self.frames = frames_by_state
        self.state = "idle"
        self.index = 0
        self.timer = 0
        self.fps = fps
        self.actor = Actor(self.frames[self.state][0], pos=pos)

    def set_state(self, state):
        if state != self.state:
            self.state = state
            self.index = 0
            self.actor.image = self.frames[self.state][0]

    def update_anim(self):
        self.timer += 1
        if self.timer >= max(1, int(60 / self.fps)):
            self.timer = 0
            imgs = self.frames[self.state]
            self.index = (self.index + 1) % len(imgs)
            self.actor.image = imgs[self.index]

    def draw(self):
        self.actor.draw()

    @property
    def rect(self):
        return self.actor._rect  # internal Rect from Actor


# -------------- ENTITIES -------------------
class Hero:
    def __init__(self):
        frames = {
            "idle": ["hero_idle_0", "hero_idle_1"],
            "walk": ["hero_walk_0", "hero_walk_1"],
        }
        self.sprite = AnimatedSprite(frames, (WIDTH // 2, HEIGHT // 2), fps=8)
        self.speed = 3

    def update(self):
        moving = False
        if keyboard.left:  self.sprite.actor.x -= self.speed; moving = True
        if keyboard.right: self.sprite.actor.x += self.speed; moving = True
        if keyboard.up:    self.sprite.actor.y -= self.speed; moving = True
        if keyboard.down:  self.sprite.actor.y += self.speed; moving = True

        self.sprite.set_state("walk" if moving else "idle")
        self.sprite.update_anim()

        # clamp to screen
        r = self.rect
        r.x = max(0, min(r.x, WIDTH - r.w))
        r.y = max(0, min(r.y, HEIGHT - r.h))
        self.sprite.actor.pos = (r.centerx, r.centery)

    def draw(self):
        self.sprite.draw()

    @property
    def rect(self):
        return self.sprite.rect


class Enemy:
    """Enemy patrolling a full rectangular area.
       - Picks random waypoints and moves to them.
       - If hero is near, briefly chases but stays inside its area."""
    def __init__(self, x, y, patrol_w=180, patrol_h=120, speed=2.0):
        frames = {
            "idle": ["enemy_0", "enemy_1"],
            "walk": ["enemy_0", "enemy_1"],
        }
        self.sprite = AnimatedSprite(frames, (x, y), fps=5)
        left = max(20, int(x - patrol_w // 2))
        top  = max(20, int(y - patrol_h // 2))
        self.area = Rect(left, top,
                         min(patrol_w, WIDTH - left - 20),
                         min(patrol_h, HEIGHT - top - 20))
        self.speed = speed
        self._pick_new_target()
        self.stuck_timer = 0

    def _pick_new_target(self):
        tx = random.randint(self.area.left + 8, self.area.right - 8)
        ty = random.randint(self.area.top  + 8, self.area.bottom - 8)
        self.target = (tx, ty)

    def _clamp_to_area(self):
        a = self.sprite.actor
        a.x = max(self.area.left,  min(a.x, self.area.right))
        a.y = max(self.area.top,   min(a.y, self.area.bottom))

    def _move_towards(self, tx, ty):
        a = self.sprite.actor
        dx, dy = tx - a.x, ty - a.y
        d2 = dx*dx + dy*dy
        if d2 < 1:
            return True
        if d2 > 0:
            d = d2 ** 0.5
            a.x += self.speed * dx / d
            a.y += self.speed * dy / d
        return False

    def update(self, hero_pos=None):
        a = self.sprite.actor
        self.sprite.set_state("walk")

        if hero_pos:
            hx, hy = hero_pos
            near = (abs(hx - a.x) + abs(hy - a.y)) < 160
            if near:
                tx = max(self.area.left,  min(hx, self.area.right))
                ty = max(self.area.top,   min(hy, self.area.bottom))
                reached = self._move_towards(tx, ty)
                if reached:
                    self._pick_new_target()
            else:
                reached = self._move_towards(*self.target)
                if reached:
                    self._pick_new_target()
        else:
            reached = self._move_towards(*self.target)
            if reached:
                self._pick_new_target()

        self.stuck_timer += 1
        if self.stuck_timer > 240:
            self.stuck_timer = 0
            self._pick_new_target()

        self._clamp_to_area()
        self.sprite.update_anim()

    def draw(self):
        # To debug patrol area, uncomment:
        # screen.draw.rect(self.area, (60,60,60))
        self.sprite.draw()

    @property
    def rect(self):
        return self.sprite.rect


# -------------- SCENE / LOOP ----------------
hero = None
enemies = []
game_over = False

def draw():
    screen.clear()
    if game_state == "menu":
        _draw_menu()
    elif game_state == "playing":
        _draw_game()
    elif game_state == "over":
        _draw_over()

def update():
    if game_state == "playing":
        _update_game()

# -------------- SCREENS ---------------------
def _draw_menu():
    screen.draw.text("My PgZero Game", center=(WIDTH // 2, 160),
                     fontsize=56, color="white")
    for rect, text in buttons:
        screen.draw.filled_rect(rect, (55, 55, 55))
        screen.draw.text(text, center=rect.center, fontsize=28, color="yellow")

def _draw_game():
    screen.draw.text(f"Score: {score}", topleft=(12, 10), fontsize=30, color="white")
    hero.draw()
    for e in enemies:
        e.draw()

def _draw_over():
    screen.draw.text("Game Over", center=(WIDTH // 2, HEIGHT // 2 - 20),
                     fontsize=64, color="red")
    screen.draw.text("[ESC] Menu  |  [ENTER] Restart",
                     center=(WIDTH // 2, HEIGHT // 2 + 30),
                     fontsize=28, color="yellow")

# -------------- LOGIC -----------------------
def _update_game():
    global game_over
    hero.update()
    hpos = (hero.sprite.actor.x, hero.sprite.actor.y)
    for e in enemies:
        e.update(hero_pos=hpos)
        if hero.rect.colliderect(e.rect):
            game_over = True
            try: sounds.hit.play()
            except: pass

    if game_over:
        try: music.stop()
        except: pass
        _set_state("over")

# -------------- INPUT -----------------------
def on_mouse_down(pos):
    if game_state != "menu":
        return
    for rect, text in buttons:
        if rect.collidepoint(pos):
            if text == "Start":
                _start()
            elif text == "Music ON/OFF":
                _toggle_music()
            elif text == "Exit":
                import sys; sys.exit()

def on_key_down(key):
    if game_state == "menu" and key == keys.RETURN:
        _start()
    elif game_state == "over":
        if key == keys.ESCAPE:
            _set_state("menu")
        elif key == keys.RETURN:
            _start()

# -------------- HELPERS ---------------------
def _set_state(s):
    global game_state
    game_state = s

def _start():
    global hero, enemies, score, game_over
    hero = Hero()
    enemies = [
        Enemy(140, 140, patrol_w=200, patrol_h=150, speed=2.0),
        Enemy(520, 420, patrol_w=220, patrol_h=160, speed=2.2),
        Enemy(700, 220, patrol_w=180, patrol_h=180, speed=2.0),
    ]
    score = 0
    game_over = False
    _set_state("playing")
    try: sounds.coin.play()
    except: pass

def _toggle_music():
    # plays/pauses 'bgm' (file at music/bgm.ogg)
    global music_on
    try:
        if music_on:
            music.stop()
            music_on = False
        else:
            music.set_volume(0.5)
            music.play("bgm")
            music_on = True
    except:
        music_on = False
