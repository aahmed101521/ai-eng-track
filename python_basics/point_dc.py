from dataclasses import dataclass

@dataclass
class Point:
    x: float
    y: float
    
    def distance_to(self, other_point):
        dx2 = (self.x - other_point.x)**2
        dy2 = (self.y - other_point.y)**2
        return (dx2 + dy2)**(1/2)
    
    def __repr__(self):
        return f"Point({self.x}, {self.y})"
    
p1 = Point(0, 0)
p2 = Point(3, 4)
print(p1, p2)
print(p1.distance_to(p2))