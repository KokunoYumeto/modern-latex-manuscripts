r"""ink.py: which marks on a page are print, and which are the pen of a former reader? Two copies of the same print are laid over each other, page by page, and the ink that only one of them has is listed.

python ink.py OURS OTHER OUT [NAME ...] [--faint]
    OURS, OTHER   folders with pictures of the same pages under the same file names (gray PNG; OTHER may have another size, margin or slant)
    OUT           folder for the results: NAME.json (pieces: which copy, x, y, width, height, number of pixels) and NAME.png (the largest pieces, OURS on the left, OTHER on the right)
    --faint       for pale gray pictures: weak ink in OURS counts as ink when OTHER is compared with it

How it works: SIFT points give an affine map of OTHER to OURS; then blocks of 96 pixels are shifted until they fit, and the shifts are smoothed, since paper is never flat. What lies more than 5 pixels from any ink of the other copy
is a piece. Pictures of about 300 dots an inch work well; a page takes about two seconds. Signs made of level strokes (= and the sign of congruence) hide from this test when one stroke is added between two others: look at them separately.
Needs numpy and opencv-python (4.4 or later). Made for the edition of Kummer's papers by Claude Opus 5.6 at effort max, December 2026. CC0 1.0."""
import sys, os, json
import numpy as np, cv2


def binar(a):
    return (cv2.threshold(a, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1] > 0).astype(np.uint8)


def align(a, b):
    """the picture b carried over to a by an affine map; the number of points that agree"""
    k = .6; h = a.shape[0] / b.shape[0] * k; sift = cv2.SIFT_create(6000, contrastThreshold=.03)
    A = cv2.GaussianBlur(cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), (0, 0), 1.2); B = cv2.GaussianBlur(cv2.resize(b, None, fx=h, fy=h, interpolation=cv2.INTER_AREA), (0, 0), 1.2)
    ka, da = sift.detectAndCompute(A, None); kb, db = sift.detectAndCompute(B, None)
    if da is None or db is None: return None, 0
    good = [q[0] for q in cv2.BFMatcher().knnMatch(db, da, k=2) if len(q) == 2 and q[0].distance < .8 * q[1].distance]
    if len(good) < 12: return None, 0
    M, inl = cv2.estimateAffine2D(np.float32([kb[x.queryIdx].pt for x in good]), np.float32([ka[x.trainIdx].pt for x in good]), ransacReprojThreshold=5, maxIters=8000, confidence=.999)
    if M is None: return None, 0
    F = (np.diag([1 / k, 1 / k, 1.]) @ np.vstack([M, [0, 0, 1]]) @ np.diag([h, h, 1.]))[:2]
    return cv2.warpAffine(b, F, (a.shape[1], a.shape[0]), flags=cv2.INTER_AREA, borderValue=255), int(inl.sum())


def bend(a, c, s=96, r=14):
    """c shifted block by block until it fits a; the shifts are smoothed by medians"""
    H, L = a.shape; A = cv2.GaussianBlur(255 - a, (0, 0), 1.5).astype(np.float32); C = cv2.GaussianBlur(255 - c, (0, 0), 1.5).astype(np.float32)
    ys = list(range(s // 2, H, s // 2)); xs = list(range(s // 2, L, s // 2)); D = np.zeros((len(ys), len(xs), 2), np.float32); V = np.zeros((len(ys), len(xs)), bool)
    for i, y in enumerate(ys):
        for j, x in enumerate(xs):
            t = A[max(0, y - s // 2):y + s // 2, max(0, x - s // 2):x + s // 2]; y0 = max(0, y - s // 2) - r; x0 = max(0, x - s // 2) - r
            if t.mean() < 6 or y0 < 0 or x0 < 0: continue
            w = C[y0:y0 + t.shape[0] + 2 * r, x0:x0 + t.shape[1] + 2 * r]
            if w.shape[0] <= t.shape[0] or w.shape[1] <= t.shape[1] or w.std() < 1: continue
            _, mx, _, (px, py) = cv2.minMaxLoc(cv2.matchTemplate(w, t, cv2.TM_CCOEFF_NORMED))
            if mx > .5: D[i, j] = (px - r, py - r); V[i, j] = True
    if V.sum() < 6: return c
    E = np.zeros_like(D)
    for i in range(len(ys)):
        for j in range(len(xs)):
            for q in (1, 2, 4, 40):
                u = V[max(0, i - q):i + q + 1, max(0, j - q):j + q + 1]
                if u.sum() >= 3: E[i, j] = np.median(D[max(0, i - q):i + q + 1, max(0, j - q):j + q + 1][u], axis=0); break
    dx, dy = (cv2.resize(E[..., z], (L, H), interpolation=cv2.INTER_LINEAR) for z in (0, 1)); gx, gy = np.meshgrid(np.arange(L, dtype=np.float32), np.arange(H, dtype=np.float32))
    return cv2.remap(c, gx + dx, gy + dy, cv2.INTER_LINEAR, borderValue=255)


def compare(a, b, faint=False, radius=5):
    """pieces of ink that only one copy has, largest first; the second picture as it was carried over; the shares of ink that agree"""
    w, n = align(a, b)
    if w is None or n < 25: return None, None, n
    w = bend(a, w); A0 = binar(a); A = ((cv2.GaussianBlur(a, (0, 0), .8) < 236) | (A0 > 0)).astype(np.uint8) if faint else A0; B = binar(w)
    K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * radius + 1, 2 * radius + 1)); R = []
    for name, X, Y in (('ours', A0, B), ('other', B, A)):
        d = cv2.morphologyEx(X & (1 - cv2.dilate(Y, K)), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)); q, _, st, _ = cv2.connectedComponentsWithStats(d, connectivity=8)
        R += [[name] + [int(v) for v in st[i]] for i in range(1, q) if st[i][4] >= 10 and max(st[i][2], st[i][3]) >= 6]
    return sorted(R, key=lambda r: -r[5]), w, [round(float((X & cv2.dilate(Y, K)).sum() / max(1, X.sum())), 4) for X, Y in ((A, B), (B, A))]


def sheet(a, w, R, name, most=20, wide=300, high=70):
    """the largest pieces, one a line: ours, other"""
    rows = []
    for r in R[:most]:
        x = r[1] + r[3] // 2; y = r[2] + r[4] // 2; cut = []
        for p in (a, w):
            q = cv2.copyMakeBorder(p, high, high, wide, wide, cv2.BORDER_CONSTANT, value=255)[y:y + 2 * high, x:x + 2 * wide].copy(); cv2.rectangle(q, (wide - r[3] // 2 - 8, high - r[4] // 2 - 8), (wide + r[3] // 2 + 8, high + r[4] // 2 + 8), 90, 1); cut.append(cv2.copyMakeBorder(q, 3, 3, 3, 3, cv2.BORDER_CONSTANT, value=0))
        rows.append(np.hstack(cut))
    if rows: cv2.imwrite(name, np.vstack(rows))


if __name__ == '__main__':
    arg = [x for x in sys.argv[1:] if x != '--faint']
    if len(arg) < 3: sys.exit(__doc__)
    ours, other, out = arg[:3]; os.makedirs(out, exist_ok=True)
    for n in arg[3:] or sorted(f[:-4] for f in os.listdir(ours) if f.endswith('.png') and os.path.exists(os.path.join(other, f))):
        a, b = (cv2.imread(os.path.join(d, n + '.png'), 0) for d in (ours, other)); R, w, s = compare(a, b, '--faint' in sys.argv)
        if R is None: print(n, 'not aligned (%d points)' % s); continue
        json.dump({'page': n, 'ink of ours in other, of other in ours': s, 'pieces': R}, open(os.path.join(out, n + '.json'), 'w')); sheet(a, w, R, os.path.join(out, n + '.png')); print(n, 'agree %.3f %.3f' % tuple(s), 'pieces', len(R), R[:4])
