s=part('case')
offset=param('installation_x',0.0)
length=param('pin_length',7.75)
diameter=param('pin_diameter',4.8)
flat=param('axis_to_flat',1.9)
edge=param('end_round',0.15)
r=diameter/2
stock=Pos(length/2,0,0)*Rot(0,90,0)*Cylinder(r,length)
stock=stock.intersect(Pos(length/2,0,(r-flat)/2)*Box(length+2,diameter+2,r+flat))
end_edges=stock.edges().filter_by_position(Axis.X,0,0)+stock.edges().filter_by_position(Axis.X,length,length)
stock=fillet(end_edges,edge)
assert len(stock.solids())==1
body=Pos(-1*(37.5+s.growth)+offset,s.by,s.bz)*Rot(0,0,180)*stock
body.color=srgb(part('case').product_colour)
publish('lower_l',body,'左内盒销7.75mm',material='pla',process='fdm',print_up='+z')
