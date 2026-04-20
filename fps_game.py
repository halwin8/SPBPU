from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random
import time

app = Ursina()

# ==== Игрок ====
player = FirstPersonController(model='cube', color=color.orange, origin_y=-.5, speed=5, jump_height=1)
player.cursor = True  # прицел

# ==== Пол ====
ground = Entity(model='plane', scale=(50, 1, 50), texture='white_cube', texture_scale=(50, 50), color=color.green, collider='box')

# ==== Счёт ====
score = 0
score_text = Text(text=f"Счёт: {score}", position=(-0.85, 0.45), scale=2)

# ==== Противники ====
enemies = []

def spawn_enemy():
    """Создаёт врага в случайной позиции вокруг игрока."""
    x = random.uniform(-20, 20)
    z = random.uniform(-20, 20)
    # Не спавним слишком близко
    if abs(x) < 5 and abs(z) < 5:
        x += 5
        z += 5
    enemy = Entity(model='cube', color=color.red, scale=(1, 2, 1), position=(x, 1, z), collider='box')
    enemies.append(enemy)

for _ in range(5):
    spawn_enemy()

# ==== Оружие ====
gun = Entity(model='cube', color=color.gray, scale=(0.2, 0.2, 1),
             position=(0.3, -0.2, 0.5), parent=camera)

shoot_cooldown = 0.2
last_shot = 0

# ==== Основной цикл ====
def update():
    global score, last_shot
    # Движение врагов
    for enemy in enemies:
        enemy.look_at(player.position)
        enemy.position += enemy.forward * time.dt * 1.2
        if distance(enemy.position, player.position) < 1:
            print("GAME OVER!")
            application.quit()

    # Стрельба
    if held_keys['left mouse'] and time.time() - last_shot > shoot_cooldown:
        hit_info = raycast(camera.world_position, camera.forward, distance=50, ignore=(player,))
        if hit_info.hit and hit_info.entity in enemies:
            enemies.remove(hit_info.entity)
            destroy(hit_info.entity)
            score += 1
            score_text.text = f"Счёт: {score}"
            spawn_enemy()
        last_shot = time.time()

# ==== Запуск ====
app.run()
