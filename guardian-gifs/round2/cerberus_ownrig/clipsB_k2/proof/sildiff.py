# sildiff.py <sh dir> <yaw> <clip_frame ...>: 1 - IoU of each silhouette against idle f60, and the bbox change
import sys, os, numpy as np
from PIL import Image
D, Y = sys.argv[1], int(sys.argv[2])
def m(n):
    a = np.asarray(Image.open(os.path.join(D, "sil_%s_y%d.png" % (n, Y))).convert("RGB")).astype(int)
    return np.abs(a - a[3, 3]).sum(2) > 18
I = m("idle_060")
def bb(x):
    ys, xs = np.nonzero(x); return xs.min(), xs.max(), ys.min(), ys.max()
bi = bb(I)
for n in sys.argv[3:]:
    A = m(n); iou = (A & I).sum() / (A | I).sum(); b = bb(A)
    print("%-12s 1-IoU %.3f  area %+.0f%%  bbox w %+d h %+d top %+d" % (n, 1 - iou, 100 * (A.sum() / I.sum() - 1), (b[1]-b[0])-(bi[1]-bi[0]), (b[3]-b[2])-(bi[3]-bi[2]), b[2]-bi[2]))
