import math
angle=param('opening_angle',89.0749606106506)
width=param('outer_size',203.0)
height=param('body_height',192.5)
wall=param('wall',5.0)
floor=param('floor',4.5)
corner=param('corner_radius',10.0)
pin_r=param('pin_bore_radius',2.5)
growth=(width-101.5)/2
hy=56.75+growth
by=5.0+growth
hz=height
rod_length=80.25661966467315
t=math.radians(angle)
ay=hy-51.75*math.cos(t)+5*math.sin(t)
az=hz+51.75*math.sin(t)+5*math.cos(t)
bz=az-math.sqrt(rod_length**2-(ay-by)**2)
rod_angle=-math.degrees(math.atan2(ay-by,az-bz))
body=extrude(RectangleRounded(width,width,corner),height)
body=fillet(body.edges().filter_by_position(Axis.Z,0,0),4.99)
body=body.cut(Pos(0,0,floor)*extrude(RectangleRounded(width-2*wall,width-2*wall,corner-wall),height))
body=fillet(body.edges().filter_by_position(Axis.Z,height,height),0.5)
for side in [-1,1]:
    x=-27.75-growth if side==-1 else 17.75+growth
    ear=Pos(x,hy,hz)*extrude(Plane.YZ*Circle(5),10,dir=(1,0,0))
    web=Pos(x,growth,0)*extrude(Plane.YZ*Polygon((50.5,hz-13.3),(60.2855,hz-3.5355),(56.75,hz),(50.5,hz),align=None),10,dir=(1,0,0))
    body=body.fuse(ear,web)
    body=body.cut(Pos(x+5,hy,hz)*Rot(0,90,0)*Cylinder(pin_r,10.2))
channel=Pos(0,-46-growth,179.25)*Box(32,4,10.5)
guide=Pos(-10,-46-growth,153)*Box(6,4,79)
body=body.cut(channel.fuse(guide))
body=body.cut(Pos(-5,-49.5-growth,179.25)*extrude(Plane.XZ*SlotOverall(16,6),4,dir=(0,1,0),both=True))
for side in [-1,1]:
    body=body.fuse(Pos(side*(47+growth),by,193.95)*Box(2.5,10,3.1))
assert len(body.solids())==1
product_colour=param('product_colour','#c5ddeb')
body.color=srgb(product_colour)
publish('case',body,'大号光面外盒',material='pla',process='fdm',print_up='+z')