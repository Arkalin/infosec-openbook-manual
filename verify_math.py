"""Programmatic verification of all 18 exam-scope problems and reference tables."""
import math


def egcd_table(a: int, m: int):
    """Return extended Euclidean table rows for finding a^-1 mod m.
    Each row: (step, q, r, t) where r_i = s_i * m + t_i * a.
    """
    r_prev, r_cur = m, a % m
    t_prev, t_cur = 0, 1
    rows = [
        {"step": 0, "q": "—", "r": r_prev, "t": t_prev, "eq": f"初始：模数 m = {m}"},
        {"step": 1, "q": "—", "r": r_cur, "t": t_cur, "eq": f"初始：待求数 a = {a % m}"},
    ]
    step = 2
    while r_cur != 0:
        q, r_next = divmod(r_prev, r_cur)
        t_next = t_prev - q * t_cur
        rows.append({
            "step": step,
            "q": q,
            "r": r_next,
            "t": t_next,
            "eq": f"{r_prev} = {q} × {r_cur} + {r_next}",
            "t_expr": f"{t_prev} − {q} × ({t_cur}) = {t_next}" if t_cur < 0 else f"{t_prev} − {q} × {t_cur} = {t_next}",
        })
        r_prev, r_cur = r_cur, r_next
        t_prev, t_cur = t_cur, t_next
        step += 1
    assert r_prev == 1, f"No inverse for {a} mod {m}, gcd={r_prev}"
    inv = t_prev % m
    assert (a * inv) % m == 1
    return rows, t_prev, inv


def verify_all():
    # 2.3 Linear congruences
    assert (5 * 2) % 3 == 4 % 3
    assert (7 * 3) % 5 == 6 % 5
    assert (9 * 4) % 7 == 8 % 7

    # 2.12(a) gcd
    assert math.gcd(24140, 16762) == 34
    assert 24140 == 34 * 710 and 16762 == 34 * 493

    # 2.16(a) extended Euclidean
    rows, raw_t, inv = egcd_table(1234, 4321)
    assert raw_t == -1082 and inv == 3239
    assert 1234 * 3239 == 3996926 == 925 * 4321 + 1

    # 2.20 Fermat
    assert pow(3, 201, 11) == 3

    # 2.27(c) Euler totient
    phi_231 = sum(1 for k in range(1, 232) if math.gcd(k, 231) == 1)
    assert phi_231 == 120 and 231 == 3 * 7 * 11

    # 3.1 Affine valid a
    valid_a = [a for a in range(26) if math.gcd(a, 26) == 1]
    assert valid_a == [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]
    inv26 = {a: pow(a, -1, 26) for a in valid_a}
    assert inv26 == {1: 1, 3: 9, 5: 21, 7: 15, 9: 3, 11: 19, 15: 7, 17: 23, 19: 11, 21: 5, 23: 17, 25: 25}

    # 3.3 Affine frequency analysis
    assert (3 * 4 + 15) % 26 == 1   # e -> B
    assert (3 * 19 + 15) % 26 == 20 # t -> U
    assert (9 * (1 - 15)) % 26 == 4
    assert (9 * (20 - 15)) % 26 == 19
    assert (9 * (-15)) % 26 == 21

    # 3.10 Playfair matrices
    def pf_matrix(kw: str):
        seen = []
        for ch in (kw.upper().replace("J", "I") + "ABCDEFGHIKLMNOPQRSTUVWXYZ"):
            if ch.isalpha() and ch not in seen:
                seen.append(ch)
        assert len(seen) == 25
        return ["".join(seen[i:i+5]) for i in range(0, 25, 5)]
    assert pf_matrix("largest") == ["LARGE", "STBCD", "FHIKM", "NOPQU", "VWXYZ"]
    assert pf_matrix("occurrence") == ["OCURE", "NABDF", "GHIKL", "MPQST", "VWXYZ"]

    # 3.11(a) Playfair encryption
    grid = ["MFHIK", "UNOPQ", "ZVWXY", "ELARG", "DSTBC"]
    pos = {grid[r][c]: (r, c) for r in range(5) for c in range(5)}
    msg = "MUSTSEEYOUOVERCADOGANWESTCOMINGATONCE"
    assert len(msg) == 37
    pairs = [msg[i:i+2] for i in range(0, len(msg) - 1, 2)] + [msg[-1] + "X"]
    assert all(p[0] != p[1] for p in pairs)
    ct_pairs = []
    for a, b in pairs:
        r1, c1 = pos[a]
        r2, c2 = pos[b]
        if r1 == r2:
            ct_pairs.append(grid[r1][(c1 + 1) % 5] + grid[r2][(c2 + 1) % 5])
        elif c1 == c2:
            ct_pairs.append(grid[(r1 + 1) % 5][c1] + grid[(r2 + 1) % 5][c2])
        else:
            ct_pairs.append(grid[r1][c2] + grid[r2][c1])
    assert "".join(ct_pairs) == "UZTBDLGZPNNWLGTGTUEROVLDBDUHFPERHWQSRZ"

    # 3.18(a) 2x2 matrix mod 26 inverse
    A = [[2, 3], [1, 22]]
    det = (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % 26
    assert det == 15 and pow(15, -1, 26) == 7
    Ainv = [[(7 * 22) % 26, (7 * -3) % 26], [(7 * -1) % 26, (7 * 2) % 26]]
    assert Ainv == [[24, 5], [19, 14]]
    for X, Y in [(A, Ainv), (Ainv, A)]:
        prod = [[(X[r][0]*Y[0][c] + X[r][1]*Y[1][c]) % 26 for c in range(2)] for r in range(2)]
        assert prod == [[1, 0], [0, 1]]

    # 3.19 Vigenere
    pt = "EXPLANATION"
    key = "LEG"
    ct = "".join(chr((ord(pt[i]) - 65 + ord(key[i % 3]) - 65) % 26 + 65) for i in range(len(pt)))
    assert ct == "PBVWETLXOZR"

    # 9.2(a), (c) RSA
    assert pow(7, -1, 20) == 3 and pow(5, 7, 33) == 14 and pow(14, 3, 33) == 5
    assert pow(17, -1, 60) == 53 and pow(8, 17, 77) == 57 and pow(57, 53, 77) == 8

    # 9.3 RSA attack
    assert 35 == 5 * 7 and pow(5, -1, 24) == 5 and pow(10, 5, 35) == 5 and pow(5, 5, 35) == 10

    # 10.1 Diffie-Hellman
    assert pow(7, 5, 71) == 51 and pow(7, 12, 71) == 4
    assert pow(4, 5, 71) == 30 and pow(51, 12, 71) == 30

    # 10.6 ElGamal
    assert pow(3, 2, 71) == 9 and pow(7, 2, 71) == 49 and (30 * 9) % 71 == 57
    assert (57 * pow(9, -1, 71)) % 71 == 30
    assert pow(7, 3, 71) == 59 and pow(3, 3, 71) == 27 and (30 * 27) % 71 == 29
    assert (29 * pow(27, -1, 71)) % 71 == 30

    # 10.14 ECC E_11(1, 6), G=(2, 7)
    p, a_ec, b_ec = 11, 1, 6
    assert (4 * a_ec**3 + 27 * b_ec**2) % p == 8 != 0
    def on_curve(P):
        x, y = P
        return (y * y - (x**3 + a_ec * x + b_ec)) % p == 0
    def ec_add(P, Q):
        x1, y1 = P
        x2, y2 = Q
        if P == Q:
            lam = ((3 * x1 * x1 + a_ec) * pow(2 * y1, -1, p)) % p
        else:
            lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
        x3 = (lam * lam - x1 - x2) % p
        y3 = (lam * (x1 - x3) - y1) % p
        return (x3, y3), lam
    G = (2, 7)
    assert on_curve(G)
    G2, lam2 = ec_add(G, G)
    G3, lam3 = ec_add(G, G2)
    G4, _ = ec_add(G2, G2)
    assert G2 == (5, 2) and lam2 == 8 and on_curve(G2)
    assert G3 == (8, 3) and lam3 == 2 and on_curve(G3)
    assert G4 == (10, 2) and on_curve(G4)
    # P18 ECDH & ECC encryption/decryption worked examples on E_11(1, 6)
    K_ecdh, lam_ecdh = ec_add(G3, G3)  # 2 * PB = 2 * 3G = 6G
    assert K_ecdh == (7, 9) and lam_ecdh == 1 and on_curve(K_ecdh)
    G6_check, _ = ec_add(G2, G4)       # 3 * PA = 2G + 4G = 6G
    assert G6_check == K_ecdh
    Pm_ecc = (7, 9)
    C2_ecc, lam_c2 = ec_add(Pm_ecc, G4)  # Pm + k*PB = (7,9) + (10,2)
    assert C2_ecc == (8, 8) and lam_c2 == 5 and on_curve(C2_ecc)
    neg_kPB = (G4[0], (-G4[1]) % p)      # -(10,2) = (10,9)
    assert neg_kPB == (10, 9)
    Pm_rec, lam_rec = ec_add(C2_ecc, neg_kPB)
    assert Pm_rec == Pm_ecc and lam_rec == 6
    # P2 small-prime modular inverse table (mod 5..23)
    for sp in [5, 7, 11, 13, 17, 19, 23]:
        for a in range(1, sp):
            assert (a * pow(a, -1, sp)) % sp == 1

    # Extra handbook examples: phi(12)=4, primitive root 2 mod 13, 4x ≡ 2 (mod 6)
    assert sum(1 for k in range(1, 13) if math.gcd(k, 12) == 1) == 4
    assert 12 * (1 - 1/2) * (1 - 1/3) == 4
    assert pow(2, 6, 13) == 12 and pow(2, 4, 13) == 3
    assert len({pow(2, k, 13) for k in range(1, 13)}) == 12
    assert [x for x in range(6) if (4 * x) % 6 == 2] == [2, 5]

    # Added practical examples verification
    # Large negative mod: -12345 mod 77
    assert 12345 % 77 == 25 and (-12345) % 77 == 77 - 25 == 52
    # Affine (e, o) mod 13 inverse
    assert (5 * 8) % 13 == 1
    # Hill encrypt/decrypt "HI" with K=[[2,3],[1,22]], Kinv=[[24,5],[19,14]]
    P_hi = [7, 8]
    C_wp = [(P_hi[0]*2 + P_hi[1]*1) % 26, (P_hi[0]*3 + P_hi[1]*22) % 26]
    assert C_wp == [22, 15]
    assert [(C_wp[0]*24 + C_wp[1]*19) % 26, (C_wp[0]*5 + C_wp[1]*14) % 26] == P_hi
    # Vigenere decrypt "PBVW" with "LEGL"
    assert "".join(chr((ord(c) - ord(k)) % 26 + 65) for c, k in zip("PBVW", "LEGL")) == "EXPL"
    # Bezout s recovery from 2.16(a)
    assert (1 - 1234 * (-1082)) % 4321 == 0 and (1 - 1234 * (-1082)) // 4321 == 309
    # CRT: x ≡ 2 (mod 3), 3 (mod 5), 2 (mod 7)
    assert (2 * 35 * 2 + 3 * 21 * 1 + 2 * 15 * 1) % 105 == 23
    assert 23 % 3 == 2 and 23 % 5 == 3 and 23 % 7 == 2
    # RSA 9.2(c) table method for 17^-1 mod 60
    _, rsa_t, rsa_d = egcd_table(17, 60)
    assert rsa_t == -7 and rsa_d == 53
    # Euler theorem: 7^100 mod 15
    assert pow(7, 100, 15) == pow(7, 4, 15) == 1
    # RSA signature/verify with n=33, e=7, d=3, M=5
    assert pow(5, 3, 33) == 26 and pow(26, 7, 33) == 5
    # ECC all points on E_7(1, 1)
    assert (4 * 1**3 + 27 * 1**2) % 7 == 3 != 0
    e7_pts = [(x, y) for x in range(7) for y in range(7) if (y*y - (x**3 + x + 1)) % 7 == 0]
    assert e7_pts == [(0, 1), (0, 6), (2, 2), (2, 5)]
    # All primitive roots mod 7 and mod 13
    assert [g for g in range(2, 7) if len({pow(g, k, 7) for k in range(1, 7)}) == 6] == [3, 5]
    assert pow(3, 1, 7) == 3 and pow(3, 5, 7) == 5
    pr13 = sorted(pow(2, k, 13) for k in [1, 5, 7, 11])
    assert pr13 == [2, 6, 7, 11]
    assert [g for g in range(2, 13) if len({pow(g, k, 13) for k in range(1, 13)}) == 12] == pr13
    # DH MITM worked example (reusing 10.1: q=71, alpha=7, X_A=5 -> Y_A=51, X_B=12 -> Y_B=4)
    # Eve picks X_E1=3 (facing A), X_E2=2 (facing B)
    ye1, ye2 = pow(7, 3, 71), pow(7, 2, 71)
    assert ye1 == 59 and ye2 == 49
    assert pow(51, 3, 71) == 23 and pow(ye1, 5, 71) == 23
    assert pow(4, 2, 71) == 16 and pow(ye2, 12, 71) == 16
    # ElGamal decrypt example: q=19, alpha=2, X_B=5 -> Y_B=13, k=3, M=14 -> C=(8,16)
    assert pow(2, 5, 19) == 13
    assert pow(13, 3, 19) == 12 and pow(2, 3, 19) == 8 and (14 * 12) % 19 == 16
    assert pow(8, 5, 19) == 12 and pow(12, -1, 19) == 8 and (16 * 8) % 19 == 14
    # ElGamal k-reuse attack: M1=14, C2=16; M2=5, C2'=3 -> recover M2=5
    assert (5 * 12) % 19 == 3 and (14 * 3 * pow(16, -1, 19)) % 19 == 5

    print("ALL 18 PROBLEMS & EXTRA EXAMPLES VERIFIED 100% OK!")
    print("2.16(a) Table rows:")
    for r in rows:
        print(" ", r)


if __name__ == "__main__":
    verify_all()
