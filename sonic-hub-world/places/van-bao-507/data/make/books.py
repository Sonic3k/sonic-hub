# the shelf by his door as it stood on 25/5/2013: each row of spines, squared up from the photograph (no person in any of it)
import cv2,numpy as np,json
a=cv2.imread('/home/claude/vb/full/2a14ac_4000_IMG_8682.JPG'); k=1.536; X0=2273
R={ # name: quad TL TR BR BL (sheet px), size in metres, tops of the books (sheet px)
 'mag':([(215,10),(484,-95),(484,247),(215,330)],(.40,.285),None),
 'row2':([(85,392),(352,303),(352,655),(85,651)],(.40,.33),[(80,436),(118,431),(133,410),(140,404),(200,394),(203,390),(270,382),(300,384),(330,378),(360,366)]),
 'row2b':([(424,287),(520,262),(520,660),(424,657)],(.13,.33),[(420,348),(440,346),(445,338),(468,336),(472,330),(490,326),(525,310)]),
 'row3':([(95,668),(520,675),(520,1072),(95,925)],(.62,.30),[(90,698),(104,697),(105,682),(130,682),(384,688),(386,689),(395,688),(520,722),(530,722)]),
 'row4':([(52,1008),(225,1050),(225,1412),(52,1298)],(.25,.30),[(45,1010),(60,1036),(90,1040),(100,1034),(228,1092)]),
}
atlas=np.zeros((1024,2048,4),np.uint8); at={}; x=y=4; row=0; D=1150      # px a metre
for n,(q,(w,h),top) in R.items():
    W,H=int(w*D),int(h*D); s=np.float32([[X0+p[0]*k,p[1]*k] for p in q]); M=cv2.getPerspectiveTransform(s,np.float32([[0,0],[W,0],[W,H],[0,H]])); o=cv2.warpPerspective(a,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    m=np.full((H,W),255,np.uint8)
    if top:
        p=cv2.perspectiveTransform(np.float32([[[X0+u*k,v*k] for u,v in top]]),M)[0]; m[:]=0; cv2.fillPoly(m,[np.int32(np.r_[p,[[W+9,H+9],[-9,H+9]]])],255)
    o=o*np.linspace(1.12,.96,W)[None,:,None]*1.06; o=np.clip(o,0,255)
    if x+W+4>2048: x=4; y+=row+8; row=0
    atlas[y:y+H,x:x+W,:3]=o; atlas[y:y+H,x:x+W,3]=m; at[n]=dict(uv=[x/2048,1-(y+H)/1024,(x+W)/2048,1-y/1024],w=w,h=h); x+=W+8; row=max(row,H)
print(y+row,at); cv2.imwrite('tex/books.webp',atlas[:, :],[cv2.IMWRITE_WEBP_QUALITY,86]); json.dump(at,open('pic/books.json','w')); b=atlas.astype(np.float32); al=b[...,3:]/255; cv2.imwrite('/home/claude/vb/sheets/bk2.jpg',(b[...,:3]*al+(1-al)*np.array([60,60,200]))[:y+row+4])
