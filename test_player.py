import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from player import Player


def test_player_initialization():
    """Test player initialization with correct starting position."""
    player = Player(100, 200)
    assert player.rect.x == 100
    assert player.rect.y == 200
    assert player.rect.width == 30  # PLAYER_SIZE
    assert player.rect.height == 30  # PLAYER_SIZE
    assert player.velocity_x == 0
    assert player.velocity_y == 0
    assert not player.is_jumping
    assert not player.is_on_ground


def test_player_jump():
    """Test player jump mechanics."""
    player = Player(100, 500)
    player.is_on_ground = True

    player.jump()

    assert player.velocity_y == -18  # PLAYER_JUMP_FORCE
    assert player.is_jumping
    assert not player.is_on_ground


def test_player_fall_off_screen():
    """Test player fall detection."""
    player = Player(100, 700)  # SCREEN_HEIGHT (600) + 100
    assert player.check_fall_off_screen()

    player = Player(100, 550)  # SCREEN_HEIGHT (600) - 50
    assert not player.check_fall_off_screen()
