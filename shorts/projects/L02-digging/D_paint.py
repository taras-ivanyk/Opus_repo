import cv2,numpy as np
S='/tmp/claude-0/s/550954152888/scratchpad/dig_D/o/'; W='/home/user/Opus_repo/shorts/work/L02-digging/src/'
def paint(im,polys,thr_s=60,thr_v=185,dil=9,all_=False):
    m=np.zeros(im.shape[:2],np.uint8)
    for p in polys: cv2.fillPoly(m,[np.int32(p)],255)
    if not all_:
        h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); ink=((h[:,:,1]>thr_s)|(h[:,:,2]<thr_v)).astype(np.uint8)*255
        m=cv2.bitwise_and(cv2.dilate(ink,np.ones((dil,dil),np.uint8)),m)
    return cv2.inpaint(im,m,9,cv2.INPAINT_TELEA)
im=cv2.imread(S+'5943844.jpg')
sc=lambda p:[(1000+x*2400/1400,y*2400/1400) for x,y in p]
im=paint(im,[sc([(972,482),(1058,500),(1142,325),(1032,303)]),sc([(1040,296),(1163,302),(1215,62),(1150,52)]),sc([(476,278),(680,298),(678,326),(476,310)]),sc([(1016,222),(1042,232),(1108,25),(1076,15)])])
cv2.imwrite(W+'62_a_jump.jpg',im[0:2250,0:4000],[cv2.IMWRITE_JPEG_QUALITY,94])
im=cv2.imread(W+'61_b_gauge.jpg')
im=paint(im,[[(1840,1355),(1955,1355),(1955,1425),(1840,1425)]],all_=True)
cv2.imwrite(W+'61_b_gauge.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,94])
