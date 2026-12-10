c=part('case')
s=part('slider')
offset=param('installation_x',0.0)
length=param('pin_length',6.5)
diameter=param('pin_diameter',4.8)
edge=param('end_round',0.15)
stock=Pos(length/2,0,0)*Rot(0,90,0)*Cylinder(diameter/2,length)
stock=fillet(stock.edges().filter_by(GeomType.CIRCLE),edge)
assert len(stock.solids())==1
body=Pos(s.button_x+offset,-46.55-c.growth,179.25)*Rot(0,0,-90)*stock
body.color=srgb(part('case').product_colour)
publish('lock_pin',body,'按钮连接销6.5mm',material='pla',process='fdm',print_up='-y')