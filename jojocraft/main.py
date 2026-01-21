# ============================================================
# JOJOCRAFT - MAIN GAME FILE
# ============================================================
# This is where the game starts!
# Run this file to play: python -m jojocraft.main
# ============================================================

from ursina import Ursina, window, application, color, Sky

from jojocraft import config
from jojocraft.world import WorldManager
from jojocraft.terrain import generate_terrain
from jojocraft.player import Player
from jojocraft.ui import GameUI
from jojocraft.sounds import SoundManager


# Create the game application
app = Ursina(
    title=config.WINDOW_TITLE,
    borderless=config.WINDOW_BORDERLESS,
    fullscreen=config.FULLSCREEN,
)

# Set sky color
window.color = config.SKY_COLOR

# Create the sky dome
sky = Sky()

# Create the world manager (keeps track of all blocks)
world = WorldManager()

# Create the sound manager
sounds = SoundManager()
world.sounds = sounds  # Connect sounds to world

# Try to load a saved world, or generate a new one
if not world.load_world():
    # No save file found, generate new terrain!
    generate_terrain(world)

# Create the player
player = Player(world_manager=world)

# Create the UI (shows coordinates, selected block, etc.)
ui = GameUI(player=player, world_manager=world)


def update():
    """
    Called every frame by Ursina.

    This is the "game loop" that runs continuously!
    """
    # Update the UI
    ui.update()


def input(key):
    """
    Handle keyboard input.

    key: Which key was pressed
    """
    # F3 toggles debug mode
    if key == 'f3':
        ui.toggle_debug()

    # Escape quits the game (with auto-save!)
    if key == 'escape':
        print("Saving world...")
        world.save_world()
        print("Goodbye!")
        application.quit()

    # M toggles sound
    if key == 'm':
        sounds.toggle_sounds()

    # F5 force save
    if key == 'f5':
        world.save_world()


# Print welcome message
print("=" * 50)
print("  JOJOCRAFT")
print("=" * 50)
print("Controls:")
print("  WASD     - Move around")
print("  Mouse    - Look around")
print("  Space    - Jump")
print("  1-6      - Select block type")
print("  Left Click  - Break block")
print("  Right Click - Place block")
print("  F3       - Toggle debug info")
print("  F5       - Save world")
print("  M        - Toggle sounds")
print("  Escape   - Save and quit")
print("=" * 50)
print("Have fun, Jojo!")
print("=" * 50)

# Run the game!
if __name__ == '__main__':
    app.run()
