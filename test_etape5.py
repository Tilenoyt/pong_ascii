from models import Vec2, Paddle, Ball, World
from render import render

def main():
     w = World(
         width=12, height=6,
         left=Paddle(x=1, y=2, height=2),
         right=Paddle(x=10, y=1, height=3),
         ball=Ball(pos=Vec2(5,3), vel=Vec2(1,0))
     )
     s = render(w)
     lines = s.splitlines()
     assert len(lines) == 6
     assert all(len(line) == 12 for line in lines)

     # murs
     assert set(lines[0]) <= set("-| O#")
     assert lines[0].count("-") >= 8
     assert lines[0][0] == "|" and lines[0][-1] == "|"

     # balle
     #assert "O" in s

     # raquettes
     #assert "#" in s

     print("OK étape 5")
     print(render(w))

if __name__ == "__main__":
     main()