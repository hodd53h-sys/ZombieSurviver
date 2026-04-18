"""
╔════════════════════════════════════════╗
║         ZOMBIE SURVIVOR                ║
║  pygame 2D  |  кроссплатформенный      ║
╠════════════════════════════════════════╣
║  Установка:                            ║
║    pip install pygame numpy            ║
║  Запуск:                               ║
║    python zombie_survivor.py           ║
╚════════════════════════════════════════╝
"""

import pygame
import numpy as np
import math
import random
import sys
import os
import json

# ══════════════════════════════════════════════════════════════════════════════
#  КОНСТАНТЫ
# ══════════════════════════════════════════════════════════════════════════════

W, H         = 900, 600
FPS          = 60
TILE         = 48
SAVE_FILE    = "zs_settings.json"

# Цвета
C_BG         = (18, 18, 20)
C_GRID       = (28, 28, 32)
C_WHITE      = (255, 255, 255)
C_BLACK      = (0,   0,   0)
C_RED        = (220, 60,  60)
C_GREEN      = (60,  200, 100)
C_BLUE       = (60,  130, 220)
C_YELLOW     = (245, 197, 24)
C_ORANGE     = (230, 120, 40)
C_PURPLE     = (160, 80,  200)
C_CYAN       = (60,  200, 200)
C_DARK       = (40,  40,  46)
C_GRAY       = (120, 120, 130)
C_LIGHTGRAY  = (180, 180, 190)
C_HP_GREEN   = (46,  204, 113)
C_HP_RED     = (231, 76,  60)
C_HP_ORANGE  = (230, 126, 34)

# Сложности: (имя_ключа, множ_скорости, множ_урона, множ_HP, множ_врагов)
DIFFICULTIES = {
    "easy":   {"spd": 0.70, "dmg": 0.60, "hp": 0.70, "cnt": 0.70, "score": 0.80},
    "normal": {"spd": 1.00, "dmg": 1.00, "hp": 1.00, "cnt": 1.00, "score": 1.00},
    "hard":   {"spd": 1.40, "dmg": 1.50, "hp": 1.40, "cnt": 1.30, "score": 1.50},
}

# ══════════════════════════════════════════════════════════════════════════════
#  ЛОКАЛИЗАЦИЯ
# ══════════════════════════════════════════════════════════════════════════════

LANGS = {
    "en": {
        "title":        "ZOMBIE SURVIVOR",
        "play":         "PLAY",
        "settings":     "SETTINGS",
        "quit":         "QUIT",
        "language":     "Language",
        "difficulty":   "Difficulty",
        "back":         "BACK",
        "easy":         "Easy",
        "normal":       "Normal",
        "hard":         "Hard",
        "wave":         "Wave",
        "score":        "Score",
        "hp":           "HP",
        "ammo":         "Ammo",
        "grenades":     "Grenades",
        "reload":       "RELOADING...",
        "next_wave":    "NEXT WAVE IN",
        "game_over":    "GAME OVER",
        "your_score":   "Your score",
        "your_wave":    "Wave reached",
        "play_again":   "PLAY AGAIN",
        "main_menu":    "MAIN MENU",
        "controls":     "WASD - move   Mouse - aim & shoot   R - reload   Q - grenade   ESC - menu",
        "boss_warn":    "BOSS INCOMING!",
        "killed":       "enemies killed",
        "volume":       "Volume",
        "paused":       "PAUSED",
        "resume":       "RESUME",
        "lang_en":      "English",
        "lang_ru":      "Русский",
        "lang_uk":      "Українська",
    },
    "ru": {
        "title":        "ZOMBIE SURVIVOR",
        "play":         "ИГРАТЬ",
        "settings":     "НАСТРОЙКИ",
        "quit":         "ВЫХОД",
        "language":     "Язык",
        "difficulty":   "Сложность",
        "back":         "НАЗАД",
        "easy":         "Лёгкая",
        "normal":       "Нормальная",
        "hard":         "Сложная",
        "wave":         "Волна",
        "score":        "Счёт",
        "hp":           "HP",
        "ammo":         "Патроны",
        "grenades":     "Гранаты",
        "reload":       "ПЕРЕЗАРЯДКА...",
        "next_wave":    "СЛЕДУЮЩАЯ ВОЛНА ЧЕРЕЗ",
        "game_over":    "ИГРА ОКОНЧЕНА",
        "your_score":   "Ваш счёт",
        "your_wave":    "Достигнута волна",
        "play_again":   "СНОВА",
        "main_menu":    "ГЛАВНОЕ МЕНЮ",
        "controls":     "WASD - движение   Мышь - прицел и стрельба   R - перезарядка   Q - граната   ESC - меню",
        "boss_warn":    "БОСС ПРИБЛИЖАЕТСЯ!",
        "killed":       "врагов убито",
        "volume":       "Громкость",
        "paused":       "ПАУЗА",
        "resume":       "ПРОДОЛЖИТЬ",
        "lang_en":      "English",
        "lang_ru":      "Русский",
        "lang_uk":      "Українська",
    },
    "uk": {
        "title":        "ZOMBIE SURVIVOR",
        "play":         "ГРАТИ",
        "settings":     "НАЛАШТУВАННЯ",
        "quit":         "ВИХІД",
        "language":     "Мова",
        "difficulty":   "Складність",
        "back":         "НАЗАД",
        "easy":         "Легка",
        "normal":       "Нормальна",
        "hard":         "Складна",
        "wave":         "Хвиля",
        "score":        "Рахунок",
        "hp":           "HP",
        "ammo":         "Набої",
        "grenades":     "Гранати",
        "reload":       "ПЕРЕЗАРЯДКА...",
        "next_wave":    "НАСТУПНА ХВИЛЯ ЧЕРЕЗ",
        "game_over":    "ГРА ЗАКІНЧЕНА",
        "your_score":   "Ваш рахунок",
        "your_wave":    "Досягнуто хвилю",
        "play_again":   "ЗНОВУ",
        "main_menu":    "ГОЛОВНЕ МЕНЮ",
        "controls":     "WASD - рух   Миша - приціл і стрільба   R - перезарядка   Q - граната   ESC - меню",
        "boss_warn":    "БОС НАБЛИЖАЄТЬСЯ!",
        "killed":       "ворогів вбито",
        "volume":       "Гучність",
        "paused":       "ПАУЗА",
        "resume":       "ПРОДОВЖИТИ",
        "lang_en":      "English",
        "lang_ru":      "Русский",
        "lang_uk":      "Українська",
    },
}

# ══════════════════════════════════════════════════════════════════════════════
#  НАСТРОЙКИ (сохраняются в JSON)
# ══════════════════════════════════════════════════════════════════════════════

class Settings:
    def __init__(self):
        self.lang       = "en"
        self.difficulty = "normal"
        self.volume     = 0.6
        self.load()

    def load(self):
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE) as f:
                    d = json.load(f)
                self.lang       = d.get("lang", self.lang)
                self.difficulty = d.get("difficulty", self.difficulty)
                self.volume     = d.get("volume", self.volume)
            except Exception:
                pass

    def save(self):
        with open(SAVE_FILE, "w") as f:
            json.dump({"lang": self.lang, "difficulty": self.difficulty,
                       "volume": self.volume}, f)

    def t(self, key):
        return LANGS[self.lang].get(key, key)

    def diff(self):
        return DIFFICULTIES[self.difficulty]

# ══════════════════════════════════════════════════════════════════════════════
#  ГЕНЕРАЦИЯ ЗВУКОВ (без внешних файлов)
# ══════════════════════════════════════════════════════════════════════════════

SAMPLE_RATE = 44100

def _make_sound(arr: np.ndarray, volume: float = 1.0) -> pygame.mixer.Sound:
    arr = np.clip(arr * volume, -1.0, 1.0)
    arr16 = (arr * 32767).astype(np.int16)
    stereo = np.column_stack([arr16, arr16])
    return pygame.sndarray.make_sound(np.ascontiguousarray(stereo))

def _envelope(n, att=0.02, dec=0.05, sus=0.7, rel=0.2):
    t = np.linspace(0, 1, n)
    env = np.ones(n)
    a = int(att * n); d = int(dec * n); r = int(rel * n)
    s_start = a + d
    env[:a]   = np.linspace(0, 1, a)
    env[a:a+d]= np.linspace(1, sus, d)
    env[s_start:n-r] = sus
    env[n-r:] = np.linspace(sus, 0, r)
    return env

def gen_shoot():
    n = int(SAMPLE_RATE * 0.12)
    t = np.linspace(0, 1, n)
    noise = np.random.uniform(-1, 1, n)
    tone  = np.sin(2*np.pi*200*t) * 0.3
    env   = np.exp(-t * 30)
    return _make_sound((noise * 0.7 + tone) * env, 0.6)

def gen_hit():
    n = int(SAMPLE_RATE * 0.08)
    t = np.linspace(0, 1, n)
    noise = np.random.uniform(-1, 1, n)
    env   = np.exp(-t * 40)
    return _make_sound(noise * env, 0.5)

def gen_enemy_death():
    n = int(SAMPLE_RATE * 0.25)
    t = np.linspace(0, 1, n)
    freq = np.linspace(400, 80, n)
    wave = np.sin(2*np.pi*np.cumsum(freq)/SAMPLE_RATE)
    noise = np.random.uniform(-1, 1, n) * 0.3
    env  = np.exp(-t * 12)
    return _make_sound((wave + noise) * env, 0.55)

def gen_explosion():
    n = int(SAMPLE_RATE * 0.5)
    t = np.linspace(0, 1, n)
    noise = np.random.uniform(-1, 1, n)
    low   = np.sin(2*np.pi*60*t) * 0.4
    env   = np.exp(-t * 8)
    return _make_sound((noise * 0.6 + low) * env, 0.9)

def gen_pickup():
    n = int(SAMPLE_RATE * 0.18)
    t = np.linspace(0, 1, n)
    wave = (np.sin(2*np.pi*600*t)*0.5 +
            np.sin(2*np.pi*900*t)*0.3 +
            np.sin(2*np.pi*1200*t)*0.2)
    env  = _envelope(n, 0.01, 0.05, 0.5, 0.4)
    return _make_sound(wave * env, 0.6)

def gen_wave_start():
    n = int(SAMPLE_RATE * 0.6)
    t = np.linspace(0, 1, n)
    freq = np.linspace(200, 500, n)
    wave = np.sin(2*np.pi*np.cumsum(freq)/SAMPLE_RATE)
    env  = _envelope(n, 0.05, 0.1, 0.8, 0.3)
    return _make_sound(wave * env, 0.7)

def gen_boss_warn():
    n = int(SAMPLE_RATE * 1.0)
    t = np.linspace(0, 1, n)
    wave = (np.sin(2*np.pi*100*t) * 0.5 +
            np.sin(2*np.pi*50 *t) * 0.5)
    env  = np.abs(np.sin(np.pi * t * 4))
    return _make_sound(wave * env, 0.8)

def gen_player_hurt():
    n = int(SAMPLE_RATE * 0.2)
    t = np.linspace(0, 1, n)
    wave = np.sin(2*np.pi*300*t) * 0.4
    noise = np.random.uniform(-1, 1, n) * 0.6
    env  = np.exp(-t * 20)
    return _make_sound((wave + noise) * env, 0.7)

def gen_menu_click():
    n = int(SAMPLE_RATE * 0.06)
    t = np.linspace(0, 1, n)
    wave = np.sin(2*np.pi*800*t)
    env  = np.exp(-t * 60)
    return _make_sound(wave * env, 0.4)

def gen_reload():
    n = int(SAMPLE_RATE * 0.3)
    t = np.linspace(0, 1, n)
    click1 = np.exp(-((t - 0.1)/0.02)**2) * np.sin(2*np.pi*500*t)
    click2 = np.exp(-((t - 0.6)/0.02)**2) * np.sin(2*np.pi*400*t)
    return _make_sound(click1 + click2, 0.5)

def gen_gameover():
    n = int(SAMPLE_RATE * 1.5)
    t = np.linspace(0, 1, n)
    freq = np.linspace(300, 50, n)
    wave = np.sin(2*np.pi*np.cumsum(freq)/SAMPLE_RATE)
    env  = np.exp(-t * 3)
    return _make_sound(wave * env, 0.8)

class Sounds:
    def __init__(self, vol: float):
        pygame.mixer.init(SAMPLE_RATE, -16, 2, 512)
        self.vol = vol
        self.sounds = {}
        self._load()

    def _load(self):
        generators = {
            "shoot":        gen_shoot,
            "hit":          gen_hit,
            "enemy_death":  gen_enemy_death,
            "explosion":    gen_explosion,
            "pickup":       gen_pickup,
            "wave_start":   gen_wave_start,
            "boss_warn":    gen_boss_warn,
            "player_hurt":  gen_player_hurt,
            "menu_click":   gen_menu_click,
            "reload":       gen_reload,
            "gameover":     gen_gameover,
        }
        for name, gen in generators.items():
            try:
                snd = gen()
                snd.set_volume(self.vol)
                self.sounds[name] = snd
            except Exception:
                pass

    def play(self, name: str):
        s = self.sounds.get(name)
        if s:
            s.set_volume(self.vol)
            s.play()

    def set_volume(self, vol: float):
        self.vol = max(0.0, min(1.0, vol))
        for s in self.sounds.values():
            s.set_volume(self.vol)

# ══════════════════════════════════════════════════════════════════════════════
#  ЧАСТИЦЫ
# ══════════════════════════════════════════════════════════════════════════════

class Particle:
    __slots__ = ['x','y','vx','vy','life','max_life','color','r','gravity']
    def __init__(self, x, y, color, speed=4, life=30, r=3, gravity=0.0):
        a = random.uniform(0, math.tau)
        s = random.uniform(speed*0.4, speed)
        self.x, self.y = x, y
        self.vx, self.vy = math.cos(a)*s, math.sin(a)*s
        self.life = self.max_life = life
        self.color = color
        self.r = r
        self.gravity = gravity

    def update(self):
        self.x  += self.vx; self.y += self.vy
        self.vx *= 0.92;    self.vy *= 0.92
        self.vy += self.gravity
        self.life -= 1

    def draw(self, surf):
        a  = self.life / self.max_life
        r  = max(1, int(self.r * a))
        c  = tuple(int(ch * a) for ch in self.color)
        pygame.draw.circle(surf, c, (int(self.x), int(self.y)), r)

class ParticleSystem:
    def __init__(self):
        self.particles = []

    def spawn(self, x, y, color, n=8, speed=4, life=30, r=3, gravity=0.0):
        for _ in range(n):
            self.particles.append(Particle(x, y, color, speed, life, r, gravity))

    def spawn_blood(self, x, y, n=12):
        self.spawn(x, y, C_RED, n, 5, 25, 3, 0.15)

    def spawn_muzzle(self, x, y):
        self.spawn(x, y, C_YELLOW, 5, 3, 8, 2)
        self.spawn(x, y, C_WHITE,  3, 2, 5, 1)

    def spawn_explosion(self, x, y):
        self.spawn(x, y, C_YELLOW, 20, 7, 40, 5, 0.1)
        self.spawn(x, y, C_ORANGE, 15, 5, 30, 4, 0.1)
        self.spawn(x, y, C_RED,    10, 8, 20, 3, 0.1)
        self.spawn(x, y, C_WHITE,  8,  3, 15, 2)

    def spawn_pickup(self, x, y):
        self.spawn(x, y, C_CYAN, 10, 4, 20, 3)

    def update(self):
        self.particles = [p for p in self.particles if p.life > 0]
        for p in self.particles:
            p.update()

    def draw(self, surf):
        for p in self.particles:
            p.draw(surf)

# ══════════════════════════════════════════════════════════════════════════════
#  ПУЛИ
# ══════════════════════════════════════════════════════════════════════════════

class Bullet:
    def __init__(self, x, y, angle, dmg, friendly=True):
        spd = 16 if friendly else 6
        self.x, self.y = x, y
        self.vx = math.cos(angle) * spd
        self.vy = math.sin(angle) * spd
        self.dmg = dmg
        self.friendly = friendly
        self.life = 70
        self.r = 5

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def alive(self):
        return self.life > 0 and 0 <= self.x <= W and 0 <= self.y <= H

    def draw(self, surf):
        a = math.atan2(self.vy, self.vx)
        length = 12
        ex = self.x - math.cos(a)*length
        ey = self.y - math.sin(a)*length
        color = C_YELLOW if self.friendly else (255, 80, 80)
        glow  = tuple(min(255, c+80) for c in color)
        pygame.draw.line(surf, glow,  (int(self.x), int(self.y)), (int(ex), int(ey)), 3)
        pygame.draw.line(surf, color, (int(self.x), int(self.y)), (int(ex), int(ey)), 1)
        pygame.draw.circle(surf, C_WHITE, (int(self.x), int(self.y)), 2)

# ══════════════════════════════════════════════════════════════════════════════
#  ПРЕДМЕТЫ
# ══════════════════════════════════════════════════════════════════════════════

class Pickup:
    TYPES = {
        "hp":      (C_HP_GREEN, "♥"),
        "ammo":    (C_YELLOW,   "A"),
        "grenade": (C_ORANGE,   "G"),
    }

    def __init__(self, x, y, kind=None):
        self.x, self.y = x, y
        self.kind = kind or random.choice(list(self.TYPES.keys()))
        self.life = 600
        self.bob  = random.uniform(0, math.tau)
        self.r    = 14

    def update(self):
        self.bob  += 0.07
        self.life -= 1

    def draw(self, surf, font_sm):
        color, label = self.TYPES[self.kind]
        by = math.sin(self.bob) * 4
        cx, cy = int(self.x), int(self.y + by)
        # glow
        glow_surf = pygame.Surface((self.r*4, self.r*4), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (*color, 40), (self.r*2, self.r*2), self.r*2)
        surf.blit(glow_surf, (cx - self.r*2, cy - self.r*2))
        pygame.draw.circle(surf, color,   (cx, cy), self.r)
        pygame.draw.circle(surf, C_WHITE, (cx, cy), self.r, 2)
        txt = font_sm.render(label, True, C_WHITE)
        surf.blit(txt, txt.get_rect(center=(cx, cy)))

# ══════════════════════════════════════════════════════════════════════════════
#  ВРАГИ
# ══════════════════════════════════════════════════════════════════════════════

ENEMY_DEFS = [
    # name_key, color, r, base_hp, base_spd, base_dmg, xp, tier
    ("zombie",  C_GREEN,  16, 50,  1.1, 10, 10, 0),
    ("brute",   C_ORANGE, 22, 120, 0.7, 22, 28, 1),
    ("runner",  C_PURPLE, 12, 30,  2.2, 8,  18, 2),
    ("boss",    C_RED,    30, 350, 0.6, 35, 80, 3),
]

class Enemy:
    def __init__(self, x, y, tier, diff_mult):
        d = ENEMY_DEFS[min(tier, len(ENEMY_DEFS)-1)]
        self.name  = d[0]
        self.color = d[1]
        self.r     = d[2]
        self.max_hp= int(d[3] * diff_mult["hp"])
        self.hp    = self.max_hp
        self.spd   = d[4] * diff_mult["spd"]
        self.dmg   = int(d[5] * diff_mult["dmg"])
        self.xp    = d[6]
        self.tier  = d[7]
        self.x, self.y = float(x), float(y)
        self.angle = 0.0
        self.vx = self.vy = 0.0
        self.atk_cd  = 0
        self.stun    = 0
        self.is_boss = (tier == 3)

    def take_damage(self, dmg):
        self.hp -= dmg
        return self.hp <= 0

    def alive(self):
        return self.hp > 0

    def update(self, px, py, others):
        if self.stun > 0:
            self.stun -= 1
            return

        dx, dy = px - self.x, py - self.y
        dist   = math.hypot(dx, dy) or 1
        self.angle = math.atan2(dy, dx)

        # separation
        sx = sy = 0.0
        for e in others:
            if e is self: continue
            ed = math.hypot(self.x-e.x, self.y-e.y)
            if ed < (self.r + e.r + 4) and ed > 0:
                sx += (self.x-e.x)/ed * 1.5
                sy += (self.y-e.y)/ed * 1.5

        tx = (dx/dist + sx) * self.spd
        ty = (dy/dist + sy) * self.spd
        self.vx += (tx - self.vx) * 0.18
        self.vy += (ty - self.vy) * 0.18
        self.x = max(self.r, min(W-self.r, self.x + self.vx))
        self.y = max(self.r, min(H-self.r, self.y + self.vy))
        if self.atk_cd > 0:
            self.atk_cd -= 1

    def can_attack(self, px, py):
        return math.hypot(self.x-px, self.y-py) < self.r + 20 and self.atk_cd <= 0

    def do_attack(self):
        self.atk_cd = 50

    def draw(self, surf, font_sm):
        cx, cy = int(self.x), int(self.y)
        c = (200,200,200) if self.stun > 0 else self.color

        # тело
        pygame.draw.circle(surf, tuple(max(0,ch-60) for ch in c), (cx,cy), self.r)
        pygame.draw.circle(surf, c, (cx,cy), self.r-2)

        # глаза
        eye_off = self.r * 0.45
        ex = cx + int(math.cos(self.angle)*eye_off)
        ey = cy + int(math.sin(self.angle)*eye_off)
        perp_x = -math.sin(self.angle)
        perp_y =  math.cos(self.angle)
        for sign in (-1, 1):
            eex = int(ex + perp_x*5*sign)
            eey = int(ey + perp_y*5*sign)
            pygame.draw.circle(surf, C_WHITE, (eex, eey), 4)
            pygame.draw.circle(surf, C_BLACK,
                               (int(eex+math.cos(self.angle)*1.5),
                                int(eey+math.sin(self.angle)*1.5)), 2)

        # босс — корона
        if self.is_boss:
            pts = []
            for i in range(5):
                a = -math.pi/2 + i*math.tau/5
                pts.append((cx+int(math.cos(a)*(self.r+8)),
                             cy+int(math.sin(a)*(self.r+8))-self.r))
            if len(pts) >= 3:
                pygame.draw.polygon(surf, C_YELLOW, pts, 2)

        # HP bar
        bw = self.r*2+6; bh = 5
        bx = cx - bw//2; by = cy - self.r - 12
        pygame.draw.rect(surf, C_DARK,      (bx, by, bw, bh))
        ratio = max(0, self.hp / self.max_hp)
        hc = C_HP_GREEN if ratio > 0.5 else C_HP_ORANGE if ratio > 0.25 else C_HP_RED
        pygame.draw.rect(surf, hc, (bx, by, int(bw*ratio), bh))
        pygame.draw.rect(surf, C_GRAY, (bx, by, bw, bh), 1)

# ══════════════════════════════════════════════════════════════════════════════
#  ИГРОК
# ══════════════════════════════════════════════════════════════════════════════

class Player:
    def __init__(self):
        self.x = float(W//2); self.y = float(H//2)
        self.r = 18
        self.max_hp = 100; self.hp = 100
        self.vx = self.vy = 0.0
        self.angle = 0.0
        self.ammo = 30; self.max_ammo = 30
        self.grenades = 3
        self.reload_cd = 0; self.reload_time = 90
        self.shoot_cd  = 0
        self.iframes   = 0
        self.score     = 0
        self.kills     = 0
        self.trail     = []
        self.alive_flag= True

    def update(self, keys, mx, my):
        dx = dy = 0
        if keys[pygame.K_w] or keys[pygame.K_UP]:    dy -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:  dy += 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:  dx -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]: dx += 1
        ln = math.hypot(dx, dy) or 1
        if dx or dy:
            dx /= ln; dy /= ln
        self.vx += (dx*4 - self.vx) * 0.2
        self.vy += (dy*4 - self.vy) * 0.2
        self.x = max(self.r, min(W-self.r, self.x + self.vx))
        self.y = max(self.r, min(H-self.r, self.y + self.vy))
        self.angle = math.atan2(my - self.y, mx - self.x)
        self.shoot_cd  = max(0, self.shoot_cd  - 1)
        self.iframes   = max(0, self.iframes   - 1)
        if self.reload_cd > 0:
            self.reload_cd -= 1
            if self.reload_cd == 0:
                self.ammo = self.max_ammo
        self.trail.insert(0, (self.x, self.y))
        if len(self.trail) > 10:
            self.trail.pop()

    def shoot(self, mx, my, particles, snd):
        if self.reload_cd > 0 or self.shoot_cd > 0 or self.ammo <= 0:
            return None
        spread = random.uniform(-0.1, 0.1)
        a = self.angle + spread
        tip_x = self.x + math.cos(a)*28
        tip_y = self.y + math.sin(a)*28
        b = Bullet(tip_x, tip_y, a, 22)
        self.ammo -= 1
        self.shoot_cd = 8
        particles.spawn_muzzle(tip_x, tip_y)
        snd.play("shoot")
        if self.ammo == 0:
            self.start_reload(snd)
        return b

    def start_reload(self, snd):
        if self.reload_cd == 0 and self.ammo < self.max_ammo:
            self.reload_cd = self.reload_time
            snd.play("reload")

    def throw_grenade(self, mx, my, enemies, particles, snd, diff_mult):
        if self.grenades <= 0:
            return 0
        self.grenades -= 1
        dx, dy = mx-self.x, my-self.y
        dist_  = math.hypot(dx, dy) or 1
        tx = self.x + dx/dist_*min(dist_, 220)
        ty = self.y + dy/dist_*min(dist_, 220)
        particles.spawn_explosion(tx, ty)
        snd.play("explosion")
        killed = 0
        for e in enemies[:]:
            d = math.hypot(e.x-tx, e.y-ty)
            if d < 110:
                dmg = int(150 * (1 - d/110))
                e.hp -= dmg
                e.stun = 25
                particles.spawn_blood(e.x, e.y, 6)
                if not e.alive():
                    killed += 1
        return killed

    def hurt(self, dmg, particles, snd):
        if self.iframes > 0:
            return
        self.hp -= dmg
        self.iframes = 40
        particles.spawn_blood(self.x, self.y, 8)
        snd.play("player_hurt")
        if self.hp <= 0:
            self.hp = 0
            self.alive_flag = False

    def draw(self, surf):
        # хвост
        for i, (tx, ty) in enumerate(self.trail):
            a = (1 - i/len(self.trail)) * 0.25
            r = max(1, int(self.r * (1 - i/len(self.trail)*0.5)))
            s = pygame.Surface((r*2+1, r*2+1), pygame.SRCALPHA)
            pygame.draw.circle(s, (60, 130, 220, int(a*200)), (r, r), r)
            surf.blit(s, (int(tx)-r, int(ty)-r))

        cx, cy = int(self.x), int(self.y)
        if self.iframes > 0 and (self.iframes//5) % 2 == 0:
            return

        # тело
        pygame.draw.circle(surf, (20, 70, 140),  (cx, cy), self.r)
        pygame.draw.circle(surf, C_BLUE,          (cx, cy), self.r-2)
        pygame.draw.circle(surf, (130, 180, 255), (cx, cy), self.r-2, 2)

        # пушка
        cos_a = math.cos(self.angle)
        sin_a = math.sin(self.angle)
        gx  = cx + int(cos_a*10)
        gy  = cy + int(sin_a*10)
        ex  = cx + int(cos_a*32)
        ey  = cy + int(sin_a*32)
        pygame.draw.line(surf, (20, 60, 120), (gx, gy), (ex, ey), 10)
        pygame.draw.line(surf, C_BLUE,        (gx, gy), (ex, ey), 7)
        pygame.draw.line(surf, C_CYAN,        (gx, gy), (ex, ey), 2)

        # глаза
        perp_x = -sin_a; perp_y = cos_a
        for sign in (-1, 1):
            eex = cx + int(cos_a*10 + perp_x*7*sign)
            eey = cy + int(sin_a*10 + perp_y*7*sign)
            pygame.draw.circle(surf, C_WHITE, (eex, eey), 4)
            pygame.draw.circle(surf, (20, 40, 100),
                               (int(eex+cos_a*2), int(eey+sin_a*2)), 2)

# ══════════════════════════════════════════════════════════════════════════════
#  ФОН
# ══════════════════════════════════════════════════════════════════════════════

def build_background(surf):
    surf.fill(C_BG)
    for x in range(0, W, TILE):
        pygame.draw.line(surf, C_GRID, (x, 0), (x, H), 1)
    for y in range(0, H, TILE):
        pygame.draw.line(surf, C_GRID, (0, y), (W, y), 1)
    # угловые точки
    for x in range(0, W+1, TILE):
        for y in range(0, H+1, TILE):
            pygame.draw.rect(surf, (35, 35, 40), (x-2, y-2, 4, 4))

# ══════════════════════════════════════════════════════════════════════════════
#  HUD
# ══════════════════════════════════════════════════════════════════════════════

def draw_hud(surf, player, wave, enemies_left, sett, font, font_sm, font_lg):
    t = sett.t

    # панель снизу
    panel = pygame.Surface((W, 60), pygame.SRCALPHA)
    panel.fill((10, 10, 14, 200))
    surf.blit(panel, (0, H-60))

    # HP bar
    bw, bh = 220, 16
    bx, by = 10, H-50
    pygame.draw.rect(surf, (30,30,30), (bx, by, bw, bh), border_radius=4)
    ratio = max(0, player.hp / player.max_hp)
    hc = C_HP_GREEN if ratio > 0.5 else C_HP_ORANGE if ratio > 0.25 else C_HP_RED
    if ratio > 0:
        pygame.draw.rect(surf, hc, (bx, by, int(bw*ratio), bh), border_radius=4)
    pygame.draw.rect(surf, C_GRAY, (bx, by, bw, bh), 1, border_radius=4)
    hp_txt = font_sm.render(f"{t('hp')}: {max(0,player.hp)}/{player.max_hp}", True, C_WHITE)
    surf.blit(hp_txt, (bx+4, by+1))

    # Ammo
    ax, ay = 10, H-28
    ammo_c = C_YELLOW if player.ammo > 10 else C_RED
    ammo_s = font_sm.render(
        t("reload") if player.reload_cd > 0 else f"{t('ammo')}: {player.ammo}/{player.max_ammo}",
        True, ammo_c
    )
    surf.blit(ammo_s, (ax, ay))

    # Grenades
    gren_s = font_sm.render(f"{t('grenades')}: {'●'*player.grenades}{'○'*(3-player.grenades)}", True, C_ORANGE)
    surf.blit(gren_s, (250, H-50))

    # Reload progress bar
    if player.reload_cd > 0:
        rw = 160; rx = W//2 - rw//2; ry = H//2 + 28
        pygame.draw.rect(surf, (20,20,20), (rx-2, ry-2, rw+4, 18), border_radius=4)
        prog = 1 - player.reload_cd/player.reload_time
        pygame.draw.rect(surf, C_ORANGE, (rx, ry, int(rw*prog), 14), border_radius=3)
        rt = font_sm.render(t("reload"), True, C_WHITE)
        surf.blit(rt, rt.get_rect(center=(W//2, ry+7)))

    # Score / Wave / Enemies
    right_x = W - 10
    sc = font.render(f"{t('score')}: {player.score}", True, C_YELLOW)
    surf.blit(sc, sc.get_rect(topright=(right_x, H-55)))
    wv = font.render(f"{t('wave')}: {wave}", True, C_CYAN)
    surf.blit(wv, wv.get_rect(topright=(right_x, H-32)))

    # враги
    en = font_sm.render(f"{enemies_left} {t('killed') if False else '/ '}...", True, C_GRAY)
    # просто оставшиеся
    en2 = font_sm.render(f"Enemies: {enemies_left}", True, C_GRAY)
    surf.blit(en2, en2.get_rect(topright=(right_x, H-12)))

    # Перекрестие
    mx, my = pygame.mouse.get_pos()
    cs = 12
    pygame.draw.line(surf, C_RED, (mx-cs, my), (mx+cs, my), 1)
    pygame.draw.line(surf, C_RED, (mx, my-cs), (mx, my+cs), 1)
    pygame.draw.circle(surf, C_RED, (mx, my), 5, 1)

# ══════════════════════════════════════════════════════════════════════════════
#  КНОПКИ ИНТЕРФЕЙСА
# ══════════════════════════════════════════════════════════════════════════════

class Button:
    def __init__(self, rect, text, color=C_BLUE, hover_color=C_CYAN,
                 text_color=C_WHITE, font=None, border_radius=8):
        self.rect          = pygame.Rect(rect)
        self.text          = text
        self.color         = color
        self.hover_color   = hover_color
        self.text_color    = text_color
        self.font          = font
        self.border_radius = border_radius
        self.hovered       = False
        self._scale        = 1.0

    def update(self, mx, my):
        self.hovered = self.rect.collidepoint(mx, my)

    def draw(self, surf):
        c = self.hover_color if self.hovered else self.color
        r = self.rect.inflate(4 if self.hovered else 0, 4 if self.hovered else 0)
        pygame.draw.rect(surf, tuple(max(0,ch-80) for ch in c), r.inflate(4,4), border_radius=self.border_radius+2)
        pygame.draw.rect(surf, c, r, border_radius=self.border_radius)
        pygame.draw.rect(surf, C_WHITE, r, 1, border_radius=self.border_radius)
        if self.font:
            txt = self.font.render(self.text, True, self.text_color)
            surf.blit(txt, txt.get_rect(center=r.center))

    def clicked(self, event):
        return (event.type == pygame.MOUSEBUTTONDOWN and
                event.button == 1 and
                self.rect.collidepoint(event.pos))

# ══════════════════════════════════════════════════════════════════════════════
#  ВОЛНЫ
# ══════════════════════════════════════════════════════════════════════════════

def spawn_wave(wave, diff_mult):
    n = int((4 + wave*2) * diff_mult["cnt"])
    boss_wave = wave % 5 == 0
    enemies = []
    for _ in range(n):
        side = random.randint(0, 3)
        if   side == 0: x, y = random.uniform(0, W), -30
        elif side == 1: x, y = W+30, random.uniform(0, H)
        elif side == 2: x, y = random.uniform(0, W), H+30
        else:           x, y = -30, random.uniform(0, H)
        r = random.random()
        tier = 0
        if wave >= 3 and r < 0.20: tier = 1
        if wave >= 5 and r < 0.10: tier = 2
        enemies.append(Enemy(x, y, tier, diff_mult))
    if boss_wave:
        bx = random.uniform(100, W-100)
        by = random.uniform(100, H-100)
        enemies.append(Enemy(bx, by, 3, diff_mult))
    return enemies, boss_wave

# ══════════════════════════════════════════════════════════════════════════════
#  ИГРОВОЙ ЭКРАН
# ══════════════════════════════════════════════════════════════════════════════

def run_game(screen, clock, sett, fonts):
    font, font_sm, font_lg, font_title = fonts
    t = sett.t
    snd = Sounds(sett.volume)
    diff_mult = sett.diff()

    bg = pygame.Surface((W, H))
    build_background(bg)

    player   = Player()
    enemies  = []
    bullets  = []
    pickups  = []
    particles= ParticleSystem()

    wave         = 0
    wave_delay   = 120
    enemies_left = 0
    shooting     = False
    paused       = False

    boss_warn_timer = 0
    score_mult = diff_mult["score"]

    # кнопки паузы
    pause_btns = [
        Button((W//2-110, H//2-30,  220, 48), t("resume"),    C_BLUE,   C_CYAN, font=font),
        Button((W//2-110, H//2+32,  220, 48), t("main_menu"), C_DARK,   C_GRAY, font=font),
    ]

    pygame.mouse.set_visible(False)

    while True:
        dt = clock.tick(FPS)
        mx, my = pygame.mouse.get_pos()
        keys   = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    paused = not paused
                    snd.play("menu_click")
                if not paused and player.alive_flag:
                    if event.key == pygame.K_r:
                        player.start_reload(snd)
                    if event.key == pygame.K_q:
                        killed = player.throw_grenade(mx, my, enemies, particles, snd, diff_mult)
                        for e in enemies[:]:
                            if not e.alive():
                                player.score += int(e.xp * score_mult)
                                player.kills += 1
                                if random.random() < 0.35:
                                    pickups.append(Pickup(e.x, e.y))
                                snd.play("enemy_death")
                        enemies = [e for e in enemies if e.alive()]
                        enemies_left = len(enemies)

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if not paused:
                    shooting = True
                else:
                    for i, btn in enumerate(pause_btns):
                        if btn.clicked(event):
                            snd.play("menu_click")
                            pygame.mouse.set_visible(True)
                            if i == 0: paused = False
                            else:      return "menu"

            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                shooting = False

        if paused:
            screen.blit(bg, (0,0))
            # перерисуем всё статично
            for e in enemies:  e.draw(screen, font_sm)
            for b in bullets:  b.draw(screen)
            particles.draw(screen)
            player.draw(screen)
            for p in pickups:  p.draw(screen, font_sm)
            draw_hud(screen, player, wave, enemies_left, sett, font, font_sm, font_lg)

            overlay = pygame.Surface((W, H), pygame.SRCALPHA)
            overlay.fill((0,0,0,160))
            screen.blit(overlay, (0,0))
            pt = font_lg.render(t("paused"), True, C_YELLOW)
            screen.blit(pt, pt.get_rect(center=(W//2, H//2-100)))
            for btn in pause_btns:
                btn.update(mx, my)
                btn.draw(screen)
            pygame.mouse.set_visible(True)
            pygame.display.flip()
            continue

        pygame.mouse.set_visible(False)

        if not player.alive_flag:
            pygame.mouse.set_visible(True)
            return show_game_over(screen, clock, sett, fonts, player, wave, snd)

        # ── Волны ──────────────────────────────────────────────
        if wave_delay > 0:
            wave_delay -= 1
            if wave_delay == 0:
                wave += 1
                new_enemies, boss = spawn_wave(wave, diff_mult)
                enemies += new_enemies
                enemies_left = len(enemies)
                snd.play("wave_start")
                if boss:
                    boss_warn_timer = 180
                    snd.play("boss_warn")

        # ── Апдейт ─────────────────────────────────────────────
        player.update(keys, mx, my)

        if shooting:
            b = player.shoot(mx, my, particles, snd)
            if b:
                bullets.append(b)

        bullets = [b for b in bullets if b.alive()]
        for b in bullets:
            b.update()

        for e in enemies:
            e.update(player.x, player.y, enemies)
            if e.can_attack(player.x, player.y):
                player.hurt(e.dmg, particles, snd)
                e.do_attack()

        for pk in pickups[:]:
            pk.update()
            if math.hypot(pk.x-player.x, pk.y-player.y) < player.r + pk.r:
                if pk.kind == "hp":
                    player.hp = min(player.max_hp, player.hp+40)
                elif pk.kind == "ammo":
                    player.ammo = player.max_ammo; player.reload_cd = 0
                else:
                    player.grenades = min(player.grenades+1, 5)
                particles.spawn_pickup(pk.x, pk.y)
                snd.play("pickup")
                pickups.remove(pk)
        pickups = [pk for pk in pickups if pk.life > 0]

        # ── Пули vs враги ───────────────────────────────────────
        dead_enemies = set()
        for b in bullets[:]:
            if not b.friendly: continue
            for i, e in enumerate(enemies):
                if i in dead_enemies: continue
                if math.hypot(b.x-e.x, b.y-e.y) < e.r:
                    killed = e.take_damage(b.dmg)
                    particles.spawn_blood(b.x, b.y, 5)
                    b.life = 0
                    snd.play("hit")
                    if killed:
                        particles.spawn_blood(e.x, e.y, 14)
                        snd.play("enemy_death")
                        player.score += int(e.xp * score_mult)
                        player.kills += 1
                        dead_enemies.add(i)
                        if random.random() < 0.35:
                            pickups.append(Pickup(e.x, e.y))
                    break

        if dead_enemies:
            enemies = [e for i,e in enumerate(enemies) if i not in dead_enemies]
            enemies_left = len(enemies)
            if enemies_left == 0:
                wave_delay = 200

        particles.update()
        if boss_warn_timer > 0:
            boss_warn_timer -= 1

        # ── Отрисовка ───────────────────────────────────────────
        screen.blit(bg, (0,0))

        for pk in pickups:   pk.draw(screen, font_sm)
        for b  in bullets:   b.draw(screen)
        for e  in enemies:   e.draw(screen, font_sm)
        player.draw(screen)
        particles.draw(screen)
        draw_hud(screen, player, wave, enemies_left, sett, font, font_sm, font_lg)

        # wave countdown
        if wave_delay > 0 and wave > 0:
            sec = math.ceil(wave_delay / FPS)
            wt  = font_lg.render(f"{t('next_wave')}: {sec}", True, C_CYAN)
            screen.blit(wt, wt.get_rect(center=(W//2, 60)))

        if boss_warn_timer > 0 and (boss_warn_timer//15)%2==0:
            bw = font_lg.render(t("boss_warn"), True, C_RED)
            screen.blit(bw, bw.get_rect(center=(W//2, H//2-60)))

        # controls hint (первые 5 секунд)
        if wave == 0 or (wave == 1 and wave_delay > 0):
            ct = font_sm.render(t("controls"), True, C_GRAY)
            screen.blit(ct, ct.get_rect(center=(W//2, 30)))

        pygame.display.flip()

# ══════════════════════════════════════════════════════════════════════════════
#  ЭКРАН GAME OVER
# ══════════════════════════════════════════════════════════════════════════════

def show_game_over(screen, clock, sett, fonts, player, wave, snd):
    font, font_sm, font_lg, font_title = fonts
    t = sett.t
    snd.play("gameover")

    btn_again = Button((W//2-130, H//2+60,  240, 52), t("play_again"), C_BLUE,  C_CYAN, font=font)
    btn_menu  = Button((W//2-130, H//2+124, 240, 52), t("main_menu"),  C_DARK,  C_GRAY, font=font)

    bg = pygame.Surface((W, H))
    build_background(bg)
    overlay = pygame.Surface((W, H), pygame.SRCALPHA)
    overlay.fill((0,0,0,200))
    base = bg.copy()
    base.blit(overlay, (0,0))

    while True:
        mx, my = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if btn_again.clicked(event):
                snd.play("menu_click"); return "play"
            if btn_menu.clicked(event):
                snd.play("menu_click"); return "menu"

        screen.blit(base, (0,0))

        go  = font_title.render(t("game_over"), True, C_RED)
        sc_ = font_lg.render(f"{t('your_score')}: {player.score}", True, C_YELLOW)
        wv_ = font_lg.render(f"{t('your_wave')}: {wave}", True, C_CYAN)
        kl_ = font.render(f"{player.kills} {t('killed')}", True, C_LIGHTGRAY)

        screen.blit(go,  go.get_rect(center=(W//2, H//2-120)))
        screen.blit(sc_, sc_.get_rect(center=(W//2, H//2-55)))
        screen.blit(wv_, wv_.get_rect(center=(W//2, H//2-15)))
        screen.blit(kl_, kl_.get_rect(center=(W//2, H//2+22)))

        btn_again.update(mx, my); btn_again.draw(screen)
        btn_menu.update(mx, my);  btn_menu.draw(screen)

        clock.tick(FPS)
        pygame.display.flip()

# ══════════════════════════════════════════════════════════════════════════════
#  ЭКРАН НАСТРОЕК
# ══════════════════════════════════════════════════════════════════════════════

def show_settings(screen, clock, sett, fonts, snd):
    font, font_sm, font_lg, font_title = fonts
    t = sett.t

    btn_back = Button((W//2-100, H-90, 200, 48), t("back"), C_DARK, C_GRAY, font=font)

    lang_keys   = ["en", "ru", "uk"]
    diff_keys   = ["easy", "normal", "hard"]
    lang_btns   = []
    diff_btns   = []

    # Язык
    for i, lk in enumerate(lang_keys):
        x = W//2 - 200 + i*160
        y = 200
        c = C_BLUE if sett.lang == lk else C_DARK
        lang_btns.append(Button((x, y, 140, 44), t(f"lang_{lk}"), c, C_CYAN, font=font_sm))

    # Сложность
    diff_colors = {"easy": (46,160,70), "normal": C_BLUE, "hard": C_RED}
    for i, dk in enumerate(diff_keys):
        x = W//2 - 200 + i*160
        y = 330
        c = diff_colors[dk] if sett.difficulty == dk else C_DARK
        diff_btns.append(Button((x, y, 140, 44), t(dk), c, C_CYAN, font=font_sm))

    bg = pygame.Surface((W, H))
    build_background(bg)

    vol_rect = pygame.Rect(W//2-150, 440, 300, 20)
    dragging_vol = False

    while True:
        mx, my = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                sett.save(); return
            if btn_back.clicked(event):
                snd.play("menu_click"); sett.save(); return

            # язык
            for i, btn in enumerate(lang_btns):
                if btn.clicked(event):
                    snd.play("menu_click")
                    sett.lang = lang_keys[i]
                    for j, b in enumerate(lang_btns):
                        b.color = C_BLUE if j == i else C_DARK
                        b.text  = LANGS[sett.lang].get(f"lang_{lang_keys[j]}", lang_keys[j])
                    # обновить текст всех кнопок
                    btn_back.text = sett.t("back")
                    for j, b in enumerate(diff_btns):
                        b.text = sett.t(diff_keys[j])

            # сложность
            for i, btn in enumerate(diff_btns):
                if btn.clicked(event):
                    snd.play("menu_click")
                    sett.difficulty = diff_keys[i]
                    for j, b in enumerate(diff_btns):
                        b.color = diff_colors[diff_keys[j]] if j==i else C_DARK

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if vol_rect.collidepoint(mx, my):
                    dragging_vol = True
            if event.type == pygame.MOUSEBUTTONUP:
                dragging_vol = False
            if dragging_vol:
                ratio = (mx - vol_rect.x) / vol_rect.width
                sett.volume = max(0.0, min(1.0, ratio))
                snd.set_volume(sett.volume)

        screen.blit(bg, (0,0))

        title = font_lg.render(sett.t("settings"), True, C_WHITE)
        screen.blit(title, title.get_rect(center=(W//2, 100)))

        lang_l = font.render(sett.t("language") + ":", True, C_LIGHTGRAY)
        screen.blit(lang_l, lang_l.get_rect(midright=(W//2-215, 222)))
        for btn in lang_btns:
            btn.update(mx, my); btn.draw(screen)

        diff_l = font.render(sett.t("difficulty") + ":", True, C_LIGHTGRAY)
        screen.blit(diff_l, diff_l.get_rect(midright=(W//2-215, 352)))
        for btn in diff_btns:
            btn.update(mx, my); btn.draw(screen)

        # Volume slider
        vol_l = font.render(sett.t("volume") + f": {int(sett.volume*100)}%", True, C_LIGHTGRAY)
        screen.blit(vol_l, vol_l.get_rect(center=(W//2, 418)))
        pygame.draw.rect(screen, C_DARK,  vol_rect, border_radius=4)
        filled = vol_rect.copy(); filled.width = int(vol_rect.width * sett.volume)
        if filled.width > 0:
            pygame.draw.rect(screen, C_BLUE, filled, border_radius=4)
        pygame.draw.rect(screen, C_GRAY, vol_rect, 1, border_radius=4)
        knob_x = vol_rect.x + int(vol_rect.width * sett.volume)
        pygame.draw.circle(screen, C_WHITE, (knob_x, vol_rect.centery), 10)

        btn_back.update(mx, my); btn_back.draw(screen)

        clock.tick(FPS)
        pygame.display.flip()

# ══════════════════════════════════════════════════════════════════════════════
#  ГЛАВНОЕ МЕНЮ
# ══════════════════════════════════════════════════════════════════════════════

def show_menu(screen, clock, sett, fonts, snd):
    font, font_sm, font_lg, font_title = fonts

    btn_play     = Button((W//2-130, 260, 260, 58), sett.t("play"),     C_BLUE,   C_CYAN,  font=font_lg)
    btn_settings = Button((W//2-130, 334, 260, 58), sett.t("settings"), C_DARK,   C_GRAY,  font=font)
    btn_quit     = Button((W//2-130, 408, 260, 58), sett.t("quit"),     (80,20,20),(160,40,40), font=font)
    buttons      = [btn_play, btn_settings, btn_quit]

    bg = pygame.Surface((W, H))
    build_background(bg)

    # декоративные зомби
    deco_enemies = [Enemy(random.uniform(50, W-50), random.uniform(50, H//2-50), random.randint(0,2),
                          {"hp":1,"spd":0.3,"dmg":0,"cnt":1}) for _ in range(6)]

    title_anim = 0.0

    while True:
        mx, my = pygame.mouse.get_pos()
        title_anim += 0.03

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                snd.play("menu_click"); return "play"
            for i, btn in enumerate(buttons):
                if btn.clicked(event):
                    snd.play("menu_click")
                    if i == 0: return "play"
                    if i == 1:
                        show_settings(screen, clock, sett, fonts, snd)
                        btn_play.text     = sett.t("play")
                        btn_settings.text = sett.t("settings")
                        btn_quit.text     = sett.t("quit")
                    if i == 2:
                        sett.save(); pygame.quit(); sys.exit()

        screen.blit(bg, (0,0))

        # анимированные зомби
        for de in deco_enemies:
            tx = math.sin(title_anim*0.7 + deco_enemies.index(de)) * 60 + W//2
            ty = math.cos(title_anim*0.5 + deco_enemies.index(de)) * 30 + H//2-120
            de.update(tx, ty, deco_enemies)
            de.draw(screen, font_sm)

        # тёмный оверлей снизу
        fade = pygame.Surface((W, H//2+100), pygame.SRCALPHA)
        fade.fill((10,10,14,210))
        screen.blit(fade, (0, H//4))

        # Заголовок с анимацией
        scale = 1 + math.sin(title_anim)*0.015
        title_c = font_title.render(sett.t("title"), True, C_YELLOW)
        tw, th  = title_c.get_size()
        scaled  = pygame.transform.scale(title_c, (int(tw*scale), int(th*scale)))
        screen.blit(scaled, scaled.get_rect(center=(W//2, 155)))

        # подзаголовок — сложность
        diff_names = {"easy": C_HP_GREEN, "normal": C_BLUE, "hard": C_RED}
        dc = diff_names.get(sett.difficulty, C_WHITE)
        ds = font_sm.render(f"[ {sett.t(sett.difficulty)} ]", True, dc)
        screen.blit(ds, ds.get_rect(center=(W//2, 218)))

        for btn in buttons:
            btn.update(mx, my); btn.draw(screen)

        # версия
        ver = font_sm.render("v1.0  |  pygame", True, C_GRAY)
        screen.blit(ver, (10, H-22))

        clock.tick(FPS)
        pygame.display.flip()

# ══════════════════════════════════════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════════════════════════════════════

def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H))
    pygame.display.set_caption("Zombie Survivor")
    pygame.mouse.set_visible(True)
    clock = pygame.time.Clock()

    sett = Settings()

    # Шрифты — системные, кроссплатформенные
    def try_font(names, size):
        for n in names:
            try:
                f = pygame.font.SysFont(n, size, bold=False)
                if f: return f
            except Exception:
                pass
        return pygame.font.Font(None, size)

    font_title = try_font(["dejavusans","freesans","arial","liberation sans"], 58)
    font_lg    = try_font(["dejavusans","freesans","arial","liberation sans"], 34)
    font       = try_font(["dejavusans","freesans","arial","liberation sans"], 24)
    font_sm    = try_font(["dejavusans","freesans","arial","liberation sans"], 18)
    fonts = (font, font_sm, font_lg, font_title)

    # Звуки
    snd = Sounds(sett.volume)

    scene = "menu"
    while True:
        if scene == "menu":
            scene = show_menu(screen, clock, sett, fonts, snd)
        elif scene == "play":
            scene = run_game(screen, clock, sett, fonts)
        else:
            scene = "menu"

if __name__ == "__main__":
    main()
