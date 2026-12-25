"""python3 sheet.py <out> <cols> <jpg>…: looks side by side with their names"""
import cv2, numpy as np, sys, os
def sheet(F, out, cols=2):
    T = []; H = max(cv2.imread(f).shape[0] for f in F); W = max(cv2.imread(f).shape[1] for f in F)
    for f in F:
        a = cv2.imread(f); b = np.zeros((H, W, 3), np.uint8); b[:a.shape[0], :a.shape[1]] = a; n = os.path.basename(f)[:-4]; [cv2.putText(b, n, (6, 18), 0, .6, c, t, cv2.LINE_AA) for c, t in (((0, 0, 0), 3), ((0, 255, 255), 1))]; T.append(b)
    while len(T) % cols: T.append(np.zeros_like(T[0]))
    cv2.imwrite(out, np.vstack([np.hstack(T[i:i + cols]) for i in range(0, len(T), cols)]), [1, 90])
if __name__ == '__main__': sheet(sys.argv[3:], sys.argv[1], int(sys.argv[2]))
