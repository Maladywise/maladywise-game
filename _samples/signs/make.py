# Original from-scratch SVG illustrations of clinical signs for Glimpsis (samples, 11 Dec 2026).
# No source images traced or referenced; geometry written by hand. Brand palette.
from _base import svg, PAL as P
W,H=700,450
def st(f=None,s=None,w=2.2,extra=""):
    o=[]
    o.append('fill="%s"'%(f if f else "none"))
    if s: o.append('stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"'%(s,w))
    if extra: o.append(extra)
    return " ".join(o)

ARROW = ('<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">'
         '<path d="M0 0L10 5L0 10z" fill="%s"/></marker></defs>')%P["line"]

# ---------------------------------------------------------------- 1. calf squeeze
def calf_squeeze():
    b=[ARROW]
    # prone leg, knee flexed 90, viewed from the side: thigh horizontal, shank vertical
    b.append('<path d="M70 150 C150 142 250 142 330 150 L336 196 C250 206 150 206 72 198 Z" %s/>'%st(P["skin"],P["line"]))
    # shank going down from knee
    b.append('<path d="M330 150 C392 158 430 196 436 258 L452 356 C456 392 440 406 410 404 L372 400 C350 396 342 380 344 356 L350 262 C352 214 340 186 318 176 Z" %s/>'%st(P["skin"],P["line"]))
    # calf bulge
    b.append('<path d="M344 196 C374 214 386 252 378 300 C372 336 358 356 346 364" %s/>'%st(None,P["skin2"],2))
    # foot: hangs in neutral / slight dorsiflexion (the abnormal response: no plantarflexion)
    b.append('<path d="M380 400 C382 428 392 440 420 442 L498 444 C516 444 520 428 506 420 L430 396 Z" %s/>'%st(P["skin"],P["line"]))
    # toes
    for i,(x,y) in enumerate([(500,428),(500,436)]):
        b.append('<path d="M%d %d l14 2" %s/>'%(x,y,st(None,P["line"],1.6)))
    # examiner hand squeezing the calf: thumb + four fingers wrapping
    b.append('<path d="M300 236 C318 216 356 212 390 226 C416 236 424 258 414 276 C404 294 376 300 350 294 C320 288 294 268 300 236 Z" %s/>'%st(P["skin2"],P["line"]))
    for i in range(4):
        y=240+i*15
        b.append('<path d="M392 %d C412 %d 424 %d 418 %d" %s/>'%(y,y-4,y+4,y+8,st(None,P["line"],1.5)))
    b.append('<path d="M306 268 C294 280 296 294 310 296" %s/>'%st(None,P["line"],1.6))
    # arrow: squeeze
    b.append('<path d="M250 258 L292 258" %s marker-end="url(#ar)"/>'%st(None,P["line"],2.6))
    # arrow showing the foot does NOT move (dashed arc with a cross)
    b.append('<path d="M470 410 C488 396 494 374 490 356" %s stroke-dasharray="6 6"/>'%st(None,P["grey"],2.4))
    b.append('<path d="M478 352 l16 16 M494 352 l-16 16" %s/>'%st(None,P["red"],2.8))
    return svg(W,H,"".join(b),"A hand squeezing the calf of a prone flexed knee while the foot stays still")

# ---------------------------------------------------------------- 2. thumb across palm
def thumb_sign():
    b=[]
    # closed fist, ulnar border facing viewer, thumb tip emerging past it
    b.append('<path d="M250 130 C330 118 410 134 440 176 C470 218 468 288 436 328 C402 370 320 384 264 366 C212 350 186 302 188 248 C190 192 206 148 250 130 Z" %s/>'%st(P["skin"],P["line"],2.4))
    # knuckle contours
    for i in range(4):
        y=176+i*42
        b.append('<path d="M300 %d C342 %d 384 %d 410 %d" %s/>'%(y,y-8,y-6,y+2,st(None,P["skin2"],2)))
    # wrist
    b.append('<path d="M196 318 C190 358 192 400 206 436 L300 436 C286 400 282 362 286 326 Z" %s/>'%st(P["skin"],P["line"],2.4))
    # the thumb tip projecting beyond the ulnar (little-finger) border
    b.append('<path d="M436 300 C470 294 508 300 530 314 C546 324 544 344 526 348 C498 354 458 346 436 332 Z" %s/>'%st(P["skin2"],P["line"],2.2))
    b.append('<path d="M510 316 C524 320 528 334 516 342" %s/>'%st(P["nail"],P["line"],1.6))
    # dotted line marking the border of the hand, so the projection is obvious
    b.append('<path d="M440 110 L440 410" %s stroke-dasharray="7 7"/>'%st(None,P["line"],2))
    return svg(W,H,"".join(b),"A clenched fist with the thumb tip projecting beyond the far border of the hand")

# ---------------------------------------------------------------- 3. flexed wrist posture
def obstetric_hand():
    b=[ARROW]
    # forearm with an inflated cuff above
    b.append('<path d="M90 206 C150 196 220 196 268 206 L272 290 C220 300 150 300 92 290 Z" %s/>'%st(P["skin"],P["line"],2.4))
    b.append('<rect x="96" y="194" width="104" height="104" rx="12" %s/>'%st(P["cuff"],P["ink"],2))
    b.append('<path d="M110 212 L186 212 M110 228 L186 228" %s/>'%st(None,"#F1ECF8",2))
    b.append('<path d="M200 246 C230 240 248 248 254 258" %s/>'%st(None,P["ink"],2.4))
    b.append('<circle cx="262" cy="262" r="12" %s/>'%st("#F1ECF8",P["ink"],2))
    # wrist flexed, MCPs flexed, fingers extended and drawn together, thumb adducted across palm
    b.append('<path d="M268 212 C318 214 352 230 364 258 C374 282 366 306 344 320 L318 336 C300 346 284 340 280 324 L270 292 Z" %s/>'%st(P["skin"],P["line"],2.4))
    # palm block, tipped down (flexed wrist)
    b.append('<path d="M330 300 C372 286 414 292 436 316 C456 338 450 372 424 384 C396 396 356 388 336 362 C322 344 318 316 330 300 Z" %s/>'%st(P["skin"],P["line"],2.4))
    # fingers: extended, held tightly together, pointing down-right as one block
    b.append('<path d="M428 324 C478 316 524 326 556 346 C576 358 574 382 552 388 C512 398 456 392 426 374 Z" %s/>'%st(P["skin"],P["line"],2.4))
    for i in range(3):
        x=456+i*34
        b.append('<path d="M%d 330 C%d 348 %d 366 %d 382" %s/>'%(x,x+4,x+4,x+2,st(None,P["line"],1.5)))
    b.append('<path d="M548 350 C562 354 566 372 552 378" %s/>'%st(P["nail"],P["line"],1.5))
    # thumb pulled in across the palm
    b.append('<path d="M348 352 C372 366 404 374 432 372" %s/>'%st(None,P["line"],2.6))
    b.append('<path d="M336 338 C344 356 356 368 372 374 C388 380 396 372 388 362 C374 346 356 334 344 330 Z" %s/>'%st(P["skin2"],P["line"],2.2))
    # arrows: cuff pressure, and the wrist flexing
    b.append('<path d="M148 164 L148 190" %s marker-end="url(#ar)"/>'%st(None,P["line"],2.6))
    b.append('<path d="M330 250 C356 254 374 272 378 296" %s marker-end="url(#ar)"/>'%st(None,P["line"],2.4))
    return svg(W,H,"".join(b),"An inflated upper arm cuff with the hand below held in a flexed wrist and drawn-together finger posture")

# ---------------------------------------------------------------- 4. RUQ hand, arrested inspiration
def ruq_hand():
    b=[ARROW]
    # torso, supine, viewed from the patient's right
    b.append('<path d="M70 150 C180 118 400 112 560 142 C618 152 636 186 628 236 C620 290 580 324 500 338 C380 358 200 356 108 330 C64 318 48 282 52 236 C56 190 60 162 70 150 Z" %s/>'%st(P["skin"],P["line"],2.4))
    # costal margin
    b.append('<path d="M150 152 C208 196 282 222 360 226" %s/>'%st(None,P["skin2"],2.6))
    b.append('<path d="M126 170 C186 216 262 244 346 248" %s/>'%st(None,P["skin2"],2.2))
    # umbilicus
    b.append('<circle cx="356" cy="282" r="9" %s/>'%st(None,P["skin2"],2.2))
    # examiner's hand, fingers pressed in below the right costal margin
    b.append('<path d="M196 236 C236 212 300 212 336 236 C362 254 362 288 336 300 C300 316 236 314 200 298 C176 288 174 252 196 236 Z" %s/>'%st(P["skin2"],P["line"],2.2))
    for i in range(4):
        x=216+i*34
        b.append('<path d="M%d 296 C%d 318 %d 332 %d 338" %s/>'%(x,x+2,x-2,x,st(None,P["line"],1.6)))
    b.append('<path d="M200 244 C180 240 168 252 176 266" %s/>'%st(None,P["line"],1.8))
    b.append('<path d="M260 190 L260 218" %s marker-end="url(#ar)"/>'%st(None,P["line"],2.6))
    # breath stopping: a rising chest arc that halts, with a cross
    b.append('<path d="M470 118 C508 90 556 88 588 108" %s stroke-dasharray="6 6"/>'%st(None,P["grey"],2.4))
    b.append('<path d="M594 86 l18 18 M612 86 l-18 18" %s/>'%st(None,P["red"],2.8))
    # face in profile, mouth open mid-breath
    b.append('<path d="M598 150 C636 148 660 172 658 206 C656 240 632 262 600 258" %s/>'%st(P["skin"],P["line"],2.2))
    b.append('<circle cx="628" cy="186" r="4.6" fill="%s"/>'%P["ink"])
    b.append('<path d="M620 220 C634 230 648 228 652 218" %s/>'%st(None,P["line"],2))
    return svg(W,H,"".join(b),"An examiner's fingers pressed in under the right costal margin of a supine abdomen while the breath halts")

# ---------------------------------------------------------------- 5. ring at the corneal limbus
def limbal_ring():
    b=[]
    # eye, close up: lids, sclera, iris with a ring at the outer edge of the cornea
    b.append('<path d="M60 230 C170 112 530 112 640 230 C530 348 170 348 60 230 Z" %s/>'%st(P["eye"],P["line"],2.6))
    b.append('<path d="M60 230 C170 112 530 112 640 230" %s/>'%st(None,P["line"],3.2))
    # upper lid crease and lashes
    b.append('<path d="M86 198 C190 108 510 108 614 198" %s/>'%st(None,P["grey"],2.2))
    for i in range(9):
        x=120+i*52; dy=-18-abs(4-i)*2
        b.append('<path d="M%d %d l%d %d" %s/>'%(x,166+abs(4-i)*7,(i-4)*3,dy,st(None,P["line"],2)))
    # cornea / iris
    b.append('<circle cx="350" cy="230" r="86" %s/>'%st(P["iris"],P["line"],2))
    b.append('<circle cx="350" cy="230" r="34" fill="%s"/>'%P["ink"])
    b.append('<circle cx="326" cy="208" r="11" fill="#FFFFFF" opacity="0.85"/>')
    # iris striations
    for i in range(24):
        import math
        a=i*math.pi/12
        x1=350+math.cos(a)*40; y1=230+math.sin(a)*40
        x2=350+math.cos(a)*78; y2=230+math.sin(a)*78
        b.append('<path d="M%.1f %.1f L%.1f %.1f" %s/>'%(x1,y1,x2,y2,st(None,"#6E5538",1.1)))
    # the ring: brownish-green band hugging the limbus, denser above and below
    b.append('<circle cx="350" cy="230" r="80" %s opacity="0.95"/>'%st(None,P["ring"],9))
    b.append('<path d="M290 176 A80 80 0 0 1 410 176" %s/>'%st(None,"#6E7F2E",12))
    b.append('<path d="M290 284 A80 80 0 0 0 410 284" %s/>'%st(None,"#6E7F2E",12))
    # conjunctival vessels
    b.append('<path d="M120 240 C170 232 210 244 250 240 M140 258 C184 266 214 254 248 258" %s/>'%st(None,"#D08A80",1.8))
    b.append('<path d="M580 240 C530 232 490 244 452 240 M560 260 C516 268 486 254 454 258" %s/>'%st(None,"#D08A80",1.8))
    return svg(W,H,"Eye close-up with a brownish-green band around the outer edge of the cornea".join(["",""])+ "".join(b),"Eye close-up with a coloured band around the outer edge of the cornea")

# ---------------------------------------------------------------- 6. nail fold window
def nail_window():
    b=[]
    # two opposed fingers in profile, nails back to back: normal (window) vs obliterated
    def finger(ox,oy,clubbed,label_x):
        g=[]
        # finger body
        if clubbed:
            g.append('<path d="M%d %d C%d %d %d %d %d %d L%d %d C%d %d %d %d %d %d Z"%s/>'%(
                ox,oy, ox+92,oy-8, ox+150,oy-4, ox+196,oy+16,
                ox+196,oy+74, ox+150,oy+92, ox+92,oy+94, ox,oy+84, " "+st(P["skin"],P["line"],2.4)))
            # bulbous tip + curved nail with a steep fold angle
            g.append('<path d="M%d %d C%d %d %d %d %d %d" %s/>'%(ox+86,oy+4,ox+120,oy-6,ox+168,oy+4,ox+192,oy+34,st(None,P["line"],2)))
            g.append('<path d="M%d %d C%d %d %d %d %d %d C%d %d %d %d %d %d Z" %s/>'%(
                ox+88,oy+10, ox+126,oy-4, ox+176,oy+8, ox+192,oy+40,
                ox+170,oy+30, ox+126,oy+20, ox+88,oy+24, st(P["nail"],P["line"],2)))
        else:
            g.append('<path d="M%d %d C%d %d %d %d %d %d L%d %d C%d %d %d %d %d %d Z"%s/>'%(
                ox,oy+10, ox+92,oy+6, ox+150,oy+8, ox+186,oy+22,
                ox+186,oy+70, ox+150,oy+86, ox+92,oy+88, ox,oy+84, " "+st(P["skin"],P["line"],2.4)))
            g.append('<path d="M%d %d C%d %d %d %d %d %d C%d %d %d %d %d %d Z" %s/>'%(
                ox+92,oy+16, ox+128,oy+12, ox+168,oy+18, ox+184,oy+36,
                ox+164,oy+32, ox+128,oy+26, ox+92,oy+30, st(P["nail"],P["line"],2)))
        return "".join(g)
    # top pair: a diamond gap between the nail folds
    b.append(finger(60,70,False,0))
    b.append('<g transform="translate(0,310) scale(1,-1)">'+finger(60,70,False,0)+'</g>')
    # the gap, picked out
    b.append('<path d="M92 86 L118 100 L92 114 L66 100 Z" %s/>'%st("#FFFFFF",P["line"],2))
    # bottom pair: folds meet, no gap
    b.append('<g transform="translate(330,0)">'+finger(60,290,True,0)+'</g>')
    b.append('<g transform="translate(330,750) scale(1,-1)">'+finger(60,290,True,0)+'</g>')
    b.append('<path d="M418 374 C436 372 452 374 466 378" %s/>'%st(None,P["red"],3))
    return svg(W,H,"".join(b),"Two pairs of opposed fingertips, one pair leaving a small gap between the nail folds and the other with none")

OUT = {
 "calf-squeeze": calf_squeeze(),
 "thumb-across-palm": thumb_sign(),
 "cuff-hand-posture": obstetric_hand(),
 "ruq-pressure-breath": ruq_hand(),
 "limbal-ring": limbal_ring(),
 "nail-fold-window": nail_window(),
}
for k,v in OUT.items():
    open(k+".svg","w").write(v)
    print("wrote",k+".svg",len(v),"bytes")
