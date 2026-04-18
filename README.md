<div align="center">

# 🧟 Zombie Survivor

**2D Top-Down Survival Shooter**

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-00979D?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20|%20Linux%20|%20macOS-lightgrey?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

<img src="https://img.shields.io/badge/status-playable-brightgreen?style=flat-square" />
<img src="https://img.shields.io/badge/version-1.0-blue?style=flat-square" />
<img src="https://img.shields.io/badge/sounds-procedural-orange?style=flat-square" />

---

**[English](#-english)** • **[Русский](#-русский)**

---

</div>

# 🇬🇧 English

## 📖 About

**Zombie Survivor** is a 2D top-down arena survival shooter built entirely in **Python** using **Pygame** and **NumPy**. Fight against endless waves of zombies, collect resources, throw grenades, and survive as long as you can.

The game is fully **cross-platform**, supports **3 interface languages**, and requires **no external audio files** — all sounds are generated procedurally at runtime using `numpy`.

---

## ✨ Features

### 🎮 Gameplay
- Top-down 2D survival shooting
- Infinite wave system with increasing difficulty
- Boss fights every **5th wave**
- Grenade throwing with area-of-effect damage
- Automatic and manual weapon reloading
- Invincibility frames after taking damage

### 👾 Enemy Types

| Type | Color | Speed | HP | Damage | Description |
|------|-------|-------|----|--------|-------------|
| 🟢 Zombie | Green | Normal | 50 | 10 | Basic enemy |
| 🟠 Brute | Orange | Slow | 120 | 22 | Tanky and hits hard |
| 🟣 Runner | Purple | Fast | 30 | 8 | Quick and agile |
| 🔴 Boss | Red | Slow | 350 | 35 | Appears every 5th wave, has a crown |

### 🎒 Pickups

| Item | Effect |
|------|--------|
| ♥ HP | Restores 40 health |
| A Ammo | Fully restores ammo |
| G Grenade | Adds 1 grenade (max 5) |

Items drop from enemies with a **35% chance**.

### 🌍 Localization
- 🇬🇧 English
- 🇷🇺 Русский
- 🇺🇦 Українська

### 🎨 Visual Effects
- Blood particles on hit
- Muzzle flash particles
- Explosion particles (grenades)
- Pickup glow effects
- Player movement trail
- Animated crosshair
- Boss warning flashing text
- Animated main menu with decorative enemies

### 🔊 Procedural Audio
All sounds are synthesized at runtime — **no external audio files needed**:

| Sound | Description |
|-------|-------------|
| Shoot | Short noise burst + tone |
| Hit | Quick impact noise |
| Enemy Death | Descending frequency sweep |
| Explosion | Low rumble + noise |
| Pickup | Rising pleasant tones |
| Wave Start | Ascending sweep |
| Boss Warning | Pulsating low drone |
| Player Hurt | Noise + tone burst |
| Menu Click | Short high tone |
| Reload | Two metallic clicks |
| Game Over | Long descending tone |

---

## 📊 Difficulty Settings

| Difficulty | Enemy Speed | Enemy Damage | Enemy HP | Enemy Count | Score Multiplier |
|-----------|-------------|-------------|----------|-------------|-----------------|
| 🟢 Easy | 0.70x | 0.60x | 0.70x | 0.70x | 0.80x |
| 🔵 Normal | 1.00x | 1.00x | 1.00x | 1.00x | 1.00x |
| 🔴 Hard | 1.40x | 1.50x | 1.40x | 1.30x | 1.50x |

---

## 🎮 Controls

### In Game

| Key | Action |
|-----|--------|
| `W` `A` `S` `D` / `Arrow Keys` | Move |
| `Mouse` | Aim |
| `Left Click` | Shoot |
| `R` | Reload |
| `Q` | Throw grenade |
| `ESC` | Pause |

### In Menu

| Key | Action |
|-----|--------|
| `Enter` | Start game |
| `Left Click` | Button interaction |
| `ESC` | Back from settings |

---

## 🛠 Installation

### Requirements

- Python **3.9+**
- `pygame`
- `numpy`

### Install dependencies

```bash
pip install pygame numpy
