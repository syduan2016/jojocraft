# ============================================================
# WORLD MANAGER - Keeps track of all the blocks!
# ============================================================
# This is like the "brain" of the game world.
# It remembers where every block is and can save/load your world.
# ============================================================

import json
import os
from ursina import Entity, destroy, Vec3

from jojocraft.voxel import Voxel
from jojocraft import config


class WorldManager:
    """
    The World Manager keeps track of all blocks in the game.

    It has a dictionary (like a phone book) that maps
    positions (x, y, z) to the block at that position.
    """

    def __init__(self):
        """Create a new empty world."""
        # This dictionary stores all our blocks
        # Key: (x, y, z) position as a tuple
        # Value: the Voxel object at that position
        self.blocks = {}

        # What block type are we currently placing?
        self.selected_block_type = 1  # Start with Grass

        # Parent entity for all blocks (helps with organization)
        self.scene_parent = Entity()

        # Sound manager (will be set later)
        self.sounds = None

    def add_block(self, position, block_type=None):
        """
        Add a new block to the world.

        position: Where to put the block (x, y, z)
        block_type: What kind of block (if None, use selected type)
        """
        # Convert position to a tuple so we can use it as a dictionary key
        pos_key = (int(position.x), int(position.y), int(position.z))

        # Don't place a block if one already exists there!
        if pos_key in self.blocks:
            return

        # Use the selected block type if none specified
        if block_type is None:
            block_type = self.selected_block_type

        # Get the block info from config
        if block_type not in config.BLOCK_TYPES:
            return

        block_name, block_color = config.BLOCK_TYPES[block_type]

        # Create the new block!
        new_block = Voxel(
            position=Vec3(pos_key[0], pos_key[1], pos_key[2]),
            block_type=block_type,
            block_color=block_color,
            world_manager=self
        )

        # Remember this block in our dictionary
        self.blocks[pos_key] = new_block

        # Play the place sound
        if self.sounds:
            self.sounds.play_place()

    def remove_block(self, position):
        """
        Remove a block from the world.

        position: Which block to remove (x, y, z)
        """
        pos_key = (int(position.x), int(position.y), int(position.z))

        # Check if there's a block there
        if pos_key in self.blocks:
            # Destroy the block entity
            destroy(self.blocks[pos_key])
            # Remove it from our dictionary
            del self.blocks[pos_key]

            # Play the break sound
            if self.sounds:
                self.sounds.play_break()

    def select_block_type(self, block_type):
        """
        Change which block type we're placing.

        block_type: The number of the block type (1, 2, 3, etc.)
        """
        if block_type in config.BLOCK_TYPES:
            self.selected_block_type = block_type
            block_name = config.BLOCK_TYPES[block_type][0]
            print(f"Selected: {block_name}")  # Show in console

    def get_selected_block_name(self):
        """Get the name of the currently selected block."""
        if self.selected_block_type in config.BLOCK_TYPES:
            return config.BLOCK_TYPES[self.selected_block_type][0]
        return "Unknown"

    def save_world(self, filename=None):
        """
        Save the world to a file.

        filename: The file to save to (uses config default if None)
        """
        if filename is None:
            filename = config.SAVE_FILE

        # Create a list of all blocks and their types
        save_data = []
        for pos, block in self.blocks.items():
            save_data.append({
                'x': pos[0],
                'y': pos[1],
                'z': pos[2],
                'type': block.block_type
            })

        # Write to file as JSON
        with open(filename, 'w') as f:
            json.dump(save_data, f, indent=2)

        print(f"World saved! ({len(save_data)} blocks)")

    def load_world(self, filename=None):
        """
        Load a world from a file.

        filename: The file to load from (uses config default if None)
        Returns: True if loaded successfully, False if no save file
        """
        if filename is None:
            filename = config.SAVE_FILE

        # Check if save file exists
        if not os.path.exists(filename):
            print("No save file found. Starting fresh!")
            return False

        # Clear existing blocks first
        self.clear_world()

        # Read the save file
        with open(filename, 'r') as f:
            save_data = json.load(f)

        # Recreate all the blocks
        for block_data in save_data:
            pos = Vec3(block_data['x'], block_data['y'], block_data['z'])
            self.add_block(pos, block_data['type'])

        print(f"World loaded! ({len(save_data)} blocks)")
        return True

    def clear_world(self):
        """Remove all blocks from the world."""
        # Destroy all block entities
        for block in self.blocks.values():
            destroy(block)
        # Clear the dictionary
        self.blocks.clear()

    def get_block_count(self):
        """Return how many blocks are in the world."""
        return len(self.blocks)
