class Point:
    '''class that represents a point on the coordinate plane'''
    object_counter = 0 # This is a class variable, shared among all instances of the class

    def __init__(self, xcoord=0, ycoord=0):
        '''initializes the point to the origin'''
        self.x = xcoord
        self.y = ycoord
        Point.object_counter += 1 
    
    def setx(self, xcoord):
        '''set x coordinate of point to xcoord'''
        self.x = xcoord

    def sety(self, ycoord):
        '''set y coordinate of point to ycoord'''
        self.y = ycoord

    def get(self):
        '''returns coordinates of the point as a tuple'''
        return (self.x, self.y)

    def move(self, dx, dy):
        '''moves the point coordinates by dx and dy'''
        self.x += dx
        self.y += dy
   
    def __add__(self, point):
        return Point(self.x+point.x, self.y+point.y)


    def __repr__(self):
        'canonical string representation Point(x, y)'
        return 'P({}, {})'.format(self.x, self.y)
    
    def __str__(self):
            'canonical string representation Point(x, y)'
            return 'Point({}, {})'.format(self.x, self.y)


p1 = Point(10, 20)
p2 = Point(3, 4)
print(p1.get())
print(p2.get())
print(p1)
print(p2)
print(p1 + p2)

#print(Point.object_counter)

