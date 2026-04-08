r = float(input("Enter ur radius:"))



class circle:

    

    def __init__(self,r):
        self.r = r
        self.perimeter = 2*3.14*r
        self.area = 3.14*r**2

c = circle(r)

peri = c.perimeter
a = c.area


print("Perimeter:",peri)
print("Area:",a)

        
        