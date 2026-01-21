# ============================================================
# SOUNDS - The noises the game makes!
# ============================================================
# This handles playing sound effects when you:
# - Place a block
# - Break a block
# ============================================================

from ursina import Audio


class SoundManager:
    """
    Manages all the game sounds.

    Plays beeps and boops when you do things!
    """

    def __init__(self):
        """Set up the sound manager."""
        # We'll use simple sounds
        # Ursina can play built-in sounds or load .wav files
        self.sounds_enabled = True

    def play_place(self):
        """Play a sound when placing a block."""
        if not self.sounds_enabled:
            return

        try:
            # Play a simple "pop" sound for placing
            # Using a higher pitch for placing (sounds like building!)
            Audio('sine', pitch=1.5, volume=0.3, autoplay=True)
        except Exception:
            # If sound fails, just continue without it
            pass

    def play_break(self):
        """Play a sound when breaking a block."""
        if not self.sounds_enabled:
            return

        try:
            # Play a lower "thud" sound for breaking
            Audio('sine', pitch=0.8, volume=0.3, autoplay=True)
        except Exception:
            # If sound fails, just continue without it
            pass

    def toggle_sounds(self):
        """Turn sounds on or off."""
        self.sounds_enabled = not self.sounds_enabled
        print(f"Sounds: {'ON' if self.sounds_enabled else 'OFF'}")
