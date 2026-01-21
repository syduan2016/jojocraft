# JojoCraft - Sprint Plan

## Project Overview
A Minecraft-like voxel sandbox built with Python + Ursina Engine, designed for Jojo (age 8) to play and learn to modify.

---

# PHASE 0: Development Environment

## Sprint 0: Project Infrastructure
**Goal:** A fully configured development environment with testing infrastructure ready for development.

### Tasks

#### TASK-0.1: Repository Initialization
**Description:** Initialize git repository with essential files.
**Deliverable:**
- `git init` executed
- `.gitignore` with: `*.pyc`, `__pycache__/`, `venv/`, `*.json`, `.DS_Store`, `*.egg-info/`
- Initial commit with .gitignore
**Verification:** `git status` shows clean working directory, ignored files not tracked.
**Commit Message:** `chore: initialize git repository with .gitignore`

#### TASK-0.2: Dependencies Specification
**Description:** Create requirements.txt with pinned dependency versions.
**Deliverable:**
- `requirements.txt` with:
  ```
  ursina>=5.0.0
  noise>=1.2.2
  pytest>=7.0.0
  screeninfo>=0.8.0
  pyobjc-framework-Cocoa>=9.0; sys_platform == 'darwin'
  ```
**Verification:** `pip install -r requirements.txt` succeeds on clean virtualenv.
**Commit Message:** `chore: add requirements.txt with pinned versions`

#### TASK-0.3: Package Structure
**Description:** Create Python package directory structure.
**Deliverable:**
- `jojocraft/` directory
- `jojocraft/__init__.py` with `__version__ = "0.1.0"`
- `tests/` directory
- `tests/__init__.py`
- `tests/conftest.py` with pytest fixtures stub
**Verification:** `python -c "import jojocraft; print(jojocraft.__version__)"` prints "0.1.0".
**Commit Message:** `feat: create jojocraft package structure`

#### TASK-0.4: Ursina Smoke Test
**Description:** Verify Ursina engine runs on target platform.
**Deliverable:**
- `jojocraft/main.py` with minimal Ursina app that opens window and closes
- Window opens, renders black screen, closes on Escape
**Verification:** `python -m jojocraft.main` opens window without errors, Escape closes it cleanly.
**Commit Message:** `test: add ursina smoke test`

### Sprint 0 Demo
- Repository initialized with proper structure
- Dependencies install successfully
- Ursina window opens and closes
- Ready for game development

---

# PHASE 1: Minimum Viable Product (MVP)

## Sprint 1: Core Engine & Player Controller
**Goal:** A running Ursina application with a controllable first-person player on a simple test platform.

### Tasks

#### TASK-1.1: Player Configuration Constants
**Description:** Create player-related configuration constants in config.py.
**Deliverable:**
- `jojocraft/config.py` created
- Constants with docstrings:
  - `MOVE_SPEED = 5` (units per second)
  - `JUMP_HEIGHT = 2` (units)
  - `GRAVITY = 1.0` (units per second squared)
  - `MOUSE_SENSITIVITY = (40, 40)` (degrees per mouse unit)
**Verification:** `python -c "from jojocraft.config import MOVE_SPEED; assert MOVE_SPEED == 5"` passes.
**Commit Message:** `feat(config): add player configuration constants`

#### TASK-1.2: World Configuration Constants
**Description:** Add world/terrain configuration constants to config.py.
**Deliverable:**
- Constants added:
  - `WORLD_SIZE = 32` (blocks per axis)
  - `NOISE_SCALE = 24` (larger = smoother)
  - `NOISE_AMPLITUDE = 6` (height variation)
  - `BASE_HEIGHT = 2` (minimum terrain height)
  - `WORLD_SEED = None` (None = random, int = reproducible)
**Verification:** `python -c "from jojocraft.config import WORLD_SIZE; assert WORLD_SIZE > 0"` passes.
**Commit Message:** `feat(config): add world configuration constants`

#### TASK-1.3: Block Type Registry
**Description:** Define block types with names and colors in config.py.
**Deliverable:**
- `BLOCK_TYPES` dictionary:
  ```python
  BLOCK_TYPES = {
      1: ('Grass', color.green),
      2: ('Dirt', color.brown),
      3: ('Stone', color.gray),
      4: ('Wood', color.orange),
      5: ('Water', color.blue),
      6: ('Sand', color.yellow),
      7: ('Leaves', color.lime),
      8: ('Brick', color.red),
      9: ('Glass', color.cyan, {'transparent': True}),
      10: ('Gold', color.gold),
  }
  ```
**Verification:** `python -c "from jojocraft.config import BLOCK_TYPES; assert len(BLOCK_TYPES) >= 6"` passes.
**Commit Message:** `feat(config): add block type registry`

#### TASK-1.4: Window Configuration Constants
**Description:** Add window and visual settings to config.py.
**Deliverable:**
- Constants added:
  - `WINDOW_TITLE = "JojoCraft"`
  - `WINDOW_BORDERLESS = False`
  - `FULLSCREEN = False`
  - `SKY_COLOR = color.rgb(135, 206, 235)` (light blue)
  - `FOG_DENSITY = 0.02`
  - `SAVE_FILE = "jojocraft_world.json"`
**Verification:** `python -c "from jojocraft.config import WINDOW_TITLE; assert 'Jojo' in WINDOW_TITLE"` passes.
**Commit Message:** `feat(config): add window configuration constants`

#### TASK-1.5: Configuration Validation
**Description:** Add validation function for configuration values.
**Deliverable:**
- `validate_config()` function in config.py
- Checks: WORLD_SIZE > 0, MOVE_SPEED > 0, all BLOCK_TYPES have valid colors
- Raises `ValueError` with descriptive message on invalid config
- Called on module import
**Verification:** Temporarily set WORLD_SIZE=-1, import fails with clear error message.
**Commit Message:** `feat(config): add configuration validation`

#### TASK-1.6: Application Entry Point
**Description:** Create main.py that initializes Ursina with config values.
**Deliverable:**
- `jojocraft/main.py` with:
  - Ursina app creation with title from config
  - `window.color` set to SKY_COLOR
  - Sky dome entity
  - `update()` function stub
  - `input(key)` function with Escape handling
  - `if __name__ == '__main__':` guard
**Verification:** `python -m jojocraft.main` opens window with blue sky, Escape closes cleanly.
**Commit Message:** `feat(main): create application entry point with config`

#### TASK-1.7: Player Controller Class
**Description:** Create Player class wrapping FirstPersonController.
**Deliverable:**
- `jojocraft/player.py` with `Player` class
- Extends `FirstPersonController`
- Constructor applies: speed, jump_height, gravity from config
- `get_position_string()` returns "X: 5.0  Y: 12.0  Z: -3.0" format
**Verification:** Instantiate Player, verify `player.speed == config.MOVE_SPEED`.
**Commit Message:** `feat(player): implement player controller class`

#### TASK-1.8: Player Spawn Position
**Description:** Set player spawn position to world center, elevated.
**Deliverable:**
- Player spawns at `(WORLD_SIZE/2, 20, WORLD_SIZE/2)`
- High enough to fall and land on terrain
**Verification:** Print player position on start, verify centered and elevated.
**Commit Message:** `feat(player): set spawn position to world center`

#### TASK-1.9: Test Platform Entity
**Description:** Create a temporary solid platform to prevent infinite falling.
**Deliverable:**
- Large flat Entity at y=0 with collision
- Spans full WORLD_SIZE
- Green color (grass placeholder)
- Clearly marked as temporary (comment: `# TODO: Remove after terrain generation`)
**Verification:** Player falls and lands on platform, can walk on it.
**Commit Message:** `feat(main): add temporary test platform`
**Dependencies:** TASK-1.6, TASK-1.7

#### TASK-1.10: Player Integration
**Description:** Integrate Player into main.py game loop.
**Deliverable:**
- Create Player instance in main.py
- Player reference accessible to other systems
**Verification:** Run game, WASD moves player at MOVE_SPEED, mouse looks, space jumps, gravity works.
**Commit Message:** `feat(main): integrate player controller`
**Dependencies:** TASK-1.7, TASK-1.9

#### TASK-1.11: Sprint 1 Unit Tests
**Description:** Add unit tests for configuration module.
**Deliverable:**
- `tests/test_config.py` with tests:
  - `test_player_config_positive()`: all player values > 0
  - `test_block_types_valid()`: all block types have name and color
  - `test_config_validation()`: invalid config raises ValueError
**Verification:** `pytest tests/test_config.py` passes.
**Commit Message:** `test(config): add configuration unit tests`

### Sprint 1 Demo
- Application window opens with blue sky
- Player can move (WASD), look (mouse), jump (space)
- Player lands on test platform (doesn't fall forever)
- Escape closes application cleanly
- Tests pass

---

## Sprint 2: Voxel System & World Management
**Goal:** Render colored blocks that the player can interact with (place and break).

### Tasks

#### TASK-2.1: Voxel Entity Class
**Description:** Create Voxel class that renders a colored cube with collision.
**Deliverable:**
- `jojocraft/voxel.py` with `Voxel` class
- Extends Ursina `Entity` (NOT Button)
- Constructor: `position`, `block_type`, `block_color`, `world_manager`
- Model: `'cube'`, texture: `'white_cube'`
- Collider: `'box'` for physics collision
- `input()` method stub (empty, for later)
**Verification:** Create Voxel at (0,0,0) with green color, verify: (1) renders as 1x1x1 cube, (2) player cannot walk through it.
**Commit Message:** `feat(voxel): create voxel block entity`

#### TASK-2.2: Position Key Utility
**Description:** Create utility function for converting positions to dictionary keys.
**Deliverable:**
- In `world.py`: `def pos_to_key(position) -> tuple`
- Converts Vec3 or tuple to `(int(x), int(y), int(z))`
- Handles float positions by truncating
**Verification:** `pos_to_key(Vec3(1.5, 2.7, 3.1)) == (1, 2, 3)`.
**Commit Message:** `feat(world): add position to key utility`

#### TASK-2.3: World Manager Class
**Description:** Create WorldManager class for block storage.
**Deliverable:**
- `jojocraft/world.py` with `WorldManager` class
- `blocks = {}` dictionary (key: position tuple, value: Voxel)
- `scene_parent` Entity for block hierarchy
- `selected_block_type = 1` default
- `sounds = None` placeholder for sound manager
**Verification:** `wm = WorldManager(); assert wm.blocks == {}`.
**Commit Message:** `feat(world): create world manager class`
**Dependencies:** TASK-2.2

#### TASK-2.4: World Manager - Add Block
**Description:** Implement add_block method on WorldManager.
**Deliverable:**
- `add_block(position, block_type=None)` method
- Uses `pos_to_key()` for dictionary key
- Skips if position already occupied (no overwrite)
- Creates Voxel with correct color from BLOCK_TYPES
- Stores in `self.blocks`
- Returns True if added, False if skipped
**Verification:** Add block at (0,0,0), verify `get_block_count() == 1`. Add same position, returns False, count still 1.
**Commit Message:** `feat(world): implement add_block method`
**Dependencies:** TASK-2.1, TASK-2.3

#### TASK-2.5: World Manager - Remove Block
**Description:** Implement remove_block method on WorldManager.
**Deliverable:**
- `remove_block(position)` method
- Uses `pos_to_key()` for dictionary key
- Calls `destroy()` on Voxel entity
- Removes from `self.blocks`
- Returns True if removed, False if no block at position
**Verification:** Add block, remove it, verify `get_block_count() == 0`. Remove non-existent, returns False.
**Commit Message:** `feat(world): implement remove_block method`
**Dependencies:** TASK-2.4

#### TASK-2.6: World Manager - Block Selection
**Description:** Implement block type selection method.
**Deliverable:**
- `select_block_type(block_type)` method
- Validates block_type exists in BLOCK_TYPES
- Sets `self.selected_block_type`
- `get_selected_block_name()` returns current block name
**Verification:** `select_block_type(2)`, verify `get_selected_block_name() == 'Dirt'`.
**Commit Message:** `feat(world): implement block type selection`
**Dependencies:** TASK-2.3

#### TASK-2.7: World Manager - Helper Methods
**Description:** Add utility methods to WorldManager.
**Deliverable:**
- `get_block_count()` returns `len(self.blocks)`
- `get_block_at(position)` returns Voxel or None
- `clear_world()` destroys all blocks, clears dictionary
**Verification:** Add 3 blocks, `get_block_count() == 3`, `clear_world()`, count is 0.
**Commit Message:** `feat(world): add helper methods`
**Dependencies:** TASK-2.5

#### TASK-2.8: Render Test Floor with Voxels
**Description:** Replace test platform with voxel-based floor.
**Deliverable:**
- Remove temporary platform from TASK-1.9
- In main.py, create WorldManager
- Loop: place grass blocks at y=0 for 8x8 grid
- Player spawns above floor
**Verification:** Run game, player lands on green voxel floor, each block is distinct cube.
**Commit Message:** `feat(main): render voxel test floor`
**Dependencies:** TASK-2.4

#### TASK-2.9: Block Destruction (Left Click)
**Description:** Implement left-click to destroy hovered block.
**Deliverable:**
- In `Voxel.input()`, check `self.hovered` and `key == 'left mouse down'`
- Call `self.world_manager.remove_block(self.position)`
**Verification:** Run game, left-click a floor block, block disappears, hole visible.
**Commit Message:** `feat(voxel): implement block destruction`
**Dependencies:** TASK-2.5

#### TASK-2.10: Block Placement (Right Click)
**Description:** Implement right-click to place block adjacent to hovered block.
**Deliverable:**
- In `Voxel.input()`, check `self.hovered` and `key == 'right mouse down'`
- Calculate `new_position = self.position + mouse.normal`
- Call `self.world_manager.add_block(new_position)`
**Verification:** Right-click top face of block at (0,0,0), new block appears at (0,1,0). Right-click north face, block at (0,0,-1).
**Commit Message:** `feat(voxel): implement block placement`
**Dependencies:** TASK-2.4

#### TASK-2.11: Prevent Block Placement in Player
**Description:** Prevent placing blocks where player is standing.
**Deliverable:**
- In `add_block()`, check if position intersects player bounding box
- If yes, skip placement and return False
- Player bounding box approximation: 1x2x1 centered on player position
**Verification:** Try to place block at player position, placement fails.
**Commit Message:** `feat(world): prevent block placement in player`
**Dependencies:** TASK-2.10

#### TASK-2.12: Block Type Selection (Number Keys)
**Description:** Number keys 1-9 and 0 select block types.
**Deliverable:**
- In `Player.input()`, detect keys '1' through '9' and '0'
- Map: '1'-'9' to types 1-9, '0' to type 10
- Call `world_manager.select_block_type()`
- Print selected block name to console
**Verification:** Press 2, place block, verify brown (dirt). Press 3, place, verify gray (stone).
**Commit Message:** `feat(player): implement block type selection keys`
**Dependencies:** TASK-2.6

#### TASK-2.13: Sprint 2 Unit Tests
**Description:** Add unit tests for world manager.
**Deliverable:**
- `tests/test_world.py` with tests:
  - `test_pos_to_key()`: various position formats
  - `test_add_block()`: successful add returns True
  - `test_add_block_duplicate()`: duplicate returns False
  - `test_remove_block()`: successful remove returns True
  - `test_remove_block_missing()`: missing returns False
  - `test_block_count()`: count accurate after operations
**Verification:** `pytest tests/test_world.py` passes.
**Commit Message:** `test(world): add world manager unit tests`

### Sprint 2 Demo
- Player walks on voxel floor (8x8 test grid)
- Left-click removes blocks (can dig holes)
- Right-click places blocks (can build towers)
- Keys 1-9, 0 switch between 10 block colors
- Cannot place blocks inside player
- Tests pass

---

## Sprint 3: Terrain Generation & Persistence
**Goal:** Procedurally generated terrain with hills and save/load functionality.

### Tasks

#### TASK-3.1: Terrain Module Setup
**Description:** Create terrain.py module with stub functions.
**Deliverable:**
- `jojocraft/terrain.py` created
- `from noise import pnoise2` import
- `generate_terrain(world_manager)` stub that passes
- `generate_flat_world(world_manager, height=1)` stub
**Verification:** `from jojocraft.terrain import generate_terrain` succeeds.
**Commit Message:** `feat(terrain): create terrain module`

#### TASK-3.2: Perlin Noise Height Function
**Description:** Implement height calculation using Perlin noise.
**Deliverable:**
- `calculate_height(x, z, scale, amplitude, base)` function
- Formula: `int(base + (pnoise2(x/scale, z/scale, octaves=2) + 1) * amplitude / 2)`
- Returns height >= base always
- Optional seed parameter for reproducibility
**Verification:** Unit test: (1) heights in range [base, base+amplitude], (2) same x,z returns same height, (3) different x,z may return different heights.
**Commit Message:** `feat(terrain): implement perlin noise height calculation`

#### TASK-3.3: Block Layer Assignment Function
**Description:** Determine block type based on depth below surface.
**Deliverable:**
- `get_block_type_at_depth(depth_from_surface, surface_height)` function
- depth 0 (surface) = Grass
- depth 1-2 = Dirt
- depth 3+ = Stone
**Verification:** Unit test: `get_block_type_at_depth(0, 5) == 1` (Grass), `get_block_type_at_depth(3, 5) == 3` (Stone).
**Commit Message:** `feat(terrain): implement block layer assignment`

#### TASK-3.4: Generate Terrain Function
**Description:** Implement full terrain generation.
**Deliverable:**
- `generate_terrain(world_manager)` populates world with blocks
- Uses `calculate_height()` and `get_block_type_at_depth()`
- Loops x in range(WORLD_SIZE), z in range(WORLD_SIZE)
- Prints progress: "Generating {WORLD_SIZE}x{WORLD_SIZE} world..."
- Prints completion: "World generated! {count} blocks created."
**Verification:** Run game, see rolling hills with green tops, brown middles, gray depths.
**Commit Message:** `feat(terrain): implement full terrain generation`
**Dependencies:** TASK-3.2, TASK-3.3

#### TASK-3.5: Integrate Terrain Generation
**Description:** Replace test floor with generated terrain.
**Deliverable:**
- Remove 8x8 test floor code from main.py
- Call `generate_terrain(world_manager)` on start
- Player spawns high enough to land on terrain
**Verification:** Run game, see procedural hills instead of flat floor.
**Commit Message:** `feat(main): integrate terrain generation`
**Dependencies:** TASK-3.4

#### TASK-3.6: World Save - JSON Serialization
**Description:** Implement save_world method to serialize to JSON.
**Deliverable:**
- `WorldManager.save_world(filename=None)` method
- Uses `config.SAVE_FILE` as default filename
- Serializes each block as `{"x": int, "y": int, "z": int, "type": int}`
- Writes JSON array to file with `indent=2`
- Prints "World saved! ({count} blocks)"
- Returns True on success
**Verification:** Place some blocks, call `save_world()`, verify JSON file exists with correct structure.
**Commit Message:** `feat(world): implement save to JSON`

#### TASK-3.7: World Save - Error Handling
**Description:** Add error handling to save_world.
**Deliverable:**
- Wrap file write in try/except
- Handle: PermissionError, OSError
- Print error message on failure
- Return False on error
**Verification:** Set filename to read-only path, verify graceful failure with error message.
**Commit Message:** `feat(world): add save error handling`
**Dependencies:** TASK-3.6

#### TASK-3.8: World Load - JSON Deserialization
**Description:** Implement load_world method to read from JSON.
**Deliverable:**
- `WorldManager.load_world(filename=None)` method
- Uses `config.SAVE_FILE` as default
- Returns False if file doesn't exist (not an error)
- Calls `clear_world()` before loading
- Reads JSON, calls `add_block()` for each entry
- Prints "World loaded! ({count} blocks)"
- Returns True on success
**Verification:** Save world, call `load_world()`, verify same blocks appear.
**Commit Message:** `feat(world): implement load from JSON`
**Dependencies:** TASK-3.6

#### TASK-3.9: World Load - Error Handling
**Description:** Add error handling to load_world.
**Deliverable:**
- Handle: JSONDecodeError (corrupted file)
- Handle: KeyError (missing required fields)
- Print descriptive error message
- Return False on error (don't crash)
**Verification:** Create malformed JSON file, verify graceful failure.
**Commit Message:** `feat(world): add load error handling`
**Dependencies:** TASK-3.8

#### TASK-3.10: Auto-Save on Quit
**Description:** Automatically save world on Escape press.
**Deliverable:**
- In main.py `input()`, detect 'escape' key
- Print "Saving world..."
- Call `world.save_world()`
- Print "Goodbye!"
- Call `application.quit()`
**Verification:** Build something, press Escape, verify save file updated.
**Commit Message:** `feat(main): implement auto-save on quit`
**Dependencies:** TASK-3.6

#### TASK-3.11: Auto-Load on Start
**Description:** Load saved world on start if exists.
**Deliverable:**
- In main.py, call `world.load_world()` before terrain generation
- If returns True, skip terrain generation
- If returns False, generate new terrain
**Verification:** Build, quit, restart, verify builds persist. Delete save, restart, verify fresh terrain.
**Commit Message:** `feat(main): implement auto-load on start`
**Dependencies:** TASK-3.8, TASK-3.5

#### TASK-3.12: Sprint 3 Unit Tests
**Description:** Add unit tests for terrain and save/load.
**Deliverable:**
- `tests/test_terrain.py`:
  - `test_calculate_height_bounds()`: height within expected range
  - `test_calculate_height_deterministic()`: same input = same output
  - `test_block_layer_assignment()`: correct types at depths
- `tests/test_save_load.py`:
  - `test_save_creates_file()`: file exists after save
  - `test_save_load_roundtrip()`: load restores exact blocks
  - `test_load_missing_file()`: returns False, no crash
**Verification:** `pytest tests/test_terrain.py tests/test_save_load.py` passes.
**Commit Message:** `test: add terrain and save/load tests`

### Sprint 3 Demo
- Game starts with procedural hills (if new) or saved world (if exists)
- Player can build and modify terrain
- Press Escape to quit and auto-save
- Restart game, all changes persist
- Delete save file to get fresh world
- Tests pass

---

## Sprint 4: User Interface & Polish
**Goal:** On-screen HUD, debug mode, sound effects, and quality-of-life features.

### Tasks

#### TASK-4.1: UI Module Setup
**Description:** Create ui.py with GameUI class skeleton.
**Deliverable:**
- `jojocraft/ui.py` with `GameUI` class
- Constructor: `__init__(self, player, world_manager)`
- `update()` method stub (empty)
- `debug_mode = False` attribute
**Verification:** `from jojocraft.ui import GameUI` succeeds.
**Commit Message:** `feat(ui): create UI module`

#### TASK-4.2: Crosshair Display
**Description:** Render crosshair in screen center.
**Deliverable:**
- In GameUI `__init__`, create `Text` entity
- Text: '+', origin: (0,0), scale: 2, color: white
**Verification:** Run game, see '+' crosshair centered on screen.
**Commit Message:** `feat(ui): add crosshair`
**Dependencies:** TASK-4.1

#### TASK-4.3: Coordinate Display
**Description:** Show player coordinates on screen.
**Deliverable:**
- Create `Text` entity positioned top-left (-0.85, 0.45)
- In `update()`, call `player.get_position_string()`
- Set text to coordinates
**Verification:** Run game, move around, verify coordinates update in real-time.
**Commit Message:** `feat(ui): add coordinate display`
**Dependencies:** TASK-4.1

#### TASK-4.4: Block Selector Display
**Description:** Show currently selected block name.
**Deliverable:**
- Create `Text` entity positioned bottom-center (0, -0.45)
- Origin: (0,0) for centering
- In `update()`, get block name from world_manager
- Text: "Selected: {name}"
**Verification:** Press 1-6, verify display updates with correct block name.
**Commit Message:** `feat(ui): add block selector display`
**Dependencies:** TASK-4.1

#### TASK-4.5: Help Text Display
**Description:** Show control hints at bottom of screen.
**Deliverable:**
- Create `Text` entity positioned bottom-left
- Static text: "WASD: Move | Space: Jump | 1-9: Blocks | F3: Debug | Esc: Quit"
- Small scale (1), light gray color
**Verification:** Run game, see help text at bottom of screen.
**Commit Message:** `feat(ui): add help text`
**Dependencies:** TASK-4.1

#### TASK-4.6: Debug Text Display
**Description:** Create debug info panel (initially hidden).
**Deliverable:**
- Create `Text` entity positioned top-right (0.5, 0.45)
- Initially `visible = False`
- Color: yellow for visibility
- Content updated in `update()` (if visible)
**Verification:** Debug text entity exists but not visible on start.
**Commit Message:** `feat(ui): create debug text panel`
**Dependencies:** TASK-4.1

#### TASK-4.7: Debug Info Content
**Description:** Populate debug panel with useful info.
**Deliverable:**
- `_get_debug_info()` private method
- Returns string with:
  - Block count: `world_manager.get_block_count()`
  - FPS: `int(1 / max(0.001, time.dt))`
  - World size: from config
- Called in `update()` only when `debug_mode == True`
**Verification:** Enable debug mode, verify info is accurate and updates.
**Commit Message:** `feat(ui): implement debug info content`
**Dependencies:** TASK-4.6

#### TASK-4.8: Debug Mode Toggle (F3)
**Description:** F3 key toggles debug panel visibility.
**Deliverable:**
- `toggle_debug()` method on GameUI
- Flips `debug_mode` boolean
- Toggles `debug_text.visible`
- Prints "Debug mode: ON/OFF" to console
- In main.py `input()`, call `ui.toggle_debug()` on 'f3'
**Verification:** Press F3, debug info appears. Press F3 again, info hides.
**Commit Message:** `feat(ui): implement F3 debug toggle`
**Dependencies:** TASK-4.7

#### TASK-4.9: UI Integration
**Description:** Integrate GameUI into main.py.
**Deliverable:**
- Create `GameUI` instance after player and world
- Call `ui.update()` in main `update()` function
**Verification:** Run game, all UI elements visible and updating.
**Commit Message:** `feat(main): integrate game UI`
**Dependencies:** TASK-4.8

#### TASK-4.10: Sound Manager Setup
**Description:** Create sounds.py with SoundManager class.
**Deliverable:**
- `jojocraft/sounds.py` with `SoundManager` class
- `sounds_enabled = True` attribute
- `play_place()` stub method
- `play_break()` stub method
- `toggle_sounds()` flips enabled and prints state
**Verification:** `from jojocraft.sounds import SoundManager` succeeds.
**Commit Message:** `feat(sounds): create sound manager`

#### TASK-4.11: Place Sound Effect
**Description:** Implement place block sound.
**Deliverable:**
- In `play_place()`, create `Audio('sine', pitch=1.5, volume=0.3, autoplay=True)`
- Wrap in try/except to handle audio failures gracefully
- Only play if `sounds_enabled`
**Verification:** Place a block, hear higher-pitched sound.
**Commit Message:** `feat(sounds): implement place sound`
**Dependencies:** TASK-4.10

#### TASK-4.12: Break Sound Effect
**Description:** Implement break block sound.
**Deliverable:**
- In `play_break()`, create `Audio('sine', pitch=0.8, volume=0.3, autoplay=True)`
- Wrap in try/except
- Only play if `sounds_enabled`
**Verification:** Break a block, hear lower-pitched sound.
**Commit Message:** `feat(sounds): implement break sound`
**Dependencies:** TASK-4.10

#### TASK-4.13: Sound Integration
**Description:** Connect SoundManager to WorldManager.
**Deliverable:**
- Create `SoundManager` instance in main.py
- Assign to `world.sounds`
- In `WorldManager.add_block()`, call `self.sounds.play_place()` if sounds exists
- In `WorldManager.remove_block()`, call `self.sounds.play_break()` if sounds exists
**Verification:** Place and break blocks, hear appropriate sounds.
**Commit Message:** `feat(main): integrate sound manager`
**Dependencies:** TASK-4.11, TASK-4.12

#### TASK-4.14: Sound Toggle Key (M)
**Description:** M key toggles sound on/off.
**Deliverable:**
- In main.py `input()`, detect 'm' key
- Call `sounds.toggle_sounds()`
**Verification:** Press M, see "Sounds: OFF". Place block, no sound. Press M, sounds return.
**Commit Message:** `feat(main): implement M key sound toggle`
**Dependencies:** TASK-4.13

#### TASK-4.15: Manual Save Key (F5)
**Description:** F5 key manually saves world.
**Deliverable:**
- In main.py `input()`, detect 'f5' key
- Call `world.save_world()`
**Verification:** Build something, press F5, see "World saved!" message.
**Commit Message:** `feat(main): implement F5 manual save`

#### TASK-4.16: Console Welcome Message
**Description:** Print helpful startup information.
**Deliverable:**
- Print formatted banner with game title
- Print all controls
- Print "Have fun, Jojo!" message
- Appears before game loop starts
**Verification:** Run game, see formatted welcome in terminal.
**Commit Message:** `feat(main): add console welcome message`

### Sprint 4 Demo
- Full HUD: crosshair, coordinates, selected block, help text
- F3 shows debug info (block count, FPS)
- Sound effects on place/break
- M to mute, F5 to save
- Polished startup experience
- Complete Phase 1 MVP

---

# PHASE 2: Enhanced Gameplay

## Sprint 5: Extended Block System
**Goal:** More block types with special properties and visual feedback.

### Tasks

#### TASK-5.1: Block Hover Highlight
**Description:** Highlight block being looked at.
**Deliverable:**
- In Voxel `__init__`, set `highlight_color = color.white33`
- Ursina automatically shows highlight when hovered
**Verification:** Look at blocks, see subtle highlight on target block.
**Commit Message:** `feat(voxel): add hover highlight`

#### TASK-5.2: Glass Block Transparency
**Description:** Make glass blocks semi-transparent.
**Deliverable:**
- Check BLOCK_TYPES entry for 'transparent' flag
- If transparent, set `voxel.alpha = 0.5`
- Set `voxel.render_queue = 3` for proper transparency sorting
**Verification:** Place glass blocks, can see through them to blocks behind.
**Commit Message:** `feat(voxel): implement glass transparency`

#### TASK-5.3: Block Placement Preview
**Description:** Show ghost block where new block will be placed.
**Deliverable:**
- Add `preview_block` Entity to WorldManager (cube, alpha=0.3)
- In main `update()`, raycast from camera
- If hit block face, position preview at potential placement position
- Match preview color to selected block type
- Hide preview if no valid placement target
**Verification:** Look at block face, see transparent preview of where block will go.
**Commit Message:** `feat(world): implement placement preview`

#### TASK-5.4: Sprint 5 Tests
**Description:** Add tests for block properties.
**Deliverable:**
- Test glass blocks have correct alpha
- Test highlight color is set
**Verification:** `pytest` passes with new tests.
**Commit Message:** `test: add block property tests`

### Sprint 5 Demo
- Visual feedback when targeting blocks
- Glass blocks are see-through
- Preview shows where block will be placed
- More polished building experience

---

## Sprint 6: Biomes & World Variety
**Goal:** Different terrain types with varied appearances.

### Tasks

#### TASK-6.1: Biome Enum Definition
**Description:** Define biome types.
**Deliverable:**
- `jojocraft/biomes.py` created
- Enum: `PLAINS`, `DESERT`, `FOREST`, `MOUNTAINS`
- Each has height parameters: `amplitude_multiplier`, `base_offset`
**Verification:** Import biomes, verify enum values accessible.
**Commit Message:** `feat(biomes): define biome types`

#### TASK-6.2: Biome Determination Function
**Description:** Determine biome at world position.
**Deliverable:**
- `get_biome(x, z)` function
- Uses secondary Perlin noise at large scale
- Maps noise value ranges to biomes
- Deterministic for same coordinates
**Verification:** Unit test: same x,z returns same biome.
**Commit Message:** `feat(biomes): implement biome determination`
**Dependencies:** TASK-6.1

#### TASK-6.3: Biome Height Profiles
**Description:** Each biome has different terrain height.
**Deliverable:**
- PLAINS: amplitude * 0.5 (flat)
- MOUNTAINS: amplitude * 2.0 (steep)
- DESERT: amplitude * 0.8 (dunes)
- FOREST: amplitude * 1.0 (normal hills)
- Modify `generate_terrain()` to use biome modifiers
**Verification:** Generate world, see distinct height differences in regions.
**Commit Message:** `feat(terrain): implement biome height profiles`
**Dependencies:** TASK-6.2

#### TASK-6.4: Biome Surface Blocks
**Description:** Different biomes have different surface.
**Deliverable:**
- PLAINS: grass surface
- DESERT: sand surface and subsurface
- FOREST: grass with darker appearance
- MOUNTAINS: stone near peaks (above certain height)
- Modify `get_block_type_at_depth()` to accept biome parameter
**Verification:** Walk to different biomes, see different surface materials.
**Commit Message:** `feat(terrain): implement biome surface blocks`
**Dependencies:** TASK-6.3

#### TASK-6.5: Tree Structure Function
**Description:** Define tree block pattern.
**Deliverable:**
- `get_tree_blocks(base_x, base_y, base_z)` returns list of (position, block_type)
- 4-block wood trunk
- 3x3x2 leaves cluster on top
- Returns relative positions
**Verification:** Unit test: returns expected block count and types.
**Commit Message:** `feat(terrain): define tree structure`

#### TASK-6.6: Tree Placement in Forest
**Description:** Place trees in forest biome.
**Deliverable:**
- In terrain generation, after placing surface:
- If biome is FOREST and random check passes (10% chance)
- Call `get_tree_blocks()` and place each block
- Skip if would overlap existing blocks
**Verification:** Forest biome has scattered trees made of wood and leaves.
**Commit Message:** `feat(terrain): implement tree generation`
**Dependencies:** TASK-6.5, TASK-6.4

#### TASK-6.7: Sprint 6 Tests
**Description:** Add biome and tree tests.
**Deliverable:**
- Test biome determination is consistent
- Test tree structure returns valid positions
- Test surface blocks match biome
**Verification:** `pytest` passes.
**Commit Message:** `test: add biome and tree tests`

### Sprint 6 Demo
- World has distinct biomes (visible terrain differences)
- Deserts are sandy and relatively flat
- Mountains are tall and rocky at peaks
- Forests have trees to climb and harvest
- More interesting exploration

---

## Sprint 7: Day/Night Cycle
**Goal:** Time-based lighting changes.

### Tasks

#### TASK-7.1: Game Time Class
**Description:** Track in-game time.
**Deliverable:**
- `jojocraft/game_time.py` with `GameTime` class
- `time_of_day` float: 0.0 (midnight) to 1.0 (next midnight), 0.5 is noon
- `DAY_LENGTH_SECONDS` in config (default: 600 = 10 real minutes per game day)
- `update(dt)` advances time, wraps at 1.0
- `is_day()` returns True if 0.25 < time < 0.75
**Verification:** Unit test: time advances correctly, wraps properly.
**Commit Message:** `feat(time): create game time system`

#### TASK-7.2: Sky Color Keyframes
**Description:** Define sky colors for times of day.
**Deliverable:**
- Color constants in game_time.py:
  - Dawn (0.25): orange
  - Noon (0.5): light blue
  - Dusk (0.75): red-orange
  - Midnight (0.0/1.0): dark blue
- `get_sky_color(time_of_day)` interpolates between keyframes
**Verification:** Unit test: noon returns blue, midnight returns dark.
**Commit Message:** `feat(time): define sky color keyframes`
**Dependencies:** TASK-7.1

#### TASK-7.3: Sky Color Updates
**Description:** Update sky color based on time.
**Deliverable:**
- In main `update()`, call `game_time.update(time.dt)`
- Get sky color from `get_sky_color()`
- Set `window.color` to interpolated color
**Verification:** Watch sky transition through colors over a day cycle.
**Commit Message:** `feat(main): update sky color with time`
**Dependencies:** TASK-7.2

#### TASK-7.4: Time Display UI
**Description:** Show current time on screen.
**Deliverable:**
- Add time display to debug panel
- Format: "Time: 12:00" (convert time_of_day to hours:minutes)
- Sun icon (O) during day, moon icon (C) at night
**Verification:** Debug mode shows time, icon changes day/night.
**Commit Message:** `feat(ui): add time display`
**Dependencies:** TASK-7.3

#### TASK-7.5: Sprint 7 Tests
**Description:** Add time system tests.
**Deliverable:**
- Test time advances correctly
- Test time wraps at boundaries
- Test sky colors at key times
**Verification:** `pytest` passes.
**Commit Message:** `test: add time system tests`

### Sprint 7 Demo
- Dynamic day/night cycle
- Sky transitions through dawn, day, dusk, night
- Time visible in debug mode
- More atmospheric experience

---

## Sprint 8: Inventory System
**Goal:** Resource management - blocks must be collected before placing.

### Tasks

#### TASK-8.1: Inventory Class
**Description:** Create inventory data structure.
**Deliverable:**
- `jojocraft/inventory.py` with `Inventory` class
- `items = {}` dict: block_type -> count
- `add(block_type, amount=1)` increases count
- `remove(block_type, amount=1)` decreases count, returns False if insufficient
- `get_count(block_type)` returns count (0 if not present)
- `has(block_type, amount=1)` returns True if sufficient
**Verification:** Unit tests for all operations, including edge cases.
**Commit Message:** `feat(inventory): create inventory class`

#### TASK-8.2: Starting Inventory
**Description:** Configure starting blocks.
**Deliverable:**
- `STARTING_INVENTORY` in config: `{1: 64, 2: 64, 3: 32, 4: 16}` (grass, dirt, stone, wood)
- Inventory initialized with starting items
**Verification:** New game has starting blocks.
**Commit Message:** `feat(config): add starting inventory`
**Dependencies:** TASK-8.1

#### TASK-8.3: Block Collection on Break
**Description:** Add broken blocks to inventory.
**Deliverable:**
- Create Inventory instance in main.py
- Connect to WorldManager as `world.inventory`
- In `remove_block()`, call `inventory.add(block.block_type)`
**Verification:** Break grass block, inventory grass count increases.
**Commit Message:** `feat(world): collect blocks on break`
**Dependencies:** TASK-8.2

#### TASK-8.4: Block Consumption on Place
**Description:** Placing requires and consumes blocks.
**Deliverable:**
- In `add_block()`, check `inventory.has(block_type)`
- If yes, call `inventory.remove(block_type)` and place
- If no, skip placement (optionally play error sound)
**Verification:** Empty inventory, cannot place. Break block, can place one.
**Commit Message:** `feat(world): consume inventory on place`
**Dependencies:** TASK-8.3

#### TASK-8.5: Inventory HUD
**Description:** Show inventory on screen.
**Deliverable:**
- Horizontal bar at bottom showing block types 1-6
- Show count below each
- Highlight currently selected type
- Update in real-time
**Verification:** HUD shows counts, updates on place/break.
**Commit Message:** `feat(ui): add inventory display`
**Dependencies:** TASK-8.4

#### TASK-8.6: Inventory Persistence
**Description:** Save/load inventory with world.
**Deliverable:**
- Add `"inventory": {type: count}` to save JSON
- Save inventory in `save_world()`
- Load inventory in `load_world()`
**Verification:** Collect blocks, save, restart, inventory preserved.
**Commit Message:** `feat(world): persist inventory`
**Dependencies:** TASK-8.5

#### TASK-8.7: Creative Mode Toggle
**Description:** Toggle infinite resources mode.
**Deliverable:**
- `CREATIVE_MODE = False` in config
- `creative_mode` flag in WorldManager
- If creative, skip inventory checks
- In-game toggle with 'C' key (or config only)
**Verification:** Enable creative, can place unlimited blocks.
**Commit Message:** `feat(world): add creative mode`

#### TASK-8.8: Sprint 8 Tests
**Description:** Add inventory tests.
**Deliverable:**
- Test add/remove operations
- Test insufficient removal returns False
- Test persistence roundtrip
**Verification:** `pytest` passes.
**Commit Message:** `test: add inventory tests`

### Sprint 8 Demo
- Blocks are resources to collect
- Breaking gives materials
- Placing requires materials
- Inventory visible on screen
- Optional creative mode for unlimited building
- Inventory persists with save

---

# Summary

| Phase | Sprint | Goal | Key Deliverable |
|-------|--------|------|-----------------|
| 0 | 0 | Infrastructure | Dev environment ready |
| 1 | 1 | Core Engine | Player moves in world |
| 1 | 2 | Voxel System | Place/break blocks |
| 1 | 3 | Terrain & Save | Procedural terrain, persistence |
| 1 | 4 | UI & Polish | HUD, sounds, complete MVP |
| 2 | 5 | Extended Blocks | Transparency, preview |
| 2 | 6 | Biomes | Varied terrain, trees |
| 2 | 7 | Day/Night | Time-based lighting |
| 2 | 8 | Inventory | Resource management |

## Task Naming Convention
- `TASK-{sprint}.{number}`: Main implementation tasks
- Prefixes in commit messages:
  - `feat`: New feature
  - `fix`: Bug fix
  - `test`: Tests
  - `chore`: Maintenance
  - `docs`: Documentation

## Dependencies
Tasks should be completed in order within a sprint unless otherwise noted. Cross-sprint dependencies are documented in task descriptions.

## Testing Strategy
- Unit tests added in final task of each sprint
- Run `pytest` before sprint demo
- All tests must pass before sprint is complete

## Definition of Done
A task is complete when:
1. Code is implemented and committed
2. Verification steps pass
3. No regressions in existing tests
4. Code follows existing style/patterns

A sprint is complete when:
1. All tasks are done
2. All tests pass
3. Demo can be performed successfully
4. Builds on previous sprint functionality
