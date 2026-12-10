button_x=param('button_x',-10.0)
width=param('slider_width',20.0)
height=param('slider_height',10.0)
thickness=param('slider_thickness',2.2)
floor=param('bore_floor',0.5)
bore=param('bore_diameter',5.0)
edge=param('edge_radius',0.2)
stock=Pos(5,0,thickness/2)*Box(width,height,thickness)
stock=fillet(stock.edges(),edge)
stock-=Pos(0,0,(floor+thickness+1)/2)*Cylinder(bore/2,thickness+1-floor)
assert len(stock.solids())==1
body=Pos(button_x,-45.8,179.25)*Rot(90,0,0)*stock
body.color=srgb(part('case').product_colour)
publish('slider',body,'锁止滑块',material='pla',process='fdm',print_up='-y')