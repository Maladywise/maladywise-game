from _base import svg, PAL as P
W,H=700,450
def st(f=None,s=None,w=2.2):
    o=['fill="%s"'%(f if f else "none")]
    if s: o.append('stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"'%(s,w))
    return " ".join(o)

def fingertip(cx, cy, flip, clubbed):
    """Side profile of a distal finger, nail uppermost. flip=-1 draws it upside down."""
    f=flip
    def Y(v): return cy + f*v
    g=[]
    if clubbed:
        # bulbous pulp, nail curved over, fold angle flattened past 180
        body=("M%d %d C%d %d %d %d %d %d C%d %d %d %d %d %d C%d %d %d %d %d %d Z"%(
            cx-150, Y(-34),            # back of finger, top
            cx-40, Y(-40), cx+40, Y(-46), cx+96, Y(-26),   # nail ridge rising
            cx+138, Y(-8), cx+146, Y(34), cx+112, Y(52),   # bulbous tip curving round
            cx+54, Y(74), cx-60, Y(70), cx-150, Y(62)))    # underside back to the knuckle
        nail=("M%d %d C%d %d %d %d %d %d C%d %d %d %d %d %d Z"%(
            cx-54, Y(-36),
            cx-4, Y(-44), cx+56, Y(-44), cx+104, Y(-18),
            cx+62, Y(-26), cx+0, Y(-26), cx-54, Y(-20)))
    else:
        body=("M%d %d C%d %d %d %d %d %d C%d %d %d %d %d %d C%d %d %d %d %d %d Z"%(
            cx-150, Y(-26),
            cx-50, Y(-28), cx+30, Y(-28), cx+86, Y(-20),
            cx+128, Y(-12), cx+134, Y(34), cx+100, Y(52),
            cx+50, Y(72), cx-60, Y(68), cx-150, Y(62)))
        nail=("M%d %d C%d %d %d %d %d %d C%d %d %d %d %d %d Z"%(
            cx-54, Y(-26),
            cx-6, Y(-30), cx+46, Y(-28), cx+92, Y(-14),
            cx+50, Y(-18), cx-4, Y(-18), cx-54, Y(-12)))
    g.append('<path d="%s" %s/>'%(body, st(P["skin"],P["line"],2.6)))
    g.append('<path d="%s" %s/>'%(nail, st(P["nail"],P["line"],2)))
    # distal joint crease
    g.append('<path d="M%d %d C%d %d %d %d %d %d" %s/>'%(
        cx-104, Y(-18), cx-96, Y(10), cx-96, Y(34), cx-104, Y(58), st(None,P["skin2"],2)))
    return "".join(g)

b=[]
# Left: normal pair — nail folds meet, a small diamond gap between them
b.append(fingertip(190, 150, +1, False))   # upper finger, pointing right
b.append(fingertip(190, 300, -1, False))   # lower finger, mirrored, nails facing
# the window between the two nail folds
b.append('<path d="M250 225 L288 212 L326 225 L288 238 Z" %s/>'%st("#FFFFFF",P["line"],2.4))
# Right: clubbed pair — folds press together, no gap
b.append(fingertip(520, 150, +1, True))
b.append(fingertip(520, 300, -1, True))
b.append('<path d="M584 224 C606 222 626 224 642 228" %s/>'%st(None,P["red"],3.2))

open("nail-fold-window.svg","w").write(svg(W,H,"".join(b),
  "Two pairs of fingertips held nail to nail, one pair leaving a small diamond gap and the other with none"))
print("ok")
