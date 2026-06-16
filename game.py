# pyright: reportUndefinedVariable=false

import pgzrun
import random
import math

WIDTH = 800
HEIGHT = 500

ship_x = WIDTH // 2
ship_y = HEIGHT - 60

score = 0
high_score = 0
lives = 3
level = 1
time_left = 60

game_over = False
paused = False

meteors = []
bonus = {
    "x": random.randint(30, WIDTH - 30),
    "y": random.randint(-800, -200),
    "speed": 4,
    "active": True
}

stars = []

for i in range(80):
    stars.append((random.randint(0, WIDTH), random.randint(0, HEIGHT)))

for i in range(7):
    meteors.append({
        "x": random.randint(30, WIDTH - 30),
        "y": random.randint(-500, -50),
        "speed": random.randint(3, 7)
    })


def draw():
    screen.clear()
    screen.fill((10, 10, 35))

    for star in stars:
        screen.draw.filled_circle(star, 1, "white")

    screen.draw.text(
        "METEOR KACIS",
        center=(WIDTH / 2, 35),
        fontsize=45,
        color="cyan"
    )

    screen.draw.text(f"Skor: {score}", topleft=(20, 20), fontsize=30, color="white")
    screen.draw.text(f"Can: {lives}", topleft=(20, 55), fontsize=30, color="red")
    screen.draw.text(f"Level: {level}", topright=(WIDTH - 20, 20), fontsize=30, color="yellow")
    screen.draw.text(f"Sure: {time_left}", topright=(WIDTH - 20, 55), fontsize=30, color="white")
    screen.draw.text(f"Rekor: {high_score}", center=(WIDTH / 2, 80), fontsize=25, color="orange")

    # Uzay gemisi
    screen.draw.filled_circle((ship_x, ship_y), 20, "lime")
    screen.draw.filled_rect(Rect((ship_x - 15, ship_y + 10), (30, 20)), "green")

    # Meteorlar
    for meteor in meteors:
        screen.draw.filled_circle((meteor["x"], meteor["y"]), 20, "orange")
        screen.draw.circle((meteor["x"], meteor["y"]), 20, "red")

    # Bonus nesne
    if bonus["active"]:
        screen.draw.filled_circle((bonus["x"], bonus["y"]), 15, "deepskyblue")
        screen.draw.text("+5", center=(bonus["x"], bonus["y"]), fontsize=20, color="white")

    if paused and not game_over:
        screen.draw.text(
            "OYUN DURAKLATILDI",
            center=(WIDTH / 2, HEIGHT / 2),
            fontsize=55,
            color="yellow"
        )

    if game_over:
        screen.draw.text(
            "OYUN BITTI!",
            center=(WIDTH / 2, HEIGHT / 2 - 40),
            fontsize=70,
            color="red"
        )

        screen.draw.text(
            "Tekrar baslamak icin R tusuna bas",
            center=(WIDTH / 2, HEIGHT / 2 + 25),
            fontsize=30,
            color="yellow"
        )


def update():
    global ship_x, score, game_over, lives, level, high_score, time_left, paused

    if keyboard.p:
        paused = True

    if keyboard.o:
        paused = False

    if paused:
        return

    if game_over:
        if keyboard.r:
            restart_game()
        return

    if keyboard.left and ship_x > 25:
        ship_x -= 6

    if keyboard.right and ship_x < WIDTH - 25:
        ship_x += 6

    # Level sistemi
    level = score // 10 + 1

    for meteor in meteors:
        meteor["y"] += meteor["speed"] + level * 0.4

        if meteor["y"] > HEIGHT + 20:
            meteor["y"] = random.randint(-300, -50)
            meteor["x"] = random.randint(30, WIDTH - 30)
            meteor["speed"] = random.randint(3, 8)
            score += 1

        distance = math.sqrt(
            (ship_x - meteor["x"]) ** 2 +
            (ship_y - meteor["y"]) ** 2
        )

        if distance < 35:
            lives -= 1
            meteor["y"] = random.randint(-400, -50)
            meteor["x"] = random.randint(30, WIDTH - 30)

            if lives <= 0:
                game_over = True
                if score > high_score:
                    high_score = score

    update_bonus()


def update_bonus():
    global score

    if bonus["active"]:
        bonus["y"] += bonus["speed"]

        if bonus["y"] > HEIGHT + 30:
            reset_bonus()

        distance = math.sqrt(
            (ship_x - bonus["x"]) ** 2 +
            (ship_y - bonus["y"]) ** 2
        )

        if distance < 35:
            score += 5
            reset_bonus()


def reset_bonus():
    bonus["x"] = random.randint(30, WIDTH - 30)
    bonus["y"] = random.randint(-900, -300)
    bonus["speed"] = random.randint(3, 6)
    bonus["active"] = True


def countdown():
    global time_left, game_over, high_score

    if not game_over and not paused:
        time_left -= 1

        if time_left <= 0:
            game_over = True
            if score > high_score:
                high_score = score


clock.schedule_interval(countdown, 1.0)


def restart_game():
    global score, game_over, ship_x, lives, level, time_left, paused

    score = 0
    lives = 3
    level = 1
    time_left = 60
    game_over = False
    paused = False
    ship_x = WIDTH // 2

    for meteor in meteors:
        meteor["x"] = random.randint(30, WIDTH - 30)
        meteor["y"] = random.randint(-500, -50)
        meteor["speed"] = random.randint(3, 7)

    reset_bonus()


pgzrun.go()