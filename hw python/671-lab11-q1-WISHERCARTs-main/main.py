import math


x1 = input()
y1 = input()
z1 = input()
x2 = input()
y2 = input()
z2 = input()

def cal_dist(x1=7.0,y1=4.0,z1=3.0,x2=17.0,y2=6.0,z2=2.0):
    dist = math.sqrt(math.pow(x1-x2,2)+math.pow(y1-y2,2)+math.pow(z1-z2,2))
    
    return round(dist,2)

if 'q' in [x1,y1,z1]:
    x1=7.0
    y1=4.0
    z1=3.0
if 'q' in [x2,y2,z2]:
    x2=17.0
    y2=6.0
    z2=2.0

print((cal_dist(x1=float(x1),y1=float(y1),z1=float(z1),x2=float(x2),y2=float(y2),z2=(float(z2)))))
