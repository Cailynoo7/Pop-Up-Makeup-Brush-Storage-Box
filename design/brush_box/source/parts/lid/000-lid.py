s=part('case')
offset=param('installation_x',0.0)
width=param('outer_size',101.5)
height=param('lid_height',35.0)
cavity=param('inner_cavity',87.0)
floor=param('lid_floor',5.0)
pin_r=param('pin_bore_radius',2.5)
stock=extrude(RectangleRounded(width,width,10),height)
stock-=Pos(0,0,floor)*extrude(RectangleRounded(cavity,cavity,10),height)
for x in [-37.75,27.75]:
    ear=Pos(x,56.75,35.25)*extrude(Plane.YZ*Circle(5),10,dir=(1,0,0))
    ear+=Pos(x,0,0)*extrude(Plane.YZ*Polygon((50.5,22.1),(60.2855,31.7145),(56.75,35.25),(50.5,35.25),align=None),10,dir=(1,0,0))
    stock+=ear
    stock-=Pos(x+5,56.75,35.25)*Rot(0,90,0)*Cylinder(pin_r,10.2)
for side in [-1,1]:
    x=35.5 if side==1 else -39.5
    lug=Pos(x,5,30.25)*extrude(Plane.YZ*Circle(5),4,dir=(1,0,0))
    lug+=Pos(side*37.5,5,25.25)*Box(4,10,10)
    ledge=Pos(side*39.6,5,22.25)*Box(8.3,10,4)
    stock+=lug+ledge
    stock-=Pos(side*39.5,5,30.25)*Rot(0,90,0)*Cylinder(pin_r,8.2)
    stock-=Pos(side*44.5,5,30)*Rot(0,90,0)*Cylinder(2.75,2.01)
for side in [-1,1]:
    stock-=Pos(side*47,5,34)*Box(3.1,10.6,4)
flutes=[]
flute=Pos(0,-width/2,height/2)*Cylinder(s.flute_radius,height)
flute=fillet(flute.edges().filter_by(GeomType.CIRCLE),s.flute_end_round)
for face in range(4):
    for i in range(s.flute_count):
        x=(i-(s.flute_count-1)/2)*s.flute_pitch
        rib=Rot(0,0,face*90)*Pos(x,0,0)*flute
        if face==2:
            rib=rib.cut(Pos(0,56.75,35.25)*Rot(0,90,0)*Cylinder(5.35,width))
        flutes.append(rib)
corner_centre=width/2-s.corner
for turn in range(4):
    for i in range(s.corner_column_count):
        theta=__import__('math').radians(-90+90*i/(s.corner_column_count-1))
        cx=corner_centre+s.corner*__import__('math').cos(theta)
        cy=-corner_centre+s.corner*__import__('math').sin(theta)
        rib=Rot(0,0,turn*90)*Pos(cx,cy+width/2,0)*flute
        rib=rib.cut(Pos(0,56.75,35.25)*Rot(0,90,0)*Cylinder(5.35,width))
        flutes.append(rib)
stock=stock.fuse(*flutes)
for side in [-1,1]:
    stock=stock.cut(Pos(side*47,5,34)*Box(3.1,10.6,4))
assert stock.is_valid and len(stock.solids())==1
closed=Pos(0,0,227.75)*Rot(0,180,0)*stock
body=Pos(offset,s.hy,s.hz)*Rot(-s.angle,0,0)*Pos(0,-s.hy,-s.hz)*closed
body.color=srgb(part('case').product_colour)
publish('lid',body,'v10 半圆柱条纹翻盖',material='pla',process='fdm',print_up=(0,-__import__('math').sin(s.t),-__import__('math').cos(s.t)))
