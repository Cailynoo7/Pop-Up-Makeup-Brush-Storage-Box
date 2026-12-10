s=part('case')
offset=param('installation_x',0.0)
width=param('link_width',10.0)
thickness=param('link_thickness',3.5)
bore=param('bore_diameter',6.0)
edge=param('edge_radius',0.25)
length=s.rod_length
profile=Plane.YZ*(Pos(0,length/2)*SlotCenterToCenter(length,width,rotation=90))
stock=extrude(profile,thickness/2,both=True)
stock-=Pos(0,0,0)*Rot(0,90,0)*Cylinder(bore/2,thickness+2)
stock-=Pos(0,0,length)*Rot(0,90,0)*Cylinder(bore/2,thickness+2)
stock=fillet(stock.edges().filter_by(Axis.X,reverse=True),edge)
assert len(stock.solids())==1
body=Pos(-1*(41.75+s.growth)+offset,s.by,s.bz)*Rot(s.rod_angle,0,0)*stock
body.color=srgb(part('case').product_colour)
publish('rod_l',body,'左连杆',material='pla',process='fdm',print_up='-x')