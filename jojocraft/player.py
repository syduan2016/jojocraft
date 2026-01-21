# ============================================================
# PLAYER - That's you in the game!
# ============================================================
# This controls how you move around the world.
# Uses Ursina's FirstPersonController - it handles WASD movement,
# mouse look, jumping, and gravity automatically!
# ============================================================

from ursina import held_keys, Vec3
from ursina.prefabs.first_person_controller import FirstPersonController

from jojocraft import config


class Player(FirstPersonController):
    """
    The player controller - this is YOU in the game!

    Controls:
    - WASD: Move around
    - Mouse: Look around
    - Space: Jump
    - 1-6: Select block type
    """

    def __init__(self, world_manager, **kwargs):
        """
        Create the player.

        world_manager: The world manager (for selecting blocks)
        """
        super().__init__(**kwargs)

        # Save reference to world manager
        self.world_manager = world_manager

        # Apply settings from config
        self.speed = config.MOVE_SPEED
        self.jump_height = config.JUMP_HEIGHT
        self.gravity = config.GRAVITY

        # Start position (in the middle of the world, up in the air)
        start_x = config.WORLD_SIZE // 2
        start_z = config.WORLD_SIZE // 2
        self.position = Vec3(start_x, 20, start_z)  # Start high and fall down

        # Mouse sensitivity
        self.mouse_sensitivity = Vec3(40, 40, 0)

    def input(self, key):
        """
        Handle keyboard input.

        This is called whenever a key is pressed!
        """
        # Call parent input handler first
        super().input(key)

        # Number keys 1-9 select block types
        if key in '123456789':
            block_num = int(key)
            if block_num in config.BLOCK_TYPES:
                self.world_manager.select_block_type(block_num)

    def get_position_string(self):
        """Get a nice string showing the player's position."""
        x = round(self.position.x, 1)
        y = round(self.position.y, 1)
        z = round(self.position.z, 1)
        return f"X: {x}  Y: {y}  Z: {z}"
