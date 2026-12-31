"""FNSS KAPLAN STA paletli silah tasiyici arac - 1:36 basilabilir maket.
Boy 5.6 m, en 3.0 m, yukseklik 3.1 m (Army Recognition), oranlar fotograflardan.
Koordinatlar mm. X: arkadan buruna, Y: sol (+Y), Z: yukari, z=0 yer.
"""
import math, os, sys
import numpy as np
from manifold3d import Manifold, CrossSection
from ortak import *

HW = 40.0                      # ust govde yari genisligi
ZU, ROOF = 24.0, 57.0          # sponson alti ve tavan
TW = 27.0                      # alt tekne yari genisligi
WIN, WOUT = TW + 0.13, 39.2
TEKER, TR, TZ, BANT = [44.0 + 18.0 * i for i in range(5)], 8.0, 9.8, 1.8
AVARA, AZ, AR = 22.0, 13.0, 6.6
CER, CZ, CR = 139.0, 14.0, 7.4
XA, XT, XN, ZN = 4.0, 116.0, 155.0, 40.0     # arka yuz, egik sacin basi ve ucu
KX, KY, K = 78.0, 3.0, ROOF + 2.0            # kule ekseni ve tabani
DER, KAL_P = 0.8, 1.9                        # yapistirma cebi derinligi, plaka kalinligi
ZDER, ZKAL = 1.3, 2.4                        # yan zirh cebi ve plakasi
KAMA = {1: (50.0, 58.0, 38.0, 41.0), -1: (88.0, 98.0, 34.0, 38.0)}   # x0, x1, z0, z1; sol, sag
KAMA_H = 1.0
J = []


def daire(u, v, r, n=64):
    return CrossSection.circle(r, n).translate([u, v])


def cyly(x, z, y0, y1, r, r1=None, seg=48):
    m = Manifold.cylinder(abs(y1 - y0), r, r if r1 is None else r1, seg)
    return m.rotate([-90 if y1 > y0 else 90, 0, 0]).translate([x, y0, z])


def kesik(x0, x1, y0, y1, z0, z1, ch):
    """Ust kenarlari pahli kutu."""
    y0, y1 = sorted((y0, y1))
    return hull(box(x0, x1, y0, y1, z0, z1 - ch), box(x0 + ch, x1 - ch, y0 + ch, y1 - ch, z1 - ch, z1))


def ayna(m, s):
    return m if s > 0 else m.mirror([0, 1, 0])


def cerceve(sec, w=0.5):
    return sec - sec.offset(-w, JT)


# ------------------------------------------------------------ PALETLER (+Y kurulur)
def palet():
    disk = [daire(x, TZ, TR) for x in TEKER] + [daire(AVARA, AZ, AR), daire(CER, CZ, CR)]
    dis = CrossSection.batch_hull([d.offset(BANT, JoinType.Round, 2.0, 64) for d in disk])
    ic = dis.offset(-BANT, JoinType.Round, 2.0, 64)
    nok = np.array(max(dis.to_polygons(), key=len))
    seg = np.roll(nok, -1, axis=0) - nok
    uz = np.linalg.norm(seg, axis=1)
    top = np.concatenate([[0], np.cumsum(uz)])

    def yer(s):
        s %= top[-1]
        i = min(int(np.searchsorted(top, s, "right")) - 1, len(nok) - 1)
        t = seg[i] / uz[i]
        return nok[i] + t * (s - top[i]), np.degrees(np.arctan2(t[1], t[0]))

    n = int(top[-1] // 3.9)
    adim = top[-1] / n
    ara, pim, pabuc = CrossSection(), CrossSection(), []
    ym = (WIN + WOUT) / 2
    for k in range(n):
        p, a = yer(k * adim)
        ara += CrossSection.square([0.85, 1.5], True).rotate(a).translate(p.tolist())   # bakla arasi
        ar = np.radians(a)
        ic_n = np.array([-np.sin(ar), np.cos(ar)])
        pim += daire(*(p + ic_n * 0.95).tolist(), 0.45, 12)                             # bakla pimi
        q, b = yer((k + 0.5) * adim)
        oluk = CrossSection.square([1.6, 1.1], True).rotate(b).translate(q.tolist())    # pabuc ortasi
        pabuc.append(c_xz(oluk, ym - 2.0, ym + 2.0))
    bant = c_xz(dis - ic - ara, WIN, WOUT) - union(pabuc) - c_xz(pim, WOUT - 0.45, WOUT + 1)

    teker, lastik = [], []
    for x in TEKER:
        t = c_xz(daire(x, TZ, TR), WIN, WOUT)
        oyma = (daire(x, TZ, 6.0) - daire(x, TZ, 4.6)) + (daire(x, TZ, 2.3) - daire(x, TZ, 1.7))
        for k in range(8):
            a = 2 * np.pi * (k + 0.5) / 8
            oyma += daire(x + 3.45 * np.cos(a), TZ + 3.45 * np.sin(a), 0.5, 12)
        t -= c_xz(oyma, WOUT - 0.8, WOUT + 1)
        t += cyly(x, TZ, WOUT - 0.8, WOUT, 0.8, seg=16)
        teker.append(t)
        lastik.append(t ^ c_xz(daire(x, TZ, TR + 0.1) - daire(x, TZ, 6.0), WIN + 4.0, WOUT))
    # cer dislisi (onde): disli halka ve delikler
    d = daire(CER, CZ, CR)
    for k in range(15):
        a = 2 * np.pi * k / 15
        d -= daire(CER + CR * np.cos(a), CZ + CR * np.sin(a), 0.75, 12)
    t = c_xz(d, WIN, WOUT)
    oyma = daire(CER, CZ, 5.2) - daire(CER, CZ, 4.5)
    for k in range(8):
        a = 2 * np.pi * k / 8
        oyma += daire(CER + 2.9 * np.cos(a), CZ + 2.9 * np.sin(a), 0.85, 16)
    teker.append(t - c_xz(oyma, WOUT - 0.8, WOUT + 1))
    # avara (arkada): kollu
    t = c_xz(daire(AVARA, AZ, AR), WIN, WOUT)
    oyma = daire(AVARA, AZ, 1.7) - daire(AVARA, AZ, 1.2)
    for k in range(6):
        a = 2 * np.pi * (k + 0.5) / 6
        oyma += daire(AVARA + 3.9 * np.cos(a), AZ + 3.9 * np.sin(a), 1.25, 20)
    teker.append(t - c_xz(oyma, WOUT - 0.8, WOUT + 1))
    teker.append(c_xz(daire(120.0, 18.6, 2.0), WIN, WOUT))                              # donus makarasi
    teker, lastik = union(teker), union(lastik)
    ag = c_xz(ic.offset(0.05), WIN, WIN + 4.0)
    dikme = union(c_xz(rect(x - 0.7, 0, x + 0.7, 30) ^ ic.offset(0.05), WIN, WOUT - 3.0)
                  for x in (29.0, 35.0, 53.0, 71.0, 89.0, 107.0, 124.0, 130.5))
    # dikmeden once basilan gizli bag: dikme ortadan tutunur, kopru 10 mm altinda
    bag = union(c_xz(rect(a, z - 0.6, b, z + 0.6), WOUT - 3.6, WOUT - 2.6) for a, b, z in
                [(x - 1.4, x + 1.4, 11.4) for x in (53.0, 71.0, 89.0, 107.0)] + [(27.8, 29.7, 13.0), (34.3, 36.5, 11.4), (123.0, 124.7, 13.5), (129.9, 132.2, 14.0)])
    arka = ag + dikme + bag - teker - bant
    aralik = union(c_xz(daire(x, TZ, TR + 0.55) - daire(x, TZ, TR), WOUT - 0.8, WOUT + 1) for x in TEKER)
    bant -= aralik
    teker -= bant
    return bant, teker, lastik, arka


bant, teker, lastik, ag = palet()
birim, birim_renk = {}, {}
D_PAL, K_PAL = d_sect(2.3, 1.6), r_sect(5.4, 3.4)
for ad, s in (("palet_sol", 1), ("palet_sag", -1)):
    g = [yan_gecme(f"{ad}: arka D pim", ad, "alt_govde", D_PAL, 52.0, 14.2, TW, s),
         yan_gecme(f"{ad}: on dikdortgen pim", ad, "alt_govde", K_PAL, 112.0, 18.0, TW, s)]
    J += g
    pim = union(j.pin for j in g)
    govde_ = ayna(bant + teker + ag, s)
    birim[ad] = govde_ + pim
    koyu = ayna(ag, s) + pim
    las = ayna(lastik, s)
    birim_renk[ad] = {"lastik": las, "koyu": koyu - ayna(teker, s), "jant": ayna(teker, s) - las,
                      "palet": ayna(bant, s) - ayna(teker, s) - koyu}

# ------------------------------------------------------------ ALT TEKNE
alt = xz([[8.0, ZU], [8.0, 17.0], [15.0, 11.0], [134.0, 11.0], [150.0, ZU]], -TW, TW)
alt_ek, alt_oyuk = [], []


def on_sac(y, z, d0, d1, sec):
    """Alt on sac yuzeyine dik ekstrude kesit (u: y, v: sac boyunca yukari)."""
    a, b = 16.0, 13.0
    n = float(np.hypot(a, b))
    m = sec.extrude(d1 - d0).translate([0, 0, d0])
    return m.transform([[0, a / n, b / n, 134.0 + (z - 11.0) * a / b], [1, 0, 0, y], [0, b / n, -a / n, z]])


for s in (1, -1):
    # nihai tahrik yuvasi ve ceki halkasi
    alt_ek.append(hull(on_sac(s * 21.0, 18.0, -0.4, 0.0, rect(-4.5, -8.0, 4.5, 5.0)),
                       on_sac(s * 21.0, 18.0, 1.6, 1.8, rect(-3.0, -3.0, 3.0, 3.5))))
    for y2 in (s * 12.0,):
        k = hull(on_sac(y2, 20.0, -0.4, 2.2, rect(-1.5, -1.2, 1.5, 1.8)), on_sac(y2, 20.0, -0.4, 0.0, rect(-1.5, -6.5, 1.5, -1.2)))   # alt yuzu yatik: baskida sarkmasin
        alt_ek.append(k - on_sac(y2, 20.0, -1.0, 3.0, daire(0, 0, 0.6, 16)))
for y in np.arange(-6.0, 7.0, 4.0):
    for z in (14.0, 21.5):
        alt_oyuk.append(on_sac(y, z, -0.4, 1.0, daire(0, 0, 0.55, 12)))
alt_oyuk.append(c_yz(cerceve(rect(-18.0, 14.0, 18.0, 30.0), 0.6), 7.0, 8.5))            # rampa alt cizgisi
for s in (1, -1):
    for x in TEKER:                                                                     # suspansiyon gobekleri
        alt_ek.append(box(x - 10.0, x - 7.0, *sorted((s * (TW - 0.2), s * (TW + 0.13))), 11.0, 13.0))
alt += union(alt_ek)
alt -= union(alt_oyuk)

# ------------------------------------------------------------ UST GOVDE


def zg(x):
    return ROOF - max(0.0, x - XT) * (ROOF - ZN) / (XN - XT)


GA, GB = XN - XT, ROOF - ZN
GL = float(np.hypot(GA, GB))


def egik(c, d0, d1):
    """Egik on sac: u = y, v = uctan yukari/geri, d = disa dogru."""
    return c.extrude(d1 - d0).translate([0, 0, d0]).transform([[0, -GA / GL, GB / GL, XN], [1, 0, 0, 0], [0, GB / GL, GA / GL, ZN]])


ust = xz([[XA, ZU], [152.0, ZU], [XN, ZN], [XT, ROOF], [XA, ROOF]], -HW, HW)
ust = ust ^ xy([[0, -HW], [134.0, -HW], [XN, -HW + 5.0], [XN, HW - 5.0], [134.0, HW], [0, HW]], 0, 99)
ek, oyuk, sonra, koyu, cam, krem, kirmizi = [], [], [], [], [], [], []
oluk_u, civ_u = [], []

# dalga kiran plakasi cebi ve plaka (on egik sacda, v: 3..27)
DK = [(-31.0, 3.0), (31.0, 3.0), (27.0, 27.0), (-27.0, 27.0)]
oyuk.append(egik(cs(DK).offset(CL, JT), -DER, 3.0))
dalga = egik(cs(DK), -DER, -DER + KAL_P)
d_ek, d_oy, d_koyu, d_civ = [], [], [], []
ust_d = -DER + KAL_P
for y in (-24.0, -12.0, 0.0, 12.0, 24.0):                                               # ust kenar menteseleri
    d_ek.append(egik(rect(y - 2.0, 23.6, y + 2.0, 25.6), ust_d - 0.1, ust_d + 0.7))
for y in (-27.0, -18.0, -9.0, 9.0, 18.0, 27.0):
    for v in (5.0, 21.0):
        if abs(y) < 26 or v < 10:
            d_civ.append(egik(daire(y, v, 0.7, 12), ust_d - 0.1, ust_d + 0.5))
d_ek.append(egik(rect(-26.0, 9.0, 26.0, 10.2), ust_d - 0.1, ust_d + 0.5))               # takviye citasi
d_oy.append(egik(cerceve(rect(-22.0, 12.5, 22.0, 20.0), 0.5), ust_d - 0.35, 3))
d_oy.append(egik(rect(-0.3, 3.0, 0.3, 27.0), ust_d - 0.35, 3))
d_koyu.append(egik(rect(5.0, 14.0, 10.0, 18.0), ust_d - 0.1, ust_d + 0.6))              # gozetleme kapagi
dalga += union(d_ek + d_civ + d_koyu)
dalga -= union(d_oy)

# motor izgarasi (sag on) ve egik sac ust kismi
for v in (30.0, 32.2, 34.4, 36.6):
    oyuk.append(egik(rect(-30.0, v, -10.0, v + 0.9), -0.8, 1))
    koyu.append(egik(rect(-30.0, v, -10.0, v + 0.9), -1.2, -0.75))
oyuk.append(egik(cerceve(rect(-32.0, 28.6, -8.0, 39.0)), -0.4, 1))
oyuk.append(egik(cerceve(rect(6.0, 30.0, 30.0, 39.0)), -0.4, 1))
for y in (8.0, 28.0):
    for v in (31.5, 37.5):
        ek.append(egik(daire(y, v, 0.65, 12), -0.1, 0.5))
        civ_u.append(egik(daire(y, v, 0.67, 12), 0.05, 0.6))

# on alt sac: kose farlari (izgarali), ceki kulaklari
for s in (1, -1):
    y = s * 27.5

    def on(u0, v0, u1, v1, d0, d1, y=y):
        """On alt dik sac yuzeyi (hafif egik): u = y, v = z."""
        return rect(y + u0, v0, y + u1, v1).extrude(d1 - d0).translate([0, 0, d0]).transform(
            [[0, 3.0 / 16.0, 1, 152.0 + (0 - ZU) * 3.0 / 16.0], [1, 0, 0, 0], [0, 1, 0, 0]])
    oyuk.append(on(-4.5, 29.0, 4.5, 37.5, -1.0, 2.0))
    koyu.append(on(-4.5, 29.0, 4.5, 37.5, -1.4, -0.95))
    for yy in (-2.0, 1.2):
        lens = cylx(0, 0.9, y + yy, 35.4, 1.3, 20).translate([152.0 + (35.4 - ZU) * 3.0 / 16.0 - 1.2, 0, 0])
        sonra.append(lens)
        krem.append(lens)
    for u in (-3.0, -1.0, 1.0, 3.0):
        sonra.append(on(u - 0.3, 28.9, u + 0.3, 33.6, -1.2, -0.3))
    halka = c_xz(daire(152.9, 27.0, 3.0, 32) - daire(153.5, 27.0, 1.4, 20), s * 17.0 - 1.1, s * 17.0 + 1.1)
    sonra.append(halka ^ box(151.0, 160, -40, 40, ZU, 34))
for y0, y1 in ((-12.0, 12.0),):
    oyuk.append(box(XN - 1.2, XN + 2, y0, y1, ZN - 6.0, ZN - 5.3))

# aynalar
for s in (1, -1):
    y = s * 36.5
    a = cylz(139.0, y, zg(139.0) - 1.5, 62.0, 0.95, seg=16) + cylz(139.0, y, zg(139.0) - 1.5, zg(139.0) + 1.5, 2.0, 1.0, 20)
    bas = hull(box(138.3, 139.7, y - 0.8, y + 0.8, 59.0, 59.2), box(137.8, 140.2, y - 2.2, y + 2.2, 62.0, 62.2),
               box(137.8, 140.2, y - 2.2, y + 2.2, 68.0, 68.2))
    ek.append(a + bas)
    koyu.append(bas)

# tavan: kule bilezigi, kapaklar, periskoplar
ek.append(cylz(KX, KY, ROOF - 0.05, K, 16.0, seg=96))
for k in range(24):
    a = 2 * np.pi * k / 24
    ek.append(cylz(KX + 14.2 * np.cos(a), KY + 14.2 * np.sin(a), K - 0.05, K, 0.5, seg=10))
    oyuk.append(cylz(KX + 16.0 * np.cos(a), KY + 16.0 * np.sin(a), ROOF + 0.5, ROOF + 1.5, 0.55, seg=12))


def kapak_yuv(x, y, r):
    k = cylz(x, y, ROOF - 0.05, ROOF + 1.4, r, r - 0.3)
    k -= cylz(x, y, ROOF + 0.8, ROOF + 3, r - 0.9) - cylz(x, y, ROOF, ROOF + 4, r - 1.6)
    k += box(x - r - 0.5, x - r + 1.0, y - 1.5, y + 1.5, ROOF - 0.05, ROOF + 1.6)
    k += box(x - 0.6, x + 0.6, y - 1.8, y + 1.8, ROOF + 1.3, ROOF + 2.0)
    return k


def periskop(x, y, aci):
    g = hull(box(-1.2, 1.2, -1.7, 1.7, -0.05, 0.7), box(-1.2, 0.4, -1.7, 1.7, 2.0, 2.1))
    c = hull(box(0.6, 1.4, -1.2, 1.2, 0.6, 0.7), box(0.0, 1.4, -1.2, 1.2, 1.7, 1.8))

    def yer_(m):
        return m.rotate([0, 0, aci]).translate([x, y, ROOF])
    ek.append(yer_(g))
    cam.append(yer_(c ^ g))


ek.append(kapak_yuv(104.0, 26.0, 6.0))                                   # surucu (sol on)
for dx, dy, a in ((8.0, 0, 0), (6.0, 6.0, 45), (6.0, -6.0, -45)):
    periskop(104.0 + dx, 26.0 + dy, a)
ek.append(kapak_yuv(101.0, -26.0, 6.5))                                  # arac komutani (sag)
for dx, dy, a in ((8.5, 0, 0), (6.0, -6.2, -45), (0, -8.8, -90), (6.0, 6.2, 45), (0, 8.8, 90)):
    periskop(101.0 + dx, -26.0 + dy, a)
# arka yukleme kapagi: iki kanat
buyuk = kesik(20.0, 52.0, -18.0, 18.0, ROOF - 0.05, ROOF + 1.2, 0.5)
ek.append(buyuk)
oyuk.append(box(20.5, 51.5, -0.3, 0.3, ROOF + 0.6, ROOF + 3))
oyuk.append((cerceve(rect(23.0, -15.0, 49.0, 15.0))).extrude(1.0).translate([0, 0, ROOF + 0.75]))
oluk_u.append(box(20.5, 51.5, -0.3, 0.3, ROOF + 0.5, ROOF + 0.6))
for x in (26.0, 46.0):
    for y in (-18.0, 18.0):
        ek.append(box(x - 2.0, x + 2.0, y - 1.0, y + 1.0, ROOF - 0.05, ROOF + 1.8))
    for y in (-8.0, 8.0):
        ek.append(box(x - 0.5, x + 0.5, y - 2.0, y + 2.0, ROOF + 1.1, ROOF + 1.9))
for x in (58.0, 63.0):
    for y in (-26.0, -20.0):
        ek.append(cylz(x, y, ROOF - 0.05, ROOF + 0.6, 1.3, seg=20))
for x0 in (62.0, 68.0, 74.0, 80.0):                                      # sol tavan havalandirma
    oyuk.append(box(x0, x0 + 2.0, 26.0, 36.0, ROOF - 0.5, ROOF + 1))
    koyu.append(box(x0, x0 + 2.0, 26.0, 36.0, ROOF - 0.9, ROOF - 0.45))
for x, y in ((9.0, 20.0), (9.0, -20.0), (58.0, 36.0), (58.0, -36.0), (90.0, 36.0), (90.0, -36.0), (113.0, 12.0), (113.0, -12.0)):
    h = c_xz(daire(x, ROOF + 1.0, 1.8, 24) - daire(x, ROOF + 1.0, 0.7, 16), y - 0.55, y + 0.55)
    ek.append(h ^ box(x - 3, x + 3, y - 1, y + 1, ROOF - 0.05, ROOF + 4))

# sis havanlari: arka tavanin iki yaninda dorderli
for s in (1, -1):
    ek.append(kesik(19.0, 40.0, s * 28.0, s * 33.0, ROOF - 0.05, ROOF + 1.6, 0.4))
    for k in range(4):
        x = 22.0 + 5.0 * k
        tup = cylz(0, 0, -1.0, 6.0, 1.7, seg=20) - cylz(0, 0, 4.6, 7, 1.0, seg=16)
        don = lambda m, x=x, s=s: m.rotate([-32 * s, 0, 0]).translate([x, s * 32.0, ROOF + 1.8])
        ek.append(don(tup) ^ box(0, 60, -45, 45, ROOF, 99))
        koyu.append(don(cylz(0, 0, 4.3, 6.1, 1.75, seg=20)))

# anten (sag arka)
ek.append(cylz(11.0, -33.0, ROOF - 0.05, ROOF + 3.0, 2.6, 1.8, 24))
ek.append(cylz(11.0, -33.0, ROOF + 2.9, ROOF + 27.0, 0.8, seg=16))
koyu.append(cylz(11.0, -33.0, ROOF + 3.0, ROOF + 28.0, 0.9, seg=16))

# zirh plakasi cepleri (yan duvar), arka rampa cebi
ZIRH = [(8.0, 25.5), (123.0, 25.5), (133.0, 33.0), (133.0, 42.0), (112.0, 55.2), (8.0, 55.2)]
for s in (1, -1):
    oyuk.append(ayna(c_xz(cs(ZIRH).offset(CL, JT), HW - ZDER, HW + 3), s))
    x0, x1, z0, z1 = KAMA[s]                                             # cep tabaninda kama, alti 45 derece
    y0 = HW - ZDER
    sonra.append(ayna(hull(box(x0, x1, y0 - 0.1, y0, z0, z1), box(x0, x1, y0, y0 + KAMA_H, z0 + KAMA_H, z1)), s))
RAMPA = [(-21.0, 27.0), (21.0, 27.0), (21.0, 46.0), (17.0, 54.0), (-17.0, 54.0), (-21.0, 46.0)]     # (y, z)
oyuk.append(c_yz(cs(RAMPA).offset(CL, JT), XA - 2.0, XA + DER))

ust += union(ek)
ust -= union(oyuk)
ust += union(sonra)

# arka koseler: esya sandiklari, stop lambalari, su pervaneleri
for s in (1, -1):
    y0, y1 = sorted((s * 24.0, s * 39.5))
    sandik = hull(box(0.4, XA + 0.1, y0, y1, 44.0, 57.0), box(XA - 0.1, XA + 0.1, y0, y1, 40.4, 40.5))
    kap = rect(y0 + 1.6, 45.0, y1 - 1.6, 55.4)
    sandik -= c_yz(cerceve(kap, 0.55), -1, 0.85)
    ust += sandik
    oluk_u.append(c_yz(cerceve(kap, 0.55), 0.85, 0.95))
    ym = (y0 + y1) / 2
    ust += box(0.0, 0.5, ym - 1.2, ym + 1.2, 52.0, 54.0)
    lamba = box(2.6, XA + 0.1, s * 35.0 - 2.0, s * 35.0 + 2.0, 36.0, 39.0) + box(2.6, XA, s * 35.0 - 2.0, s * 35.0 + 2.0, 36.0, 39.0)
    lamba = hull(box(2.6, XA + 0.1, s * 35.0 - 2.0, s * 35.0 + 2.0, 37.4, 39.0), box(XA - 0.1, XA + 0.1, s * 35.0 - 2.0, s * 35.0 + 2.0, 36.0, 36.1))
    ust += lamba
    kirmizi.append(lamba ^ box(2.0, 3.4, -50, 50, 0, 60))
    # pervane: halka kanal ve uc kanat, alti tabla duzleminde
    yj, zj = s * 31.0, 29.8
    halka = cylx(0.0, XA + 0.1, yj, zj, 6.6, 48) - cylx(-1, 3.2, yj, zj, 5.2, 48)
    ayak = box(0.0, XA + 0.1, yj - 3.6, yj + 3.6, ZU, zj - 5.2)
    ust += (halka + ayak) ^ box(-1, 9, -50, 50, ZU, 60)
    kanat = cylx(1.3, 3.3, yj, zj, 1.6, 20)          # gobek 2 mm'den az sarksin
    for k in range(3):
        kanat += box(2.0, 3.3, -0.7, 0.7, 0, 5.4).rotate([120 * k, 0, 0]).translate([0, yj, zj])
    ust += kanat
    koyu.append(kanat + cylx(3.15, 4.3, yj, zj, 5.3, 48))
ust -= c_yz(cerceve(rect(-21.0 - 1.8, 24.6, 21.0 + 1.8, 55.6), 0.5), XA - 1, XA + 0.45)

# kule mili
mil = peg(CrossSection.circle(5.0, 64), 4.5, 0.6).translate([KX, KY, K])
ust += mil

# ------------------------------------------------------------ YAN ZIRH PLAKALARI (+Y kurulur)
Y0 = HW - ZDER
Y1 = Y0 + ZKAL


def plaka(s):
    m = xz(ZIRH, Y0, Y1)
    oy, ekl, civ, koyu_p = [], [], [], []
    for x in (27.0, 46.0, 65.0, 84.0, 103.0):
        oy.append(c_xz(rect(x - 0.35, 20, x + 0.35, 60), Y1 - 0.45, Y1 + 1))
    xs = [11.0, 23.5, 30.5, 42.5, 49.5, 61.5, 68.5, 80.5, 87.5, 99.5, 106.5]
    pts = [(x, z) for x in xs for z in (28.5, 40.0, 52.2)] + [(118.0, 28.5), (129.0, 34.0), (118.0, 40.0), (111.0, 52.2), (128.0, 41.0)]
    if s < 0:                                                            # sag yan: avadanlik askilari
        pts = [(x, z) for x in xs for z in (28.0, 52.6)] + [(118.0, 28.5), (129.0, 34.0), (118.0, 40.0), (111.0, 52.2)]

        def cubuk(x0, z0, x1, z1, w=1.0, h=0.7):
            a = hull(cyly(x0, z0, Y1 - 0.1, Y1 + h, w / 2, seg=12), cyly(x1, z1, Y1 - 0.1, Y1 + h, w / 2, seg=12))
            koyu_p.append(a)

        def kutu(x0, z0, x1, z1, h=0.7):
            koyu_p.append(box(x0, x1, Y1 - 0.1, Y1 + h, z0, z1))
        # kurek
        cubuk(13.0, 47.0, 34.0, 47.0, 1.2)
        koyu_p.append(xz([(34, 45), (40, 44), (42, 47), (40, 50), (34, 49)], Y1 - 0.1, Y1 + 0.6))
        # kazma
        cubuk(14.0, 34.0, 38.0, 34.0, 1.3)
        cubuk(36.0, 30.5, 39.0, 34.0, 1.2)
        cubuk(39.0, 34.0, 36.0, 38.0, 1.2)
        # balta
        cubuk(50.0, 33.0, 62.0, 47.0, 1.2)
        koyu_p.append(xz([(59, 47), (64, 44.5), (66.5, 49), (63, 51)], Y1 - 0.1, Y1 + 0.7))
        # levyeler
        for z in (31.0, 34.5):
            cubuk(68.0, z, 100.0, z, 0.9)
        # cekme halati
        d = rect(68.0, 39.0, 98.0, 49.0).offset(-3.0, JT).offset(3.0, JoinType.Round, 2.0, 24)
        koyu_p.append(c_xz(cerceve(d, 1.1), Y1 - 0.1, Y1 + 0.7))
        # palet baklasi yedekleri
        for x in (104.0, 108.5, 113.0):
            kutu(x, 33.0, x + 3.4, 46.0, 0.8)
            oy.append(box(x + 0.9, x + 2.5, Y1 + 0.3, Y1 + 2, 35.0, 44.0))
        for x, z in ((18, 47), (28, 47), (19, 34), (30, 34), (54, 37.7), (74, 31), (92, 31), (74, 34.5), (92, 34.5)):
            kutu(x - 0.8, z - 1.4, x + 0.8, z + 1.4, 1.0)
    else:
        for x0 in (31.0, 69.0):
            oy.append(c_xz(cerceve(rect(x0, 31.5, x0 + 12.0, 36.5)), Y1 - 0.4, Y1 + 1))
    for x, z in pts:
        civ.append(cyly(x, z, Y1 - 0.1, Y1 + 0.7, 1.05, 0.8, 14))
    m += union(civ + koyu_p)
    m -= union(oy)
    x0, x1, z0, z1 = KAMA[s]                                            # arka yuzde kama yuvasi, agzi pahli
    yuva = rect(x0 - 0.3, z0 - CL, x1 + 0.3, z1 + CL)
    m -= c_xz(yuva, Y0 - 0.1, Y0 + KAMA_H + 0.3) + hull(c_xz(yuva.offset(0.3, JT), Y0 - 0.1, Y0),
                                                        c_xz(yuva, Y0, Y0 + 0.3))
    return ayna(m, s), ayna(union(civ), s), ayna(union(koyu_p) - union(oy), s) if koyu_p else Manifold()


zirh_sol, civ_sol, _ = plaka(1)
zirh_sag, civ_sag, koyu_sag = plaka(-1)

# ------------------------------------------------------------ ARKA RAMPA (ayri plaka)
X1 = XA + DER
rampa = c_yz(cs(RAMPA), X1 - KAL_P, X1)
yuz = X1 - KAL_P
r_ek, r_koyu, r_oy = [], [], []
kapi = rect(-15.0, 30.0, 3.0, 50.0).offset(-1.5, JT).offset(1.5, JoinType.Round, 2.0, 24)
r_oy.append(c_yz(cerceve(kapi, 0.6), yuz - 1, yuz + 0.45))                              # personel kapisi
r_oy.append(c_yz(rect(5.0, 28.0, 5.6, 53.0), yuz - 1, yuz + 0.45))
for z in (34.0, 45.0):
    r_ek.append(box(yuz - 0.7, yuz + 0.1, -17.0, -13.5, z, z + 2.0))                    # kapi menteseleri
r_koyu.append(box(yuz - 0.8, yuz + 0.1, -0.5, 1.0, 38.0, 43.0))                         # kol
r_koyu.append(c_yz(cerceve(rect(9.0, 40.0, 17.0, 48.0), 0.9), yuz - 0.6, yuz + 0.1))    # yedek halka
for y in (-12.0, 12.0):
    r_ek.append(box(yuz - 0.9, yuz + 0.1, y - 3.0, y + 3.0, 27.3, 29.0))                # rampa menteseleri
for y in (-19.0, 19.0):
    for z in (30.0, 37.0, 44.0):
        r_ek.append(cylx(yuz - 0.6, yuz + 0.1, y, z, 0.7, 12))
r_ek.append(box(yuz - 0.7, yuz + 0.1, 8.0, 18.0, 32.0, 36.5))
rampa += union(r_ek + r_koyu)
rampa -= union(r_oy)

# ------------------------------------------------------------ KULE (doner)
PLAN = [(-13.0, -7.0), (-9.0, -11.0), (9.0, -11.0), (13.0, -6.0), (13.0, 6.0), (9.0, 11.0), (-9.0, 11.0), (-13.0, 7.0)]
kp = [(KX + a, KY + b) for a, b in PLAN]
kule = hull(xy(kp, K, K + 9.0), xy([(KX + a * 0.85, KY + b * 0.85) for a, b in PLAN], K + 12.9, K + 13.0))
boyun = hull(box(KX - 7.0, KX + 6.0, KY - 5.0, KY + 5.0, K + 12.9, K + 15.0), box(KX - 6.0, KX + 5.0, KY - 4.0, KY + 4.0, K + 16.9, K + 17.0))
kule += boyun
# sag raf: nisangah
RZ = K + 8.0
raf = hull(box(KX - 7.0, KX + 7.0, KY - 21.0, KY - 9.0, RZ - 1.5, RZ),
           box(KX - 7.0, KX + 7.0, KY - 10.0, KY - 9.0, K + 0.0, K + 0.1))
kule += raf
k_oy, k_ek, k_koyu = [], [], []
# sol yan: 7.62 makineli kutusu
mg = hull(box(KX - 6.0, KX + 10.0, KY + 9.0, KY + 15.0, K + 5.0, K + 10.0), box(KX - 6.0, KX + 10.0, KY + 9.0, KY + 10.0, K, K + 0.1))
kule += mg
namlu = cylx(KX + 9.9, KX + 17.0, KY + 13.0, K + 7.5, 0.9, 16)
destek = hull(box(KX + 9.9, KX + 10.1, KY + 12.4, KY + 13.6, K, K + 7.5), box(KX + 16.9, KX + 17.0, KY + 12.4, KY + 13.6, K + 7.4, K + 7.5))
kule += namlu + destek
k_koyu.append(namlu + destek)
for s in (1, -1):
    k_oy.append(c_xz(cerceve(rect(KX - 8.0, K + 2.0, KX + 1.0, K + 7.0)), *sorted((KY + s * 10.6, KY + s * 13))) if s > 0 else
                Manifold())
d = cerceve(rect(KY - 6.0, K + 2.0, KY + 6.0, K + 8.0))
k_oy.append(c_yz(d, KX + 12.55, KX + 15))
k_oy.append(c_yz(d, KX - 15, KX - 12.55))
for y in (-7.0, 7.0):
    k_ek.append(cylz(KX - 9.0, KY + y, K + 12.9, K + 14.2, 1.4, seg=20))
    k_ek.append(box(KX + 6.5, KX + 9.0, KY + y - 1.0, KY + y + 1.0, K + 12.9, K + 14.0))
kule += union(k_ek)
kule -= union(k_oy)
kule_yuva = socket(CrossSection.circle(5.0, 64), 5.0).translate([KX, KY, K])
kule -= kule_yuva
J.append(Joint("kule: yuvarlak mil (doner)", "kule", "ust_govde", mil, kule_yuva, (0, 0, 1),
               CrossSection.circle(5.93, 64).extrude(4.4).translate([KX, KY, K + 0.6])))

# ------------------------------------------------------------ FIRLATICI: iki tup ve ara kopru, alti duz
FZ = K + 17.0
kopru = hull(box(KX - 7.0, KX + 7.0, KY - 7.0, KY + 7.0, FZ, FZ + 5.0), box(KX - 5.0, KX + 5.0, KY - 6.0, KY + 6.0, FZ + 6.9, FZ + 7.0))
fir = kopru
f_koyu, f_cam, f_oy = [], [], []
for s in (1, -1):
    yc = KY + s * 9.5
    kesit = cs([(yc - 3.0, FZ), (yc + 3.0, FZ), (yc + 4.0, FZ + 1.0), (yc + 4.0, FZ + 6.5),
                (yc + 2.0, FZ + 8.5), (yc - 2.0, FZ + 8.5), (yc - 4.0, FZ + 6.5), (yc - 4.0, FZ + 1.0)])
    tup = c_yz(kesit, KX - 15.0, KX + 25.0)
    for x in (KX - 15.0, KX - 8.0, KX + 9.0, KX + 23.0):                                # bant halkalari
        tup += c_yz(kesit.offset(0.45, JT) ^ rect(-60, FZ, 60, 200), x, x + 2.0)
    agiz = cylx(KX + 23.8, KX + 27, yc, FZ + 4.2, 2.8, 32)
    tup -= agiz
    f_cam.append(cylx(KX + 23.3, KX + 23.85, yc, FZ + 4.2, 2.8, 32))
    tup -= cylx(KX - 17, KX - 14.2, yc, FZ + 4.2, 2.4, 32)
    f_koyu.append(cylx(KX - 14.25, KX - 13.7, yc, FZ + 4.2, 2.4, 32))
    for k in range(4):                                                                  # kafes kol gozleri
        x = KX - 5.5 + 3.6 * k
        u = [(x, FZ + 1.6), (x + 3.0, FZ + 1.6), (x + 1.5, FZ + 5.8)] if k % 2 == 0 else [(x, FZ + 5.8), (x + 3.0, FZ + 5.8), (x + 1.5, FZ + 1.6)]
        g = xz(u, *sorted((yc + s * 3.3, yc + s * 6)))
        tup -= g
        f_koyu.append(xz(u, *sorted((yc + s * 2.8, yc + s * 3.35))))
    fir += tup
# komutan gorus kamerasi (koprunun ustunde)
kam = kesik(KX - 4.0, KX + 4.0, KY - 4.0, KY + 4.0, FZ + 6.9, FZ + 11.0, 0.8)
kam -= cylx(KX + 2.8, KX + 6, KY, FZ + 9.0, 1.3, 24)
f_cam.append(cylx(KX + 2.4, KX + 2.85, KY, FZ + 9.0, 1.3, 24))
fir += kam

D_F = d_sect(2.6, 1.6).rotate(90)
g = dik_gecme("firlatici: D pim", "firlatici", "kule", D_F, KX - 0.5, KY, FZ, boy=4.0)
J.append(g)
kule += g.pin
fir -= g.yuva

# ------------------------------------------------------------ NISANGAH (kulede)
NX, NY = KX, KY - 16.0
nis = hull(box(NX - 6.0, NX + 6.0, NY - 4.5, NY + 4.0, RZ, RZ + 7.0), box(NX - 5.0, NX + 5.0, NY - 3.5, NY + 3.0, RZ + 8.4, RZ + 8.5))
n_cam = []
for y, z, r in ((-1.8, 4.6, 1.9), (2.0, 5.6, 1.0), (2.0, 2.6, 0.9)):
    nis -= cylx(NX + 4.8, NX + 8, NY + y, RZ + z, r, 28)
    n_cam.append(cylx(NX + 4.3, NX + 4.85, NY + y, RZ + z, r, 28))
nis -= c_xz(cerceve(rect(NX - 4.0, RZ + 1.5, NX + 3.0, RZ + 6.0)), NY - 6, NY - 4.05)
nis += box(NX + 5.9, NX + 7.0, NY - 4.5, NY + 4.0, RZ + 6.9, RZ + 7.5) ^ hull(
    box(NX + 5.9, NX + 6.1, NY - 5, NY + 5, RZ + 5.8, RZ + 7.5), box(NX + 5.9, NX + 7.0, NY - 5, NY + 5, RZ + 6.9, RZ + 7.5))
g = dik_gecme("nisangah: D pim", "nisangah", "kule", d_sect(2.0, 1.3), NX, NY, RZ, boy=4.0)
J.append(g)
kule += g.pin
nis -= g.yuva

# ------------------------------------------------------------ govde gecmeleri
g = [dik_gecme("ust_govde: arka D pim", "ust_govde", "alt_govde", d_sect(4.0, 2.7).rotate(90), 36.0, 0, ZU),
     dik_gecme("ust_govde: on dikdortgen pim", "ust_govde", "alt_govde", d_sect(5.0, 3.2), 118.0, 0, ZU)]
J += g
for j in g:
    alt += j.pin
    ust -= j.yuva
for j in J:
    if j.es == "alt_govde" and j.parca.startswith("palet"):
        alt -= j.yuva
kule = union(p for p in kule.decompose() if p.volume() > 1)

# ------------------------------------------------------------ kamuflaj: yesil, kahverengi, koyu gri
KAHVE = [(20, 41, 32, 12, 9, 14), (76, 41, 48, 17, 13, 10), (132, 40, 30, 13, 10, 14), (34, -41, 42, 14, 9, 13),
         (96, -40, 27, 12, 9, 13), (145, -30, 36, 14, 14, 12), (22, 8, 58, 15, 15, 8), (116, -14, 56, 17, 13, 9),
         (46, 30, 58, 14, 12, 8), (88, -22, 68, 13, 11, 10), (94, 10, 82, 11, 14, 9), (150, 16, 28, 10, 16, 9),
         (60, 28, 16, 13, 8, 9), (112, -28, 10, 14, 8, 9), (6, -22, 44, 8, 15, 13), (4, 18, 34, 8, 12, 10)]
KOYU_L = [(52, 41, 34, 10, 10, 19), (108, 40, 46, 12, 15, 15), (10, -38, 52, 13, 13, 10), (68, -41, 40, 13, 12, 16),
          (122, -40, 42, 10, 10, 16), (142, 12, 46, 16, 11, 9), (42, -18, 58, 14, 13, 8), (96, 30, 58, 11, 11, 8),
          (66, -10, 74, 13, 13, 10), (84, 20, 66, 10, 10, 13), (34, -26, 26, 11, 10, 11), (14, 24, 16, 9, 9, 10),
          (86, -26, 16, 12, 9, 10), (4, 2, 46, 8, 11, 11)]


def lekeler(lst):
    def alan(x, y, z):
        en = 4.0
        for a, b, c, p, q, t in lst:
            u = (x - a) / p
            if -2 < u < 2:
                d = u * u + ((y - b) / q) ** 2 + ((z - c) / t) ** 2
                if d < en:
                    en = d
        return (1.0 - math.sqrt(en) + 0.2 * math.sin(0.23 * x + 0.17 * z + 1.0) * math.sin(0.21 * y - 0.19 * x)
                + 0.12 * math.sin(0.33 * z + 0.29 * y + 0.11 * x))
    return Manifold.level_set(alan, [-8, -48, 0, 168, 48, 100], 1.5)


kahve, koyu_leke = lekeler(KAHVE), lekeler(KOYU_L)


def boya(m, ozel, oluk=(), civ=(), ana="yesil"):
    out, kalan = {}, m
    for renk, hacim in ozel + [("oluk", union(oluk)), ("civata", union(civ))]:
        p = kalan ^ hacim
        out[renk] = out.get(renk, Manifold()) + p
        kalan -= p
    for renk, hacim in (("koyugri", koyu_leke), ("kahve", kahve - koyu_leke)):
        p = kalan ^ hacim
        out[renk] = p
        kalan -= p
    out[ana] = kalan
    return out


PARCALAR = {
    "alt_govde": (alt, boya(alt, [])),
    "palet_sol": (birim["palet_sol"], birim_renk["palet_sol"]),
    "palet_sag": (birim["palet_sag"], birim_renk["palet_sag"]),
    "ust_govde": (ust, boya(ust, [("cam", union(cam)), ("krem", union(krem)), ("kirmizi", union(kirmizi)), ("koyu", union(koyu) + mil)], oluk_u, civ_u)),
    "zirh_sol": (zirh_sol, boya(zirh_sol, [], civ=[civ_sol])),
    "zirh_sag": (zirh_sag, boya(zirh_sag, [("koyu", koyu_sag)], civ=[civ_sag])),
    "rampa": (rampa, boya(rampa, [("koyu", union(r_koyu))])),
    "dalga_kiran": (dalga, boya(dalga, [("koyu", union(d_koyu))], civ=d_civ)),
    "kule": (kule, boya(kule, [("koyu", union(k_koyu) + union(j.pin for j in J if j.es == "kule"))])),
    "firlatici": (fir, boya(fir, [("cam", union(f_cam)), ("koyu", union(f_koyu))])),
    "nisangah": (nis, boya(nis, [("cam", union(n_cam))])),
}
EGIM = [[GA / GL, 0, -GB / GL], [0, 1, 0], [GB / GL, 0, GA / GL]]
STL = {"01_alt_govde": (alt, DIK), "02_palet_sol": (birim["palet_sol"], YATIK(1)), "03_palet_sag": (birim["palet_sag"], YATIK(-1)),
       "04_ust_govde": (ust, DIK), "05_zirh_sol": (zirh_sol, [[1, 0, 0], [0, 0, -1], [0, 1, 0]]),
       "06_zirh_sag": (zirh_sag, [[1, 0, 0], [0, 0, 1], [0, -1, 0]]),
       "07_rampa": (rampa, [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]), "08_dalga_kiran": (dalga, EGIM),
       "09_kule": (kule, DIK), "10_firlatici": (fir, DIK), "11_nisangah": (nis, DIK)}

# ------------------------------------------------------------ stand
CUKUR, KAL = 1.0, 4.0
levha, kab = stand_levha(-6.0, 162.0, -52.0, 47.0, CUKUR, KAL, "KAPLAN STA")
iz = (birim["palet_sol"] ^ box(-10, 180, WIN - 0.5, WOUT + 0.5, -1, CUKUR)).bounding_box()
for s in (1, -1):
    levha -= box(iz[0] - 0.25, iz[3] + 0.25, *sorted((s * (WIN - 0.25), s * (WOUT + 0.25))), 0.0, 5.0)
STL["12_stand"] = (levha + kab, DIK)

n_x, n_z = GB / GL, GA / GL
M = {"ad": "kaplan_sta", "parcalar": PARCALAR, "stl": STL, "stand_renk": {"stand": levha, "beyaz": kab}, "stand_alt": CUKUR - KAL - 0.02,
     "merkez": [78, 0, 45],
     "explode": {"alt_govde": [0, 0, 0], "palet_sol": [0, 34, 0], "palet_sag": [0, -34, 0], "ust_govde": [0, 0, 34],
                 "zirh_sol": [0, 62, 34], "zirh_sag": [0, -62, 34], "rampa": [-36, 0, 34], "dalga_kiran": [30 * n_x + 14, 0, 34 + 30 * n_z],
                 "kule": [0, 0, 68], "firlatici": [0, 0, 94], "nisangah": [0, -22, 80]},
     "shots": [["render_34.png", [540, -350, 250], [80, 0, 46], 85, 0, [1600, 1200], 1, 0],
               ["render_yan.png", [80, -800, 45], [80, 0, 45], 0, 180, [1600, 1000], 0, 0],
               ["render_on.png", [800, 0, 46], [80, 0, 46], 0, 112, [1400, 1400], 0, 0],
               ["render_arka.png", [-800, 0, 46], [80, 0, 46], 0, 112, [1400, 1400], 0, 0],
               ["render_ust.png", [80, 0, 800], [80, 0, 0], 0, 180, [1600, 950], 0, 0],
               ["render_stand.png", [470, -390, 290], [78, -5, 34], 80, 0, [1600, 1200], 1, 1],
               ["render_detay_on.png", [370, 170, 160], [122, 4, 46], 100, 0, [1600, 1100], 1, 0],
               ["render_detay_ust.png", [-150, -200, 260], [55, 0, 56], 85, 0, [1600, 1200], 1, 0]],
     "parcalar_cam": [[600, -560, 470], [72, 0, 76], 82],
     "kesitler": [(["alt_govde", "ust_govde"], box(-20, 180, 0, 60, -5, 90), 0, [0, 0, 0]),
                  (["alt_govde", "palet_sol", "palet_sag", "ust_govde", "zirh_sol", "zirh_sag"], box(111.3, 112.7, -50, 50, -5, 70), 90, [235, 0, 0]),
                  (["ust_govde", "kule", "firlatici"], box(-20, 180, KY - 0.8, KY + 0.8, 40, 120), 0, [285, 0, 0])],
     "montaj_cam": [[215, -900, 50], [215, 0, 50], 450]}

if __name__ == "__main__":
    yaz(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__)), M)
