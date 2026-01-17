from platform_block import PlatformBlock
from coin import Coin
from enemy import Enemy
from gate import Gate


def create_level_1():
    platforms = [
        PlatformBlock(0, 550, 800),
        PlatformBlock(250, 480, 150),
        PlatformBlock(500, 420, 150),
        PlatformBlock(300, 350, 180),
        PlatformBlock(50, 280, 150),
        PlatformBlock(280, 210, 200),
        PlatformBlock(550, 150, 180),
        PlatformBlock(100, 120, 120),
    ]

    coins = [
        Coin(325, 450),
        Coin(575, 390),
        Coin(390, 320),
        Coin(125, 250),
        Coin(380, 180),
        Coin(640, 120),
        Coin(160, 90),
        Coin(400, 520),
        Coin(600, 520),
        Coin(200, 520),
    ]

    enemies = [
        Enemy(300, 320, 130),
        Enemy(400, 510, 150),
    ]

    gate = Gate(130, 60)

    return {
        "platforms": platforms,
        "coins": coins,
        "enemies": enemies,
        "gate": gate,
        "player_start": (50, 500),
    }


def create_level_2():
    platforms = [
        PlatformBlock(0, 550, 200),
        PlatformBlock(300, 500, 100),
        PlatformBlock(500, 450, 100),
        PlatformBlock(650, 400, 150),
        PlatformBlock(450, 320, 150),
        PlatformBlock(250, 250, 150),
        PlatformBlock(50, 350, 120),
        PlatformBlock(100, 180, 150),
        PlatformBlock(350, 120, 150),
        PlatformBlock(550, 80, 150),
        PlatformBlock(700, 200, 100),
    ]

    coins = [
        Coin(350, 470),
        Coin(550, 420),
        Coin(725, 370),
        Coin(525, 290),
        Coin(325, 220),
        Coin(110, 320),
        Coin(175, 150),
        Coin(425, 90),
        Coin(625, 50),
        Coin(750, 170),
        Coin(100, 520),
        Coin(600, 320),
        Coin(400, 350),
        Coin(200, 400),
        Coin(750, 520),
    ]

    enemies = [
        Enemy(450, 300, 100),
        Enemy(250, 230, 100),
        Enemy(100, 160, 100),
        Enemy(350, 100, 100),
    ]

    gate = Gate(720, 140)

    return {
        "platforms": platforms,
        "coins": coins,
        "enemies": enemies,
        "gate": gate,
        "player_start": (50, 500),
    }


def create_level_3():
    platforms = [
        PlatformBlock(0, 550, 150),
        PlatformBlock(250, 520, 80),
        PlatformBlock(420, 480, 80),
        PlatformBlock(580, 440, 80),
        PlatformBlock(700, 380, 100),
        PlatformBlock(500, 300, 100),
        PlatformBlock(300, 350, 100),
        PlatformBlock(100, 280, 100),
        PlatformBlock(50, 150, 80),
        PlatformBlock(200, 100, 150),
        PlatformBlock(420, 80, 100),
        PlatformBlock(580, 180, 100),
        PlatformBlock(700, 100, 80),
    ]

    coins = [
        Coin(290, 490),
        Coin(460, 450),
        Coin(620, 410),
        Coin(750, 350),
        Coin(550, 270),
        Coin(350, 320),
        Coin(150, 250),
        Coin(90, 120),
        Coin(275, 70),
        Coin(470, 50),
        Coin(630, 150),
        Coin(740, 70),
        Coin(100, 520),
        Coin(350, 450),
        Coin(500, 380),
        Coin(650, 300),
        Coin(300, 250),
        Coin(550, 230),
        Coin(700, 280),
        Coin(750, 520),
    ]

    enemies = [
        Enemy(500, 280, 60),
        Enemy(300, 330, 60),
        Enemy(100, 260, 60),
        Enemy(200, 80, 100),
        Enemy(580, 160, 60),
        Enemy(700, 80, 50),
    ]

    gate = Gate(720, 40)

    return {
        "platforms": platforms,
        "coins": coins,
        "enemies": enemies,
        "gate": gate,
        "player_start": (50, 500),
    }


def get_level(level_number):
    if level_number == 1:
        return create_level_1()
    elif level_number == 2:
        return create_level_2()
    elif level_number == 3:
        return create_level_3()
    else:
        return None
