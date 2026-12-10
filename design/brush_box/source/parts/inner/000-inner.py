s=part('case')
offset=param('installation_x',0.0)
width=param('tray_size',90.5)
height=param('tray_height',117.0)
wall=param('tray_wall',1.75)
floor=param('tray_floor',2.0)
divider=param('divider_thickness',1.5)
pin_r=param('pin_bore_radius',2.5)
body=extrude(RectangleRounded(width,width,10),height)
body-=Pos(0,0,floor)*extrude(RectangleRounded(width-2*wall,width-2*wall,10-wall),height)
body=fillet(body.edges().filter_by_position(Axis.Z,height,height),0.5)
cross=Pos(0,0,(height+floor)/2)*Box(width-2*wall,divider,height-floor)
cross+=Pos(0,0,(height+floor)/2)*Box(divider,width-2*wall,height-floor)
cross=fillet(cross.edges().filter_by_position(Axis.Z,height,height),0.45)
body+=cross
for side in [-1,1]:
    x=37.5 if side==1 else -39.5
    lug=Pos(x,5,112)*extrude(Plane.YZ*Circle(5),2,dir=(1,0,0))
    lug+=Pos(side*38.5,5,108)*Box(2,10,8)
    ledge=Pos(side*40.6,5,105.5)*Box(6.3,10,2)
    gusset=Pos(37.5 if side==1 else -43.6,5,0)*extrude(Plane.YZ*Polygon((-5,106.5),(5,106.5),(5,104.5),(-5,104.5),align=None),6.1,dir=(1,0,0))
    body+=lug+ledge+gusset
    body-=Pos(side*41.5,5,112)*Rot(0,90,0)*Cylinder(pin_r,10)
for side in [-1,1]:
    body-=Pos(side*41.5,5,112.5)*Box(4,12,11)
body+=Pos(-10,-46.15,112)*Rot(90,0,0)*Cylinder(2.5,2.2)
body=Pos(offset,0,s.bz-112)*body
body.color=srgb(part('case').product_colour)
publish('inner',body,'四格升降内盒',material='pla',process='fdm',print_up='+z')