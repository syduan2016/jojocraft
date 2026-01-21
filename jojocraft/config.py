# ============================================================
# JOJOCRAFT CONFIGURATION FILE
# ============================================================
# Hey Jojo! This is YOUR file to change!
# Try changing the numbers and see what happens in the game!
# ============================================================

from ursina import color

# === TERRAIN (change these to make different worlds!) ===
WORLD_SIZE = 32          # How big is the world? Try 16 or 64!
NOISE_SCALE = 24         # Bigger = smoother hills, smaller = bumpy
NOISE_AMPLITUDE = 6      # Bigger = taller mountains!
BASE_HEIGHT = 2          # Minimum height of the ground

# === PLAYER (change how you move!) ===
MOVE_SPEED = 5           # How fast you walk (try 10 for super speed!)
JUMP_HEIGHT = 2          # How high you jump (try 5 to be a super jumper!)
GRAVITY = 1.0            # How fast you fall (try 0.5 for moon gravity!)

# === BLOCKS (add more colors here!) ===
# Each block has: number: ('Name', color)
# You can add more! Just use the next number (5, 6, 7...)
BLOCK_TYPES = {
    1: ('Grass', color.green),
    2: ('Dirt', color.brown),
    3: ('Stone', color.gray),
    4: ('Wood', color.orange),
    5: ('Water', color.blue),
    6: ('Sand', color.yellow),
}

# === WINDOW SETTINGS ===
WINDOW_TITLE = "JojoCraft"
WINDOW_BORDERLESS = False
FULLSCREEN = False

# === GAME FILES ===
SAVE_FILE = "jojocraft_world.json"  # Where your world is saved

# === SKY AND FOG (change the sky color!) ===
SKY_COLOR = color.rgb(135, 206, 235)  # Light blue sky
FOG_DENSITY = 0.02                     # How foggy (0 = clear, 0.1 = very foggy)

# === DEBUG (for learning!) ===
SHOW_COORDS = True       # Always show your position
DEBUG_MODE = False       # Start with debug info showing?
