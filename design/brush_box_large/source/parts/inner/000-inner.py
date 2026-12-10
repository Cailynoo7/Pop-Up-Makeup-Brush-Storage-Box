s=part('case')
offset=param('installation_x',0.0)
clearance=param('tray_total_clearance',1.0)
width=s.width-2*s.wall-clearance
height=param('tray_height',117.0)
wall=param('tray_wall',2.4)
floor=param('tray_floor',3.0)
divider=param('divider_thickness',2.4)
pin_r=param('pin_bore_radius',2.5)
g=s.growth
body=extrude(RectangleRounded(width,width,10),height)
body-=Pos(0,0,floor)*extrude(RectangleRounded(width-2*wall,width-2*wall,10-wall),height)
body=fillet(body.edges().filter_by_position(Axis.Z,height,height),0.5)
cell_width=(width-2*wall-2*divider)/3
pitch=cell_width+divider
bars=[]
for location in [-pitch/2,pitch/2]:
    bars.append(Pos(location,0,(height+floor)/2)*Box(divider,width-2*wall,height-floor))
    bars.append(Pos(0,location,(height+floor)/2)*Box(width-2*wall,divider,height-floor))
grid=bars[0].fuse(*bars[1:])
grid=fillet(grid.edges().filter_by_position(Axis.Z,height,height),0.45)
body=body.fuse(grid)
for side in [-1,1]:
    x=37.5+g if side==1 else -39.5-g
    lug=Pos(x,s.by,112)*extrude(Plane.YZ*Circle(5),2,dir=(1,0,0))
    lug+=Pos(side*(38.5+g),s.by,108)*Box(2,10,8)
    ledge=Pos(side*(40.6+g),s.by,105.5)*Box(6.3,10,2)
    gusset=Pos(0,s.by-5,0)*extrude(Plane.XZ*Polygon((side*(37.5+g),104.5),(side*(43.6+g),104.5),(side*(43.6+g),98.4),align=None),10,dir=(0,1,0))
    body+=lug+ledge+gusset
    body-=Pos(side*(41.5+g),s.by,112)*Rot(0,90,0)*Cylinder(pin_r,10)
for side in [-1,1]:
    body-=Pos(side*(41.5+g),s.by+7,112.5)*Box(4,26,11)
body+=Pos(-10,-46.15-g,112)*Rot(90,0,0)*Cylinder(2.5,2.2)
body=Pos(offset,0,s.bz-112)*body
assert len(body.solids())==1
body.color=srgb(part('case').product_colour)
publish('inner',body,'大号九宫格升降内盒',material='pla',process='fdm',print_up='+z')