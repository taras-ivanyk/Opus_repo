"""Cuts the Burj Khalifa out of a real photo (Pexels 24862683): outline by hand along its steps, edge refined by GrabCut. -> src/burj.png, 828 m from the ground to the tip"""
import cv2, numpy as np
im = cv2.imread('src/px_24862683.jpg'); X0, Y0, X1, Y1 = 1180, 740, 1720, 2860
L = [(1471.5, 784), (1470, 905), (1466, 903), (1466, 988), (1461, 988), (1461, 1039), (1456, 1039), (1452, 1109), (1451, 1272), (1435, 1274), (1435, 1395), (1432, 1398), (1432, 1597), (1403, 1605), (1402, 1745), (1400, 1968), (1370, 1975), (1369, 2293), (1346, 2299), (1344, 2560), (1318, 2566), (1317, 2764), (1314, 2806)]
R = [(1473.5, 784), (1475, 905), (1476, 941), (1488, 941), (1488, 1052), (1497, 1061), (1500, 1313), (1516, 1319), (1518, 1472), (1525, 1476), (1526, 1866), (1537, 1873), (1538, 2191), (1549, 2197), (1552, 2439), (1562, 2445), (1567, 2751), (1571, 2806)]
P = np.array(L + R[::-1], 'f4') - [X0, Y0]; c = im[Y0:Y1, X0:X1]; h, w = c.shape[:2]
q = np.zeros((h, w), 'u1'); cv2.fillPoly(q, [np.round(P * 16).astype('i4')], 1, cv2.LINE_8, 4); k = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
big, core = cv2.dilate(q, k(7)), cv2.erode(q, k(4)); m = np.full((h, w), cv2.GC_BGD, 'u1'); m[big > 0] = cv2.GC_PR_BGD; m[q > 0] = cv2.GC_PR_FGD; m[core > 0] = cv2.GC_FGD
top = slice(0, 1420)                                                   # against the sky GrabCut finds the edge, lower down (city behind) the outline by hand is better
g = m[top].copy(); cv2.grabCut(c[top].copy(), g, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); r = q.copy(); r[top] = ((g == 1) | (g == 3)).astype('u1')
r[:130] = np.maximum(r[:130], q[:130]); n, l, st, _ = cv2.connectedComponentsWithStats(r); r = (l == 1 + st[1:, 4].argmax()).astype('f4')
a = cv2.GaussianBlur(r, (0, 0), 1.0); a = np.clip((a - .5) * 1.5 + .42, 0, 1); inner = cv2.erode(r.astype('u1'), k(2))
f = cv2.inpaint(c, ((a > 0) & (inner == 0)).astype('u1'), 4, cv2.INPAINT_TELEA); cv2.imwrite('src/burj.png', np.dstack([f, (a * 255).astype('u1')])); print(f.shape, 'tip row', np.where(a.max(1) > .4)[0][0], 'ground row', 2806 - Y0)
v = np.full((h, w * 2, 3), (110, 60, 20), 'f4'); v[:, :w] = v[:, :w] * (1 - a[..., None]) + f * a[..., None]; v[:, w:] = c; cv2.imwrite('src/burj_check.jpg', v.astype('u1'))
