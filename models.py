class Vec2 :

    def __init__(self, x : int, y : int):
        self.x = x
        self.y = y

    def copy(self):
        new = Vec2(self.x, self.y)
        return new
    
    def add(self, valeur):
        self.x += valeur.x
        self.y += valeur.y
        return self.x, self.y
    

class Paddle :

    def __init__(self, x : int, y : int, height : int):
        self.x = x
        self.y = y
        self.height = height

    def move(self, dy, min_y, max_y):
        if dy < 0:
            for i in range(-dy):
                if self.y == min_y:
                    return self.y
                else:
                    self.y = self.y - 1
        
        elif dy > 0:
            max_y = max_y - (self.height-1)
            for i in range(dy):
                if self.y == max_y:
                    return self.y
                else:
                    self.y += 1

    def cells(self):
        tab = []
        for i in range(self.height):
            tab.append((self.x, self.y))
            self.y += 1
        return tab
    

class Ball :

    def __init__(self, pos : Vec2, vel : Vec2):
        self.pos = pos
        self.vel = vel

    def step(self):
        self.pos.add(self.vel)
        return self.pos
    
    def reset(self, x, y, vx, vy):
        self.pos.x = x
        self.pos.y = y
        self.vel.x = vx
        self.vel.y = vy


class World :

    def __init__(self, width, height, left : Paddle, right : Paddle, ball : Ball):
        self.width = width
        self.height = height
        self.left = left
        self.right = right
        self.ball = ball
        self.score_left = 0
        self.score_right = 0

    def inside_y(self, y):
        if y >= 0 and y < self.height:
            return True
        else:
            return False
        
    def point_scored(self):
        if self.ball.pos.x < 0:
            self.score_right += 1
            return "RIGHT"
        elif self.ball.pos.x >= self.width:
            self.score_left += 1
            return "LEFT"
        else:
            return None