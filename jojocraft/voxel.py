# ============================================================
# VOXEL - This is what a single block looks like!
# ============================================================
# A "voxel" is a 3D pixel - like a cube in Minecraft!
# Each block in the game is one of these Voxel objects.
# ============================================================

from ursina import Button, Vec3, mouse, destroy


class Voxel(Button):
    """
    A single block in the game world.

    It's a cube that you can click on!
    - Left click = break the block
    - Right click = place a new block next to it
    """

    def __init__(self, position, block_type, block_color, world_manager):
        """
        Create a new block.

        position: Where the block is (x, y, z)
        block_type: What kind of block (1=Grass, 2=Dirt, etc.)
        block_color: The color of the block
        world_manager: The world object that keeps track of all blocks
        """
        super().__init__(
            parent=world_manager.scene_parent,
            position=position,
            model='cube',
            origin_y=0.5,  # The block sits on its bottom face
            texture='white_cube',
            color=block_color,
            scale=1,
            collider='box',  # So we can walk on it!
        )

        # Remember what kind of block this is
        self.block_type = block_type
        self.world_manager = world_manager

    def input(self, key):
        """
        Handle mouse clicks on this block.

        This is called when you click while hovering over this block!
        """
        # Only do something if we're hovering over this block
        if self.hovered:
            # Left click = destroy this block
            if key == 'left mouse down':
                self.world_manager.remove_block(self.position)

            # Right click = place a new block next to this one
            elif key == 'right mouse down':
                # mouse.normal tells us which face we clicked on
                # So we place the new block on that face!
                if mouse.normal:
                    new_position = self.position + mouse.normal
                    self.world_manager.add_block(new_position)
