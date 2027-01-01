class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def distance_to(self, other_point: "Point") -> float:
        dx2 = (self.x - other_point.x)**2
        dy2 = (self.y - other_point.y)**2
        return ((dx2 + dy2)**(1/2))
    
    def __repr__(self):
        return f"Point({self.x}, {self.y})"

p1 = Point(0, 0)
p2 = Point(3, 4)
print(p1, p2)
print(p1.distance_to(p2))

p3 = Point(3, 4)
print(p2 == p3)