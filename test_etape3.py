from models import Vec2, Ball

def main():
     b = Ball(pos=Vec2(5, 5), vel=Vec2(1, -1))
     b.step()
     assert (b.pos.x, b.pos.y) == (6, 4)

     b.reset(x=10, y=3, vx=-2, vy=0)
     assert (b.pos.x, b.pos.y) == (10, 3)
     assert (b.vel.x, b.vel.y) == (-2, 0)

     print("OK étape 3")

if __name__ == "__main__":
     main()