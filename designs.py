"""Floor design library for the MFIL Design Studio. Designs are illustrative visualisations (procedurally generated)."""
W='Wood'; S='Stone & marble'; C='Concrete & terrazzo'; G='Patterns & tiles'; K='Commercial & sports'; T='Textile looks'; O='Solid colours'
def d(i,n,c,m,pat='plank',w=.19,l=1.22,g=.0015,gc=.55,ms=1.2,v=.10,gl=.35): return dict(id=i,n=n,c=c,m=m if isinstance(m,list) else [m],p=pat,w=w,l=l,g=g,gc=gc,ms=ms,v=v,gl=gl)
DESIGNS=[
 d('oak-natural','Natural Oak',W,'oak_natural'), d('oak-light','Nordic Light Oak',W,'oak_light'), d('oak-white','Whitewashed Oak',W,'oak_white',v=.06),
 d('oak-honey','Honey Oak',W,'oak_honey'), d('oak-smoked','Smoked Oak',W,'oak_smoked'), d('walnut','Classic Walnut',W,'walnut'),
 d('walnut-dark','Espresso Walnut',W,'walnut_dark'), d('teak','Golden Teak',W,'teak'), d('maple','Canadian Maple',W,'maple',v=.06),
 d('cherry','Royal Cherry',W,'cherry'), d('ash-grey','Ash Grey',W,'ash_grey'), d('weathered','Weathered Barnwood',W,'weathered_grey',v=.14),
 d('pine','Rustic Pine',W,'rustic_pine',v=.14), d('ebony','Ebony',W,'ebony'), d('mahogany','Mahogany',W,'mahogany'), d('driftwood','Coastal Driftwood',W,'driftwood'),
 d('wide-oak','Wide Plank Oak',W,'oak_natural',w=.26,l=1.85), d('wide-drift','Wide Plank Driftwood',W,'driftwood',w=.26,l=1.85),
 d('hb-oak','Herringbone Oak',W,'oak_natural','herring',w=.09,l=.45), d('hb-walnut','Herringbone Walnut',W,'walnut','herring',w=.09,l=.45),
 d('hb-white','Herringbone White Oak',W,'oak_white','herring',w=.09,l=.45,v=.06), d('hb-smoked','Herringbone Smoked Oak',W,'oak_smoked','herring',w=.09,l=.45),
 d('ch-oak','Chevron Oak',W,'oak_light','chevron',w=.12,l=.6), d('ch-grey','Chevron Grey',W,'ash_grey','chevron',w=.12,l=.6),
 d('bw-teak','Basket-weave Teak',W,'teak','basket',w=.48), d('bw-oak','Basket-weave Oak',W,'oak_honey','basket',w=.48),
 d('carrara','Carrara Marble',S,'carrara','tile',w=.6,l=.6,g=.002,gc=.25,v=.04,gl=.7), d('carrara-xl','Carrara Large Slab',S,'carrara','tile',w=1.2,l=.6,g=.0015,gc=.2,v=.03,gl=.75),
 d('calacatta','Calacatta Gold',S,'calacatta','tile',w=.8,l=.8,g=.002,gc=.2,v=.03,gl=.75), d('nero','Nero Marquina',S,'nero','tile',w=.6,l=.6,g=.002,gc=.3,v=.04,gl=.8),
 d('emperador','Emperador Brown',S,'emperador','tile',w=.6,l=.6,g=.002,gc=.3,v=.05,gl=.7), d('travertine','Travertine',S,'travertine','tile',w=.6,l=.4,g=.003,gc=.3,v=.06,gl=.3),
 d('slate','Slate',S,'slate','tile',w=.6,l=.6,g=.004,gc=.5,v=.10,gl=.25), d('granite','Granite',S,'granite','tile',w=.6,l=.6,g=.002,gc=.3,v=.04,gl=.6),
 d('concrete','Polished Concrete',C,'concrete','sheet',ms=3,gl=.45), d('concrete-dark','Industrial Concrete',C,'concrete_dark','tile',w=1,l=1,g=.003,gc=.4,ms=3,v=.05,gl=.4),
 d('microcement','Microcement',C,'microcement','sheet',ms=3,gl=.3), d('terrazzo','Classic Terrazzo',C,'terrazzo','tile',w=.6,l=.6,g=.002,gc=.25,v=.03,gl=.55),
 d('terrazzo-dark','Nero Terrazzo',C,'terrazzo_dark','tile',w=.6,l=.6,g=.002,gc=.25,v=.03,gl=.55),
 d('checker-marble','Checkerboard Marble',G,['carrara','nero'],'checker',w=.4,l=.4,g=.002,gc=.2,v=.03,gl=.7), d('checker-classic','Classic Checker',G,['solid_white','solid_black'],'checker',w=.3,l=.3,g=.002,gc=.2,v=.02,gl=.5),
 d('hex-white','Hexagon Carrara',G,'carrara','hex',w=.2,g=.003,gc=.35,v=.05,gl=.6), d('hex-terrazzo','Hexagon Terrazzo',G,'terrazzo','hex',w=.25,g=.003,gc=.35,v=.04,gl=.5),
 d('tile-beige','Beige Tile 60×60',G,'travertine','tile',w=.6,l=.6,g=.003,gc=.35,v=.03,gl=.45,ms=2.4), d('tile-grey','Grey Tile 120×60',G,'concrete','tile',w=1.2,l=.6,g=.0025,gc=.35,v=.03,gl=.45),
 d('chips-blue','Homogeneous Blue',K,'chips_blue','sheet',ms=1,gl=.45), d('chips-green','Homogeneous Green',K,'chips_green','sheet',ms=1,gl=.45),
 d('chips-grey','Homogeneous Grey',K,'chips_grey','sheet',ms=1,gl=.45), d('gym','Gym Speckle',K,'gym_speckle','sheet',ms=1,gl=.15),
 d('sports-blue','Sports Blue',K,'sports_blue','sheet',ms=1.5,gl=.35), d('court-maple','Court Maple',K,'maple','plank',w=.06,l=1.8,gc=.35,v=.08,gl=.55),
 d('carpet-grey','Carpet Tile Grey',T,'carpet_grey','tile',w=.5,l=.5,g=.001,gc=.25,ms=1,v=.05,gl=0), d('carpet-navy','Carpet Tile Navy',T,'carpet_navy','tile',w=.5,l=.5,g=.001,gc=.25,ms=1,v=.05,gl=0),
 d('sisal','Sisal Weave',T,'sisal','sheet',ms=1,gl=0),
 d('solid-ivory','Ivory',O,'solid_ivory','sheet',ms=2,gl=.4), d('solid-sky','Sky',O,'solid_sky','sheet',ms=2,gl=.4), d('solid-sage','Sage',O,'solid_sage','sheet',ms=2,gl=.4),
 d('solid-terracotta','Terracotta',O,'solid_terracotta','sheet',ms=2,gl=.4), d('solid-charcoal','Charcoal',O,'solid_charcoal','sheet',ms=2,gl=.4)]
WALLS=[('Original',None),('Linen White','#F1EDE4'),('Warm White','#EAE2D3'),('Greige','#CBC2B3'),('Soft Grey','#D2D3D0'),('Dove Grey','#B4B6B2'),('Slate','#6E7479'),
 ('Charcoal','#45494D'),('Midnight Navy','#2D3B55'),('Sky Blue','#A8C6DA'),('Duck Egg','#B5CFC9'),('Sage','#A5B497'),('Olive','#7A7D56'),('Forest','#3D5444'),
 ('Teal','#3A7B7D'),('Mustard','#D4A548'),('Terracotta','#BE6E4E'),('Blush','#E2C1B7'),('Lavender','#C6BEDA'),('Mocha','#8A6E5C')]
