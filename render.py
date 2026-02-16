from models import Vec2, Paddle, Ball, World

def render(world : World) -> str:
    val = "|" + (world.width-2)*"-" + "|" + chr(13) + chr(10)
    for i in range(world.height-2):
        val += "|" + (world.width-2)*" " + "|" + chr(13) + chr(10)
    val += "|" + (world.width-2)*"-" + "|" + chr(13) + chr(10)
    return val