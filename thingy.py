from ursina import *
import random

app = Ursina()

ground = Entity(
    model='plane',
    scale=30,
    texture='white_cube',
    texture_scale=(30,30),
    color=color.dark_gray,
    collider='box'
)

EditorCamera()

player = Entity(
    model = 'cube',
    color = color.orange,
    scale = (1,1,1),
    position = (0, 0.5, 0),
    collider = 'box'
)

vy = 0
gravity = -20
on_ground = True

def input(key):
    global vy, on_ground
    if key == 'space' and on_ground:
        vy =8
        on_ground = False
    if key == 'escape':
        application.quit()

def update():

    global vy, on_ground

    speed = 6
    player.z += held_keys['w'] * speed * time.dt
    player.z -= held_keys['s'] * speed * time.dt
    player.x -= held_keys['a'] * speed * time.dt
    player.x += held_keys['d'] * speed * time.dt

    player.x = max(-14.5, min(14.5, player.x))
    player.z = max(-14.5, min(14.5, player.z))



    player.y += vy * time.dt
    if player.y > 0.5:
        vy += gravity * time.dt
    else:
        player.y = 0.5
        vy = 0
        on_ground = True

def make_target(pos):
    target = Entity(
        model = 'cube',
        color = color.green,
        texture = 'white_cube',
        scale = 1.5,
        position = pos,
        collider = 'box'
    )
    target.on_click = lambda: setattr(target, 'color', color.random_color())
    return target

target = [
    make_target((-4,0.75,5)),
    make_target((0,0.75,7)),
    make_target((4,0.75,5))
]

app.run()