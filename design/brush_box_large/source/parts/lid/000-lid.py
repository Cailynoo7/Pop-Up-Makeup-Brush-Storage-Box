s=part('case')
offset=param('installation_x',0.0)
width=s.width
height=param('lid_height',35.0)
wall=param('lid_wall',7.25)
cavity=width-2*wall
floor=param('lid_floor',5.0)
pin_r=param('pin_bore_radius',2.5)
g=s.growth
stock=extrude(RectangleRounded(width,width,10),height)
stock=fillet(stock.edges().filter_by_position(Axis.Z,0,0),4.99)
stock-=Pos(0,0,floor)*extrude(RectangleRounded(cavity,cavity,10),height)
stock=fillet(stock.edges().filter_by_position(Axis.Z,height,height),0.5)
for side in [-1,1]:
    x=-37.75-g if side==-1 else 27.75+g
    ear=Pos(x,s.hy,35.25)*extrude(Plane.YZ*Circle(5),10,dir=(1,0,0))
    ear+=Pos(x,g,0)*extrude(Plane.YZ*Polygon((50.5,22.1),(60.2855,31.7145),(56.75,35.25),(50.5,35.25),align=None),10,dir=(1,0,0))
    stock+=ear
    stock-=Pos(x+5,s.hy,35.25)*Rot(0,90,0)*Cylinder(pin_r,10.2)
for side in [-1,1]:
    x=35.5+g if side==1 else -39.5-g
    lug=Pos(x,s.by,30.25)*extrude(Plane.YZ*Circle(5),4,dir=(1,0,0))
    lug+=Pos(side*(37.5+g),s.by,25.25)*Box(4,10,10)
    ledge=Pos(side*(39.6+g),s.by,22.25)*Box(8.3,10,4)
    stock+=lug+ledge
    stock-=Pos(side*(39.5+g),s.by,30.25)*Rot(0,90,0)*Cylinder(pin_r,8.2)
    stock-=Pos(side*(44.5+g),s.by,30)*Rot(0,90,0)*Cylinder(2.75,2.01)
for side in [-1,1]:
    stock-=Pos(side*(47+g),s.by,34)*Box(3.1,10.6,4)
closed=Pos(0,0,227.75)*Rot(0,180,0)*stock
body=Pos(offset,s.hy,s.hz)*Rot(-s.angle,0,0)*Pos(0,-s.hy,-s.hz)*closed
assert len(body.solids())==1
body.color=srgb(part('case').product_colour)
publish('lid',body,'大号光面翻盖',material='pla',process='fdm',print_up=(0,-__import__('math').sin(s.t),-__import__('math').cos(s.t)))