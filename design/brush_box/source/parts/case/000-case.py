import math
angle=param('opening_angle',89.0749606106506)
width=param('outer_size',101.5)
height=param('body_height',192.5)
wall=param('wall',5.0)
floor=param('floor',4.5)
corner=param('corner_radius',10.0)
pin_r=param('pin_bore_radius',2.5)
hy=56.75
by=5.0
hz=192.5
rod_length=80.25661966467315
t=math.radians(angle)
ay=hy-51.75*math.cos(t)+5*math.sin(t)
az=hz+51.75*math.sin(t)+5*math.cos(t)
bz=az-math.sqrt(rod_length**2-(ay-by)**2)
rod_angle=-math.degrees(math.atan2(ay-by,az-bz))
body=extrude(RectangleRounded(width,width,corner),height)
body=body.cut(Pos(0,0,floor)*extrude(RectangleRounded(width-2*wall,width-2*wall,corner-wall),height))
ear_l=Pos(-27.75,hy,hz)*extrude(Plane.YZ*Circle(5),10,dir=(1,0,0))
web_l=Pos(-27.75,0,0)*extrude(Plane.YZ*Polygon((50.5,179.2),(60.2855,188.9645),(56.75,192.5),(50.5,192.5),align=None),10,dir=(1,0,0))
body=body.fuse(ear_l,web_l)
body=body.cut(Pos(-22.75,hy,hz)*Rot(0,90,0)*Cylinder(pin_r,10.2))
ear_r=Pos(17.75,hy,hz)*extrude(Plane.YZ*Circle(5),10,dir=(1,0,0))
web_r=Pos(17.75,0,0)*extrude(Plane.YZ*Polygon((50.5,179.2),(60.2855,188.9645),(56.75,192.5),(50.5,192.5),align=None),10,dir=(1,0,0))
body=body.fuse(ear_r,web_r)
body=body.cut(Pos(22.75,hy,hz)*Rot(0,90,0)*Cylinder(pin_r,10.2))
channel=Pos(0,-46,179.25)*Box(32,4,10.5)
guide=Pos(-10,-46,153)*Box(6,4,79)
body=body.cut(channel.fuse(guide))
body=body.cut(Pos(-5,-49.5,179.25)*extrude(Plane.XZ*SlotOverall(16,6),4,dir=(0,1,0),both=True))
boss_l=Pos(-47,5,193.95)*Box(2.5,10,3.1)
boss_r=Pos(47,5,193.95)*Box(2.5,10,3.1)
body=body.fuse(boss_l,boss_r)
flute_radius=param('column_radius',3.0)
flute_pitch=param('column_pitch',5.98)
flute_end_round=param('flute_end_round',0.6)
button_extension=param('button_extension',3.0)
flute_count=int((width-2*corner)//flute_pitch)
flute=Pos(0,-width/2,height/2)*Cylinder(flute_radius,height)
flute=fillet(flute.edges().filter_by(GeomType.CIRCLE),flute_end_round)
flutes=[]
for face in range(4):
    for i in range(flute_count):
        x=(i-(flute_count-1)/2)*flute_pitch
        rib=Rot(0,0,face*90)*Pos(x,0,0)*flute
        if face==2:
            rib=rib.cut(Pos(0,hy,hz)*Rot(0,90,0)*Cylinder(5.35,width))
        flutes.append(rib)
corner_column_count=int(param('corner_column_count',4))
corner_centre=width/2-corner
for turn in range(4):
    for i in range(corner_column_count):
        theta=math.radians(-90+90*i/(corner_column_count-1))
        cx=corner_centre+corner*math.cos(theta)
        cy=-corner_centre+corner*math.sin(theta)
        rib=Rot(0,0,turn*90)*Pos(cx,cy+width/2,0)*flute
        rib=rib.cut(Pos(0,hy,hz)*Rot(0,90,0)*Cylinder(5.35,width))
        flutes.append(rib)
joined=body.fuse(*flutes)
body=joined.clean()
# Recut the complete capsule after fusing all surface ribs.
button_slot_length=param('button_slot_length',16.0)
button_slot_width=param('button_slot_width',6.0)
button_cut_depth=param('button_cut_depth',12.0)
button_slot=Pos(-5,-width/2,179.25)*extrude(Plane.XZ*SlotOverall(button_slot_length,button_slot_width),button_cut_depth,both=True)
body=body.cut(button_slot)
body=body.cut(channel.fuse(guide))
assert body.is_valid
assert len(body.solids())==1
assert body.volume>200000
product_colour=param('product_colour','#edcbd3')
body.color=srgb(product_colour)
publish('case',body,'v10 小号半圆柱条纹外盒',material='pla',process='fdm',print_up='+z')
