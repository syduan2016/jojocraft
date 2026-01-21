# ============================================================
# TERRAIN GENERATOR - Makes the hills and valleys!
# ============================================================
# This uses something called "Perlin noise" to make natural
# looking hills. It's like a math formula that makes randomness
# look smooth and natural (not all spiky and weird).
# ============================================================

from noise import pnoise2  # Perlin noise function
from ursina import Vec3

from jojocraft import config


def generate_terrain(world_manager):
    """
    Generate the terrain for a new world.

    This creates all the blocks for the ground, using Perlin noise
    to make natural-looking hills and valleys.

    world_manager: The WorldManager to add blocks to
    """
    # Get settings from config
    world_size = config.WORLD_SIZE
    scale = config.NOISE_SCALE
    amplitude = config.NOISE_AMPLITUDE
    base_height = config.BASE_HEIGHT

    print(f"Generating {world_size}x{world_size} world...")

    # Loop through every x and z position in the world
    for x in range(world_size):
        for z in range(world_size):
            # Calculate the height at this position using Perlin noise
            # pnoise2 gives us a smooth random value between -1 and 1
            noise_value = pnoise2(
                x / scale,  # Divide by scale to control smoothness
                z / scale,
                octaves=2,  # How much detail (more = bumpier)
            )

            # Convert noise (-1 to 1) to a height
            # Formula: base_height + (noise_value + 1) * amplitude / 2
            # This gives us heights from base_height to base_height + amplitude
            height = int(base_height + (noise_value + 1) * amplitude / 2)

            # Make sure height is at least 1
            height = max(1, height)

            # Create blocks from y=0 up to the height
            for y in range(height):
                # Decide what type of block based on depth
                if y == height - 1:
                    # Top layer = grass
                    block_type = 1  # Grass
                elif y >= height - 3:
                    # Next few layers = dirt
                    block_type = 2  # Dirt
                else:
                    # Deep underground = stone
                    block_type = 3  # Stone

                # Add this block to the world
                position = Vec3(x, y, z)
                world_manager.add_block(position, block_type)

    print(f"World generated! {world_manager.get_block_count()} blocks created.")


def generate_flat_world(world_manager, height=1):
    """
    Generate a flat world (for testing).

    world_manager: The WorldManager to add blocks to
    height: How tall the flat ground should be
    """
    world_size = config.WORLD_SIZE

    print(f"Generating flat {world_size}x{world_size} world...")

    for x in range(world_size):
        for z in range(world_size):
            for y in range(height):
                if y == height - 1:
                    block_type = 1  # Grass on top
                else:
                    block_type = 2  # Dirt below

                position = Vec3(x, y, z)
                world_manager.add_block(position, block_type)

    print(f"Flat world generated! {world_manager.get_block_count()} blocks.")
