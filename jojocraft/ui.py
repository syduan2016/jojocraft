# ============================================================
# USER INTERFACE - What you see on screen!
# ============================================================
# This shows helpful information on the screen like:
# - Your position (coordinates)
# - What block you have selected
# - Debug information (press F3!)
# ============================================================

from ursina import Text, color, window

from jojocraft import config


class GameUI:
    """
    The game's user interface (UI).

    Shows helpful information on screen!
    """

    def __init__(self, player, world_manager):
        """
        Create the UI elements.

        player: The player (to show their position)
        world_manager: The world manager (to show selected block)
        """
        self.player = player
        self.world_manager = world_manager
        self.debug_mode = config.DEBUG_MODE

        # Crosshair in the center of the screen
        self.crosshair = Text(
            text='+',
            origin=(0, 0),
            scale=2,
            color=color.white,
        )

        # Coordinates display (top left)
        self.coords_text = Text(
            text='X: 0  Y: 0  Z: 0',
            position=(-0.85, 0.45),
            scale=1.5,
            color=color.white,
            background=True,
        )

        # Selected block display (bottom center)
        self.block_text = Text(
            text='Selected: Grass',
            position=(0, -0.45),
            origin=(0, 0),
            scale=1.5,
            color=color.white,
            background=True,
        )

        # Debug info (top right) - hidden by default
        self.debug_text = Text(
            text='',
            position=(0.5, 0.45),
            scale=1.2,
            color=color.yellow,
            background=True,
        )
        self.debug_text.visible = self.debug_mode

        # Help text (bottom left)
        self.help_text = Text(
            text='WASD: Move | Space: Jump | 1-6: Blocks | F3: Debug | Esc: Quit',
            position=(-0.85, -0.45),
            scale=1,
            color=color.light_gray,
        )

    def update(self):
        """
        Update the UI every frame.

        This is called automatically by Ursina!
        """
        # Update coordinates
        if config.SHOW_COORDS:
            self.coords_text.text = self.player.get_position_string()

        # Update selected block
        block_name = self.world_manager.get_selected_block_name()
        self.block_text.text = f"Selected: {block_name}"

        # Update debug info
        if self.debug_mode:
            self.debug_text.text = self._get_debug_info()

    def toggle_debug(self):
        """Turn debug mode on or off (F3 key)."""
        self.debug_mode = not self.debug_mode
        self.debug_text.visible = self.debug_mode
        print(f"Debug mode: {'ON' if self.debug_mode else 'OFF'}")

    def _get_debug_info(self):
        """Get the debug information string."""
        block_count = self.world_manager.get_block_count()
        fps = int(1 / max(0.001, window.dt)) if hasattr(window, 'dt') else 0

        return (
            f"Blocks: {block_count}\n"
            f"FPS: {fps}\n"
            f"World Size: {config.WORLD_SIZE}"
        )
