PAL = dict(bg="#FAF7F2", ink="#2B2340", line="#4A3480", skin="#F2D7C2",
           skin2="#E3BFA6", shade="#D9A98C", red="#C0432F", nail="#F7E6DC",
           cuff="#4A3480", eye="#F6F2EC", iris="#8C6F4A", ring="#7A8F3F", grey="#CFC6DB")
def svg(w,h,body,title):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">'
            '<rect width="%d" height="%d" fill="%s"/>%s</svg>') % (w,h,w,h,title,w,h,PAL["bg"],body)
