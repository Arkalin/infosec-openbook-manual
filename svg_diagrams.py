"""Crisp full-width inline vector SVG diagrams (unified 740-wide canvas)."""
import math


def _top_bar(x: float, y: float, w: float, h: float, r: float, fill: str) -> str:
    """SVG path with rounded top corners and crisp flat bottom corners (zero corner notches)."""
    return (
        f'<path d="M {x},{y+h} L {x},{y+r} Q {x},{y} {x+r},{y} '
        f'L {x+w-r},{y} Q {x+w},{y} {x+w},{y+r} L {x+w},{y+h} Z" fill="{fill}"/>'
    )


def _sub(text: str) -> str:
    return f'<tspan baseline-shift="-2.5" font-size="72%">{text}</tspan>'


def _sup(text: str) -> str:
    return f'<tspan baseline-shift="3.3" font-size="72%">{text}</tspan>'


def _sup_sub(base: str, sub: str) -> str:
    """Exponent with its own subscript, e.g., X_B in α^{X_B}."""
    return (
        f'<tspan baseline-shift="3.6" font-size="72%">{base}</tspan>'
        f'<tspan baseline-shift="1.4" font-size="56%">{sub}</tspan>'
    )


MODULES = [
    {"id": "m0", "num": "00", "short": "速查", "name": "速查目录与工具卡", "color": "#1E293B", "light": "#F1F5F9"},
    {"id": "m1", "num": "01", "short": "古典", "name": "古典密码学", "color": "#0F766E", "light": "#F0FDFA"},
    {"id": "m2", "num": "02", "short": "模逆", "name": "模逆与数论基础", "color": "#1D4ED8", "light": "#EFF6FF"},
    {"id": "m3", "num": "03", "short": "RSA",  "name": "RSA 算法", "color": "#6D28D9", "light": "#F5F3FF"},
    {"id": "m4", "num": "04", "short": "椭圆", "name": "椭圆曲线计算", "color": "#B91C1C", "light": "#FEF2F2"},
    {"id": "m5", "num": "05", "short": "DH",   "name": "Diffie–Hellman", "color": "#B45309", "light": "#FFFBEB"},
    {"id": "m6", "num": "06", "short": "公钥", "name": "ElGamal 与总索引", "color": "#15803D", "light": "#F0FDF4"},
]


def svg_mod_clock() -> str:
    """Visual clock diagram explaining mod 26 arithmetic (concentric non-overlapping arcs)."""
    cx, cy, r_out, r_num = 148, 108, 82, 68
    ticks = []
    for k in range(26):
        ang = -math.pi / 2 + 2 * math.pi * k / 26
        x1 = cx + r_out * math.cos(ang)
        y1 = cy + r_out * math.sin(ang)
        x2 = cx + (r_out - 5) * math.cos(ang)
        y2 = cy + (r_out - 5) * math.sin(ang)
        xn = cx + r_num * math.cos(ang)
        yn = cy + r_num * math.sin(ang) + 3.0
        highlight = k in (0, 1, 15, 23)
        fill = "#0F766E" if k in (0, 1, 23) else ("#B91C1C" if k == 15 else "#475569")
        fw = "700" if highlight else "400"
        fs = "9.2" if highlight else "7.8"
        if highlight:
            bg = "#CCFBF1" if k != 15 else "#FEE2E2"
            ticks.append(f'<circle cx="{xn:.1f}" cy="{yn-3.0:.1f}" r="7.3" fill="{bg}" stroke="{fill}" stroke-width="1.1"/>')
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#CBD5E1" stroke-width="0.9"/>')
        ticks.append(f'<text x="{xn:.1f}" y="{yn:.1f}" text-anchor="middle" font-size="{fs}" font-weight="{fw}" fill="{fill}" font-family="Menlo, monospace">{k}</text>')

    # Concentric exterior track 1: +4 clockwise from k=23 to k=1 (r=90 > r_out=82)
    r_pos = 90
    a_p1 = -math.pi / 2 + 2 * math.pi * 23 / 26
    a_p2 = -math.pi / 2 + 2 * math.pi * 1 / 26
    px1, py1 = cx + r_pos * math.cos(a_p1), cy + r_pos * math.sin(a_p1)
    px2, py2 = cx + r_pos * math.cos(a_p2), cy + r_pos * math.sin(a_p2)

    # Concentric exterior track 2: -11 counter-clockwise from k=0 (slightly left) to k=15 (r=98)
    r_neg = 98
    a_n1 = -math.pi / 2 - 0.14
    a_n2 = -math.pi / 2 + 2 * math.pi * 15 / 26
    nx1, ny1 = cx + r_neg * math.cos(a_n1), cy + r_neg * math.sin(a_n1)
    nx2, ny2 = cx + r_neg * math.cos(a_n2), cy + r_neg * math.sin(a_n2)

    return f'''
<svg viewBox="0 0 740 206" class="diagram">
  <defs>
    <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
    <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#B91C1C"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="204" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>
  <!-- Left: Mod 26 Clock -->
  <circle cx="{cx}" cy="{cy}" r="{r_out}" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.4"/>
  {"".join(ticks)}
  <!-- Positive wrap arc (outer track r=90) -->
  <path d="M {px1:.1f} {py1:.1f} A {r_pos} {r_pos} 0 0 1 {px2:.1f} {py2:.1f}" fill="none" stroke="#0F766E" stroke-width="2.2" marker-end="url(#arr-teal)"/>
  <text x="16" y="21" font-size="9.5" font-weight="700" fill="#0F766E">+4 顺时针绕过 0</text>
  <!-- Negative wrap arc (outer track r=98, strictly separated from teal arc) -->
  <path d="M {nx1:.1f} {ny1:.1f} A {r_neg} {r_neg} 0 0 0 {nx2:.1f} {ny2:.1f}" fill="none" stroke="#B91C1C" stroke-width="2" stroke-dasharray="4,3" marker-end="url(#arr-red)"/>
  <text x="24" y="110" text-anchor="middle" font-size="9.5" font-weight="700" fill="#B91C1C">−11</text>
  <text x="24" y="123" text-anchor="middle" font-size="8.6" fill="#B91C1C">逆时针</text>
  <text x="{cx}" y="{cy+2}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1E293B">mod 26</text>
  <text x="{cx}" y="{cy+16}" text-anchor="middle" font-size="8.6" fill="#64748B">26 格时钟</text>

  <!-- Right: Plain-language rules -->
  <g transform="translate(274, 12)">
    <text x="0" y="13" font-size="11.5" font-weight="700" fill="#0F766E">取模运算（mod n）基本规则</text>
    <rect x="0" y="22" width="452" height="50" rx="6" fill="#F0FDFA" stroke="#5EEAD4" stroke-width="1"/>
    <text x="11" y="39" font-size="10.2" font-weight="700" fill="#0F766E">① 正数超出范围：减去 n 的整数倍</text>
    <text x="11" y="54" font-size="9.6" fill="#334155">例：23 + 4 = 27，顺时针绕过 26 落到 1，故 27 mod 26 = 1。</text>
    <text x="11" y="66" font-size="9" fill="#64748B">余数恒落在 0 ~ n−1 之间（mod 26 对应 0 ~ 25）。</text>

    <rect x="0" y="79" width="452" height="52" rx="6" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1"/>
    <text x="11" y="96" font-size="10.2" font-weight="700" fill="#B91C1C">② 结果为负数：加 n 的整数倍化正</text>
    <text x="11" y="111" font-size="9.6" fill="#334155">例：−11 mod 26 = −11 + 26 = 15；  −31 mod 11 = −31 + 33 = 2。</text>
    <text x="11" y="124" font-size="9" fill="#B91C1C" font-weight="700">规范：最终余数不保留负号，必须化成 0 ~ n−1。</text>

    <rect x="0" y="138" width="452" height="44" rx="6" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="11" y="155" font-size="10.2" font-weight="700" fill="#1D4ED8">③ 同余符号 ≡：除以 n 所得余数相同</text>
    <text x="11" y="172" font-size="9.6" fill="#334155">a ≡ b (mod n) ⟺ (a − b) 能被 n 整除（如 27 ≡ 1 (mod 26)）。</text>
  </g>
</svg>'''


def svg_affine_pipeline() -> str:
    """Affine cipher encrypt/decrypt bidirectional visual pipeline (full 740 width)."""
    a_inv = f'a{_sup("−1")}'
    return f'''
<svg viewBox="0 0 740 156" class="diagram">
  <defs>
    <marker id="af-t" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#0F766E"/>
    </marker>
    <marker id="af-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#1D4ED8"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="154" rx="8" fill="#F8FAFC" stroke="#CBD5E1"/>

  <!-- Encrypt row -->
  <text x="16" y="34" font-size="11" font-weight="700" fill="#0F766E">加密方向</text>
  <rect x="82" y="13" width="88" height="35" rx="6" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.5"/>
  <text x="126" y="29" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1E293B">明文字母</text>
  <text x="126" y="42" text-anchor="middle" font-size="9" fill="#64748B">编号 p (0~25)</text>

  <line x1="170" y1="30.5" x2="204" y2="30.5" stroke="#0F766E" stroke-width="1.8" marker-end="url(#af-t)"/>

  <rect x="208" y="13" width="128" height="35" rx="6" fill="#CCFBF1" stroke="#0F766E" stroke-width="1.2"/>
  <text x="272" y="29" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0F766E">① 乘以密钥 a</text>
  <text x="272" y="42" text-anchor="middle" font-size="9" fill="#0F766E">要求 gcd(a, 26) = 1</text>

  <line x1="336" y1="30.5" x2="370" y2="30.5" stroke="#0F766E" stroke-width="1.8" marker-end="url(#af-t)"/>

  <rect x="374" y="13" width="112" height="35" rx="6" fill="#CCFBF1" stroke="#0F766E" stroke-width="1.2"/>
  <text x="430" y="29" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0F766E">② 加上平移 b</text>
  <text x="430" y="42" text-anchor="middle" font-size="9" fill="#0F766E">b 可任取 0~25</text>

  <line x1="486" y1="30.5" x2="518" y2="30.5" stroke="#0F766E" stroke-width="1.8" marker-end="url(#af-t)"/>

  <rect x="522" y="13" width="72" height="35" rx="6" fill="#0F766E"/>
  <text x="558" y="34" text-anchor="middle" font-size="10.8" font-weight="700" fill="#FFFFFF">mod 26</text>

  <line x1="594" y1="30.5" x2="624" y2="30.5" stroke="#0F766E" stroke-width="1.8" marker-end="url(#af-t)"/>

  <rect x="628" y="13" width="98" height="35" rx="6" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.5"/>
  <text x="677" y="29" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0F766E">密文 C</text>
  <text x="677" y="42" text-anchor="middle" font-size="9" fill="#64748B">(ap + b) mod 26</text>

  <!-- Divider -->
  <line x1="16" y1="64" x2="724" y2="64" stroke="#E2E8F0" stroke-dasharray="4,3"/>

  <!-- Decrypt row -->
  <text x="16" y="100" font-size="11" font-weight="700" fill="#1D4ED8">解密方向</text>
  <rect x="82" y="78" width="88" height="35" rx="6" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1.5"/>
  <text x="126" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D4ED8">密文字母</text>
  <text x="126" y="107" text-anchor="middle" font-size="9" fill="#64748B">编号 C (0~25)</text>

  <line x1="170" y1="95.5" x2="204" y2="95.5" stroke="#1D4ED8" stroke-width="1.8" marker-end="url(#af-b)"/>

  <rect x="208" y="78" width="112" height="35" rx="6" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="264" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D4ED8">① 先减 b</text>
  <text x="264" y="107" text-anchor="middle" font-size="9" fill="#1D4ED8">算出 (C − b)</text>

  <line x1="320" y1="95.5" x2="350" y2="95.5" stroke="#1D4ED8" stroke-width="1.8" marker-end="url(#af-b)"/>

  <rect x="354" y="78" width="136" height="35" rx="6" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.2"/>
  <text x="422" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D4ED8">② 再乘逆元 {a_inv}</text>
  <text x="422" y="107" text-anchor="middle" font-size="9" fill="#1D4ED8">查 P{{{{P:sec-tools}}}}·表2 模26逆元</text>

  <line x1="490" y1="95.5" x2="518" y2="95.5" stroke="#1D4ED8" stroke-width="1.8" marker-end="url(#af-b)"/>

  <rect x="522" y="78" width="72" height="35" rx="6" fill="#1D4ED8"/>
  <text x="558" y="99" text-anchor="middle" font-size="10.8" font-weight="700" fill="#FFFFFF">mod 26</text>

  <line x1="594" y1="95.5" x2="624" y2="95.5" stroke="#1D4ED8" stroke-width="1.8" marker-end="url(#af-b)"/>

  <rect x="628" y="78" width="98" height="35" rx="6" fill="#FFFFFF" stroke="#1D4ED8" stroke-width="1.5"/>
  <text x="677" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1E293B">原明文 p</text>
  <text x="677" y="107" text-anchor="middle" font-size="8.8" fill="#64748B">{a_inv}(C−b) mod 26</text>

  <!-- Bottom note -->
  <rect x="82" y="122" width="644" height="23" rx="4.5" fill="#FEF3C7" stroke="#F59E0B" stroke-width="0.9"/>
  <text x="404" y="137" text-anchor="middle" font-size="9.5" font-weight="700" fill="#92400E">顺序：加密先乘 a 再加 b；解密先减 b 再乘模 26 逆元 {a_inv}（不可做普通除法）。</text>
</svg>'''


def svg_playfair_split() -> str:
    """Playfair digraph splitting flowchart highlighting the same-pair vs cross-pair trap."""
    return '''
<svg viewBox="0 0 740 150" class="diagram">
  <defs>
    <marker id="pf-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#0F766E"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="148" rx="8" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="16" y="21" font-size="10.8" font-weight="700" fill="#0F766E">明文两两分组规则</text>

  <!-- Step flow top -->
  <rect x="14" y="29" width="158" height="36" rx="5.5" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.2"/>
  <text x="93" y="44" text-anchor="middle" font-size="9.8" font-weight="700" fill="#1E293B">① 清理原文</text>
  <text x="93" y="58" text-anchor="middle" font-size="8.6" fill="#64748B">去空格标点·大写·J→I</text>
  <line x1="172" y1="47" x2="196" y2="47" stroke="#0F766E" stroke-width="1.6" marker-end="url(#pf-a)"/>

  <rect x="200" y="29" width="174" height="36" rx="5.5" fill="#CCFBF1" stroke="#0F766E" stroke-width="1.2"/>
  <text x="287" y="44" text-anchor="middle" font-size="9.8" font-weight="700" fill="#0F766E">② 从左往右每 2 个切组</text>
  <text x="287" y="58" text-anchor="middle" font-size="8.6" fill="#0F766E">检查组内两字母是否相同</text>
  <line x1="374" y1="47" x2="398" y2="47" stroke="#0F766E" stroke-width="1.6" marker-end="url(#pf-a)"/>

  <rect x="402" y="29" width="166" height="36" rx="5.5" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.2"/>
  <text x="485" y="44" text-anchor="middle" font-size="9.8" font-weight="700" fill="#B91C1C">③ 同组相同 → 插入 X</text>
  <text x="485" y="58" text-anchor="middle" font-size="8.6" fill="#B91C1C">第二个字母顺延至下一组</text>
  <line x1="568" y1="47" x2="592" y2="47" stroke="#0F766E" stroke-width="1.6" marker-end="url(#pf-a)"/>

  <rect x="596" y="29" width="130" height="36" rx="5.5" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.2"/>
  <text x="661" y="44" text-anchor="middle" font-size="9.8" font-weight="700" fill="#1E293B">④ 末尾落单</text>
  <text x="661" y="58" text-anchor="middle" font-size="8.4" fill="#64748B">末尾补 X（落单X改补Q）</text>

  <!-- Comparison bottom -->
  <rect x="14" y="75" width="350" height="63" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="1.2"/>
  <text x="26" y="93" font-size="10" font-weight="700" fill="#047857">跨组相同不插 X：MUST SEE（取前 7 字母示范）</text>
  <text x="26" y="111" font-size="11" font-family="Menlo, monospace" font-weight="700" fill="#1E293B">MU | ST | SE | EX</text>
  <text x="26" y="128" font-size="9" fill="#065F46">两个 S、两个 E 分别跨组，均不插 X；末尾单字 E 补 X。</text>

  <rect x="376" y="75" width="350" height="63" rx="6" fill="#FEF2F2" stroke="#EF4444" stroke-width="1.2"/>
  <text x="388" y="93" font-size="10" font-weight="700" fill="#B91C1C">同组相同插 X：BALLOON</text>
  <text x="388" y="111" font-size="11" font-family="Menlo, monospace" font-weight="700" fill="#1E293B">BA | <tspan fill="#DC2626">LX</tspan> | LO | ON</text>
  <text x="388" y="128" font-size="9" fill="#991B1B">第 2 组切出 LL（同组相同）→ 插入 X 变 LX，后面顺延重切。</text>
</svg>'''


def svg_playfair_rules() -> str:
    """Three mini 5x5 Playfair grids (with 1~5 indices & zero-overlap exterior wrap arrows)."""
    grid = ["MFHIK", "UNOPQ", "ZVWXY", "ELARG", "DSTBC"]
    cs = 24
    gx, gy = 48, 39  # Grid spans x=48..168, y=39..159 inside a 228x198 panel

    def draw_mini_grid(ox, title, subtitle, color, light, highlights, overlays):
        out = [f'<g transform="translate({ox}, 8)">']
        out.append(f'<rect x="0" y="0" width="228" height="196" rx="7" fill="#FFFFFF" stroke="{color}" stroke-width="1.2"/>')
        out.append(f'<text x="114" y="16" text-anchor="middle" font-size="10.2" font-weight="700" fill="{color}">{title}</text>')
        # Subtle 1~5 col & row coordinate headers
        for i in range(5):
            out.append(f'<text x="{gx + i*cs + cs/2}" y="{gy - 4.5}" text-anchor="middle" font-size="7.6" font-weight="700" fill="#94A3B8" font-family="Menlo, monospace">{i+1}</text>')
            out.append(f'<text x="{gx - 9}" y="{gy + i*cs + cs/2 + 2.8}" text-anchor="middle" font-size="7.6" font-weight="700" fill="#94A3B8" font-family="Menlo, monospace">{i+1}</text>')
        # 5x5 cells
        for r in range(5):
            for c in range(5):
                ch = "I/J" if grid[r][c] == "I" else grid[r][c]
                bg, tc, fw, st, sw = "#FFFFFF", "#64748B", "400", "#E2E8F0", "0.8"
                if (r, c) in highlights:
                    role = highlights[(r, c)]
                    if role == "src":
                        bg, tc, fw, st, sw = light, color, "700", color, "1.5"
                    elif role == "dst":
                        bg, tc, fw, st, sw = color, "#FFFFFF", "700", color, "1.5"
                out.append(f'<rect x="{gx + c*cs}" y="{gy + r*cs}" width="{cs}" height="{cs}" fill="{bg}" stroke="{st}" stroke-width="{sw}"/>')
                fs = "7.6" if ch == "I/J" else "9.6"
                out.append(f'<text x="{gx + c*cs + cs/2}" y="{gy + r*cs + cs/2 + 3.3}" text-anchor="middle" font-size="{fs}" font-weight="{fw}" fill="{tc}" font-family="Menlo, monospace">{ch}</text>')
        out.extend(overlays)
        out.append(f'<text x="114" y="188" text-anchor="middle" font-size="8.7" font-weight="700" fill="#334155">{subtitle}</text>')
        out.append('</g>')
        return "".join(out)

    # Rule 1: Same Row (Bottom row 5: TC -> BD — exterior bottom arc sits cleanly at y=168, 20px above subtitle y=188!)
    g1 = draw_mini_grid(
        14,
        "规则① 同行：各向右移 1 格",
        "例: TC → BD（第 5 行循环回最左）",
        "#0F766E", "#CCFBF1",
        {(4, 2): "src", (4, 4): "src", (4, 3): "dst", (4, 0): "dst"},
        [
            f'<line x1="{gx + 2*cs + 18}" y1="{gy + 4.5*cs}" x2="{gx + 3*cs + 5}" y2="{gy + 4.5*cs}" stroke="#FFFFFF" stroke-width="3.2"/>',
            f'<line x1="{gx + 2*cs + 18}" y1="{gy + 4.5*cs}" x2="{gx + 3*cs + 5}" y2="{gy + 4.5*cs}" stroke="#0F766E" stroke-width="1.8" marker-end="url(#pfr-t)"/>',
            f'<path d="M {gx + 4.5*cs} {gy + 5*cs + 1} L {gx + 4.5*cs} {gy + 5*cs + 6.5} Q {gx + 4.5*cs} {gy + 5*cs + 10} {gx + 4.5*cs - 4} {gy + 5*cs + 10} '
            f'L {gx + 0.5*cs + 4} {gy + 5*cs + 10} Q {gx + 0.5*cs} {gy + 5*cs + 10} {gx + 0.5*cs} {gy + 5*cs + 6.5} L {gx + 0.5*cs} {gy + 5*cs + 2.5}" '
            f'fill="none" stroke="#0F766E" stroke-width="1.6" stroke-dasharray="3.5,2" marker-end="url(#pfr-t)"/>',
        ]
    )

    # Rule 2: Same Col (Col 3: TO -> HW — exterior right wrap sits at y=168 below grid & y=24 above col numbers!)
    g2 = draw_mini_grid(
        256,
        "规则② 同列：各向下移 1 格",
        "例: TO → HW（第 3 列循环回最上）",
        "#1D4ED8", "#DBEAFE",
        {(1, 2): "src", (4, 2): "src", (2, 2): "dst", (0, 2): "dst"},
        [
            f'<line x1="{gx + 2.5*cs}" y1="{gy + 1*cs + 18}" x2="{gx + 2.5*cs}" y2="{gy + 2*cs + 5}" stroke="#FFFFFF" stroke-width="3.2"/>',
            f'<line x1="{gx + 2.5*cs}" y1="{gy + 1*cs + 18}" x2="{gx + 2.5*cs}" y2="{gy + 2*cs + 5}" stroke="#1D4ED8" stroke-width="1.8" marker-end="url(#pfr-b)"/>',
            f'<path d="M {gx + 2.5*cs} {gy + 5*cs + 1} L {gx + 2.5*cs} {gy + 5*cs + 10} L {gx + 5*cs + 15} {gy + 5*cs + 10} '
            f'L {gx + 5*cs + 15} {gy - 15} L {gx + 2.86*cs} {gy - 15} L {gx + 2.86*cs} {gy - 2}" '
            f'fill="none" stroke="#1D4ED8" stroke-width="1.6" stroke-dasharray="3.5,2" marker-end="url(#pfr-b)"/>',
            f'<text x="{gx + 5*cs + 21}" y="{gy + 2.5*cs + 3}" font-size="7.8" font-weight="700" fill="#1D4ED8">循环</text>',
        ]
    )

    # Rule 3: Rectangle (SE -> DL)
    g3 = draw_mini_grid(
        498,
        "规则③ 不同行列：矩形换列",
        "例: SE → DL（保原行·换对方列）",
        "#B91C1C", "#FEE2E2",
        {(4, 1): "src", (3, 0): "src", (4, 0): "dst", (3, 1): "dst"},
        [
            f'<rect x="{gx - 1.5}" y="{gy + 3*cs - 1.5}" width="{2*cs + 3}" height="{2*cs + 3}" fill="none" stroke="#B91C1C" stroke-width="1.5" stroke-dasharray="3.5,2"/>',
            f'<line x1="{gx + 18}" y1="{gy + 3.5*cs}" x2="{gx + cs + 5}" y2="{gy + 3.5*cs}" stroke="#FFFFFF" stroke-width="3.2"/>',
            f'<line x1="{gx + 18}" y1="{gy + 3.5*cs}" x2="{gx + cs + 5}" y2="{gy + 3.5*cs}" stroke="#B91C1C" stroke-width="1.8" marker-end="url(#pfr-r)"/>',
            f'<line x1="{gx + cs + 6}" y1="{gy + 4.5*cs}" x2="{gx + 19}" y2="{gy + 4.5*cs}" stroke="#FFFFFF" stroke-width="3.2"/>',
            f'<line x1="{gx + cs + 6}" y1="{gy + 4.5*cs}" x2="{gx + 19}" y2="{gy + 4.5*cs}" stroke="#B91C1C" stroke-width="1.8" marker-end="url(#pfr-r)"/>',
        ]
    )

    return f'''
<svg viewBox="0 0 740 226" class="diagram">
  <defs>
    <marker id="pfr-t" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#0F766E"/>
    </marker>
    <marker id="pfr-b" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#1D4ED8"/>
    </marker>
    <marker id="pfr-r" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#B91C1C"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="224" rx="8" fill="#F8FAFC" stroke="#CBD5E1"/>
  {g1}{g2}{g3}
  <text x="370" y="217" text-anchor="middle" font-size="9.5" fill="#475569">
    图例：浅底框 = 明文两字母，深底白字 = 密文两字母（行列号 1~5 对应 P{{{{P:p-3-11}}}} 坐标）  |  <tspan font-weight="700" fill="#0F766E">若考解密</tspan>：同行改「左移」、同列改「上移」、矩形规则不变！
  </text>
</svg>'''


def svg_hill_matrix() -> str:
    """Visual 4-step mnemonic for 2x2 matrix inverse mod 26 (full 740 width)."""
    d_inv = f'Δ{_sup("−1")}'
    a_inv = f'A{_sup("−1")}'
    return f'''
<svg viewBox="0 0 740 154" class="diagram">
  <defs>
    <marker id="hm-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#0F766E"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="152" rx="8" fill="#F8FAFC" stroke="#CBD5E1"/>

  <!-- Box 1: Original Matrix -->
  <g transform="translate(14, 15)">
    <rect x="0" y="0" width="148" height="122" rx="6" fill="#FFFFFF" stroke="#94A3B8"/>
    <text x="74" y="19" text-anchor="middle" font-size="10.2" font-weight="700" fill="#1E293B">原二阶矩阵 A</text>
    <path d="M 42 33 Q 33 61 42 89" fill="none" stroke="#1E293B" stroke-width="1.8"/>
    <path d="M 106 33 Q 115 61 106 89" fill="none" stroke="#1E293B" stroke-width="1.8"/>
    <text x="57" y="55" text-anchor="middle" font-size="14.5" font-style="italic" font-weight="700" fill="#0F766E" font-family="STIX Two Text, Georgia, serif">a</text>
    <text x="91" y="55" text-anchor="middle" font-size="14.5" font-style="italic" font-weight="700" fill="#B91C1C" font-family="STIX Two Text, Georgia, serif">b</text>
    <text x="57" y="81" text-anchor="middle" font-size="14.5" font-style="italic" font-weight="700" fill="#B91C1C" font-family="STIX Two Text, Georgia, serif">c</text>
    <text x="91" y="81" text-anchor="middle" font-size="14.5" font-style="italic" font-weight="700" fill="#0F766E" font-family="STIX Two Text, Georgia, serif">d</text>
    <text x="74" y="110" text-anchor="middle" font-size="9" fill="#475569">例: a=2, b=3, c=1, d=22</text>
  </g>
  <line x1="164" y1="76" x2="188" y2="76" stroke="#0F766E" stroke-width="1.8" marker-end="url(#hm-a)"/>

  <!-- Box 2: Determinant & Inverse -->
  <g transform="translate(192, 15)">
    <rect x="0" y="0" width="168" height="122" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.2"/>
    <text x="84" y="19" text-anchor="middle" font-size="10.2" font-weight="700" fill="#0F766E">① 算行列式 &amp; 查逆元</text>
    <text x="84" y="43" text-anchor="middle" font-size="11.2" font-weight="700" fill="#1E293B">Δ = (ad − bc) mod 26</text>
    <rect x="12" y="53" width="144" height="24" rx="4" fill="#FEF2F2" stroke="#FCA5A5"/>
    <text x="84" y="69" text-anchor="middle" font-size="9.4" font-weight="700" fill="#B91C1C">必检：gcd(Δ, 26) = 1</text>
    <text x="84" y="94" text-anchor="middle" font-size="9.5" fill="#0F766E">查 P{{{{P:sec-tools}}}}·表2 模26逆元</text>
    <text x="84" y="111" text-anchor="middle" font-size="10.6" font-weight="700" fill="#1D4ED8">得 {d_inv}（如 15{_sup("−1")} = 7）</text>
  </g>
  <line x1="362" y1="76" x2="386" y2="76" stroke="#0F766E" stroke-width="1.8" marker-end="url(#hm-a)"/>

  <!-- Box 3: Adjugate mnemonic -->
  <g transform="translate(390, 15)">
    <rect x="0" y="0" width="164" height="122" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.2"/>
    <text x="82" y="19" text-anchor="middle" font-size="10.2" font-weight="700" fill="#B45309">② 伴随矩阵口诀</text>
    <path d="M 40 33 Q 31 59 40 85" fill="none" stroke="#1E293B" stroke-width="1.8"/>
    <path d="M 124 33 Q 133 59 124 85" fill="none" stroke="#1E293B" stroke-width="1.8"/>
    <text x="58" y="53" text-anchor="middle" font-size="14.5" font-style="italic" font-weight="700" fill="#0F766E" font-family="STIX Two Text, Georgia, serif">d</text>
    <text x="104" y="53" text-anchor="middle" font-size="14.5" font-style="italic" font-weight="700" fill="#B91C1C" font-family="STIX Two Text, Georgia, serif">−b</text>
    <text x="58" y="77" text-anchor="middle" font-size="14.5" font-style="italic" font-weight="700" fill="#B91C1C" font-family="STIX Two Text, Georgia, serif">−c</text>
    <text x="104" y="77" text-anchor="middle" font-size="14.5" font-style="italic" font-weight="700" fill="#0F766E" font-family="STIX Two Text, Georgia, serif">a</text>
    <text x="82" y="100" text-anchor="middle" font-size="9.2" font-weight="700" fill="#0F766E">主对角(a, d) 互换位置</text>
    <text x="82" y="114" text-anchor="middle" font-size="9.2" font-weight="700" fill="#B91C1C">副对角(b, c) 全部变号</text>
  </g>
  <line x1="556" y1="76" x2="580" y2="76" stroke="#0F766E" stroke-width="1.8" marker-end="url(#hm-a)"/>

  <!-- Box 4: Multiply & Verify -->
  <g transform="translate(584, 15)">
    <rect x="0" y="0" width="142" height="122" rx="6" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.2"/>
    <text x="71" y="19" text-anchor="middle" font-size="10.2" font-weight="700" fill="#1D4ED8">③ 乘 {d_inv} 取模</text>
    <text x="71" y="42" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1E293B">{a_inv} ≡ {d_inv}·adj(A)</text>
    <text x="71" y="57" text-anchor="middle" font-size="9.5" fill="#475569">4 个数各自 mod 26</text>
    <text x="71" y="72" text-anchor="middle" font-size="9.2" fill="#B91C1C">负数加 26 化正</text>
    <rect x="9" y="83" width="124" height="30" rx="4.5" fill="#1D4ED8"/>
    <text x="71" y="96" text-anchor="middle" font-size="9" font-weight="700" fill="#FFFFFF">④ 验算：A·{a_inv} ≡ I</text>
    <text x="71" y="108" text-anchor="middle" font-size="8" fill="#DBEAFE">MENU 4 (P{{{{P:sec-calc}}}}·操作⑥)</text>
  </g>
</svg>'''


def svg_vigenere_strip() -> str:
    """Visual strip aligning plaintext, repeating keyword, and mod 26 sum (full 740 width)."""
    pt = "EXPLANATION"
    kw = "LEGLEGLEGLE"
    ct = "PBVWETLXOZR"
    cw = 54
    ox = 132
    cells = []
    for i in range(11):
        x = ox + i * cw
        pv = ord(pt[i]) - 65
        kv = ord(kw[i]) - 65
        sv = pv + kv
        cv = sv % 26
        wrap = sv >= 26
        # Plaintext cell
        cells.append(f'<rect x="{x}" y="13" width="{cw-4}" height="32" rx="4" fill="#FFFFFF" stroke="#94A3B8"/>')
        cells.append(f'<text x="{x+cw/2-2}" y="27" text-anchor="middle" font-size="11.2" font-weight="700" fill="#1E293B" font-family="Menlo, monospace">{pt[i]}</text>')
        cells.append(f'<text x="{x+cw/2-2}" y="40" text-anchor="middle" font-size="8.6" fill="#64748B">{pv}</text>')
        # Key cell
        kbg = "#CCFBF1" if i % 3 == 0 else ("#E0F2FE" if i % 3 == 1 else "#FEF3C7")
        cells.append(f'<rect x="{x}" y="51" width="{cw-4}" height="32" rx="4" fill="{kbg}" stroke="#CBD5E1"/>')
        cells.append(f'<text x="{x+cw/2-2}" y="65" text-anchor="middle" font-size="11.2" font-weight="700" fill="#0F766E" font-family="Menlo, monospace">{kw[i]}</text>')
        cells.append(f'<text x="{x+cw/2-2}" y="78" text-anchor="middle" font-size="8.6" fill="#475569">+{kv}</text>')
        # Cipher cell
        cbg = "#FEE2E2" if wrap else "#0F766E"
        ctc = "#B91C1C" if wrap else "#FFFFFF"
        cst = "#DC2626" if wrap else "#0F766E"
        cells.append(f'<rect x="{x}" y="91" width="{cw-4}" height="36" rx="4" fill="{cbg}" stroke="{cst}"/>')
        cells.append(f'<text x="{x+cw/2-2}" y="107" text-anchor="middle" font-size="11.5" font-weight="700" fill="{ctc}" font-family="Menlo, monospace">{ct[i]}</text>')
        sub = f'{sv}→{cv}' if wrap else f'{cv}'
        cells.append(f'<text x="{x+cw/2-2}" y="121" text-anchor="middle" font-size="8.3" font-weight="700" fill="{ctc}">{sub}</text>')

    pi = f'p{_sub("i")}'
    ki = f'k{_sub("i")}'
    ci = f'c{_sub("i")}'
    return f'''
<svg viewBox="0 0 740 156" class="diagram">
  <rect x="1" y="1" width="738" height="154" rx="8" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="18" y="33" font-size="10.8" font-weight="700" fill="#1E293B">明文 ({pi})</text>
  <text x="18" y="71" font-size="10.8" font-weight="700" fill="#0F766E">循环密钥 ({ki})</text>
  <text x="18" y="107" font-size="10.8" font-weight="700" fill="#0F766E">密文 ({ci})</text>
  <text x="18" y="122" font-size="8.6" fill="#64748B">({pi} + {ki}) mod 26</text>
  {"".join(cells)}
  <text x="428" y="144" text-anchor="middle" font-size="9.1" font-weight="700" fill="#B91C1C">注：红框处 23 + 4 = 27 ≥ 26，减 26 得 1 (B)  ｜  解密改为 ({ci} − {ki}) mod 26（差 &lt; 0 加 26）</text>
</svg>'''


def svg_gcd_relay() -> str:
    """Compact visual diagram of Euclidean algorithm diagonal shift relay (for P10)."""
    return '''
<svg viewBox="0 0 740 96" class="diagram">
  <defs>
    <marker id="gcd-b" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#1D4ED8"/>
    </marker>
    <marker id="gcd-t" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#0F766E"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="94" rx="8" fill="#F8FAFC" stroke="#93C5FD" stroke-width="1.1"/>
  <text x="16" y="19" font-size="10" font-weight="700" fill="#1D4ED8">辗转相除「顺移接力」示意（除数左移变被除数，余数左移变除数）</text>

  <!-- Row 1: 24140 = 1 x 16762 + 7378 -->
  <g font-family="Menlo, monospace" font-size="10.2" font-weight="700">
    <rect x="16" y="27" width="54" height="20" rx="4" fill="#FFFFFF" stroke="#94A3B8"/>
    <text x="43" y="40.5" text-anchor="middle" fill="#1E293B">24140</text>
    <text x="88" y="40.5" text-anchor="middle" fill="#475569">= 1 ×</text>
    <rect x="108" y="27" width="56" height="20" rx="4" fill="#DBEAFE" stroke="#1D4ED8"/>
    <text x="136" y="40.5" text-anchor="middle" fill="#1D4ED8">16762</text>
    <text x="174" y="40.5" text-anchor="middle" fill="#475569">+</text>
    <rect x="184" y="27" width="48" height="20" rx="4" fill="#CCFBF1" stroke="#0F766E"/>
    <text x="208" y="40.5" text-anchor="middle" fill="#0F766E">7378</text>

    <!-- Diagonal relay arrows from Row 1 to Row 2 -->
    <path d="M 128 47 C 110 56, 62 56, 48 64" fill="none" stroke="#1D4ED8" stroke-width="1.6" marker-end="url(#gcd-b)"/>
    <path d="M 204 47 C 190 56, 152 56, 140 64" fill="none" stroke="#0F766E" stroke-width="1.6" marker-end="url(#gcd-t)"/>

    <!-- Row 2: 16762 = 2 x 7378 + 2006 -->
    <rect x="16" y="66" width="54" height="20" rx="4" fill="#DBEAFE" stroke="#1D4ED8"/>
    <text x="43" y="79.5" text-anchor="middle" fill="#1D4ED8">16762</text>
    <text x="88" y="79.5" text-anchor="middle" fill="#475569">= 2 ×</text>
    <rect x="108" y="66" width="56" height="20" rx="4" fill="#CCFBF1" stroke="#0F766E"/>
    <text x="136" y="79.5" text-anchor="middle" fill="#0F766E">7378</text>
    <text x="174" y="79.5" text-anchor="middle" fill="#475569">+</text>
    <rect x="184" y="66" width="48" height="20" rx="4" fill="#FFFFFF" stroke="#94A3B8"/>
    <text x="208" y="79.5" text-anchor="middle" fill="#1E293B">2006</text>
  </g>

  <!-- Middle arrow to stopping step -->
  <text x="256" y="60" text-anchor="middle" font-size="11" font-weight="700" fill="#64748B">……→</text>

  <!-- Stopping steps -->
  <rect x="280" y="26" width="184" height="60" rx="6" fill="#FFFFFF" stroke="#CBD5E1"/>
  <g font-family="Menlo, monospace" font-size="9.6" font-weight="700">
    <text x="292" y="45" fill="#1E293B">646 = 9 × 68 + <tspan fill="#DC2626">34</tspan></text>
    <text x="292" y="64" fill="#1E293B"> 68 = 2 × <tspan fill="#DC2626">34</tspan> + <tspan fill="#0F766E">0</tspan></text>
    <rect x="290" y="70" width="164" height="13" rx="3" fill="#FEF2F2"/>
    <text x="372" y="79.5" text-anchor="middle" font-family="PingFang SC, sans-serif" font-size="8.2" fill="#B91C1C">余数 = 0 停，最后非零余数 34 = gcd</text>
  </g>

  <!-- Right key reminders -->
  <rect x="478" y="13" width="248" height="72" rx="6" fill="#EFF6FF" stroke="#93C5FD"/>
  <text x="490" y="30" font-size="9.5" font-weight="700" fill="#1D4ED8">考场操作要点：</text>
  <text x="490" y="47" font-size="9" fill="#334155">① 每行按 <tspan font-family="Menlo, monospace" font-weight="700">大 ÷R 小</tspan> 一步直出商 q 与余数 r；</text>
  <text x="490" y="63" font-size="9" fill="#334155">② <tspan fill="#1D4ED8" font-weight="700">蓝色除数</tspan> 移左，<tspan fill="#0F766E" font-weight="700">青色余数</tspan> 作新除数；</text>
  <text x="490" y="79" font-size="9" fill="#334155">③ 算完可用 <tspan font-family="Menlo, monospace" font-weight="700">FACT</tspan> 分解两数取公共质因子复核。</text>
</svg>'''


def svg_egcd_table_flow() -> str:
    """Full-width 740 step-by-step arrow diagram for Extended Euclidean 3-Column Table Method."""
    rows = [
        ("初始 0", "—", "4321", "0", "填模数 m，t₀ 固定 0", False),
        ("初始 1", "—", "1234", "1", "填待求数 a，t₁ 固定 1", False),
        ("第 1 步", "3", "619", "−3", "4321÷1234 → q=3, r=619   |   0 − 3×1 = −3", False),
        ("第 2 步", "1", "615", "4", "1234÷619 → q=1, r=615    |   1 − 1×(−3) = 4", False),
        ("第 3 步", "1", "4", "−7", "619÷615 → q=1, r=4       |   −3 − 1×4 = −7", False),
        ("第 4 步", "153", "3", "1075", "615÷4 → q=153, r=3       |   4 − 153×(−7) = 1075", False),
        ("第 5 步", "1", "1", "−1082", "4÷3 → q=1, r=1（停）      |   −7 − 1×1075 = −1082", True),
        ("自检行", "3", "0", "4321", "3÷1 → q=3, r=0           |   1075 − 3×(−1082) = 4321 = m ✓", False),
    ]
    tr_svg = []
    y0 = 38
    rh = 21.5
    for idx, (st, q, r, t, note, is_ans) in enumerate(rows):
        y = y0 + idx * rh
        bg = "#DBEAFE" if is_ans else ("#ECFDF5" if idx == 7 else ("#FFFFFF" if idx % 2 == 0 else "#F8FAFC"))
        tc = "#1D4ED8" if is_ans else ("#047857" if idx == 7 else "#1E293B")
        fw = "700" if is_ans or idx == 7 else "500"
        tr_svg.append(f'<rect x="14" y="{y:.1f}" width="712" height="{rh}" fill="{bg}" stroke="#CBD5E1" stroke-width="0.7"/>')
        if idx == 2:
            # Highlight q=3 pill to link visually with the red t-update formula
            tr_svg.append(f'<rect x="108" y="{y+2.5:.1f}" width="26" height="16.5" rx="3.5" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>')
        tr_svg.append(f'<text x="50" y="{y+14.5:.1f}" text-anchor="middle" font-size="9.4" font-weight="{fw}" fill="{tc}">{st}</text>')
        tr_svg.append(f'<text x="121" y="{y+14.5:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#B45309" font-family="Menlo, monospace">{q}</text>')
        tr_svg.append(f'<text x="204" y="{y+14.5:.1f}" text-anchor="middle" font-size="10.2" font-weight="700" fill="{tc}" font-family="Menlo, monospace">{r}</text>')
        tr_svg.append(f'<text x="304" y="{y+14.5:.1f}" text-anchor="middle" font-size="10.4" font-weight="700" fill="{"#DC2626" if is_ans else tc}" font-family="Menlo, monospace">{t}</text>')
        tr_svg.append(f'<text x="382" y="{y+14.5:.1f}" font-size="9.1" font-weight="{fw}" fill="{tc}" font-family="Menlo, PingFang SC, sans-serif">{note}</text>')

    y_end = y0 + len(rows) * rh
    return f'''
<svg viewBox="0 0 740 246" class="diagram">
  <defs>
    <marker id="eg-a" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#DC2626"/>
    </marker>
    <marker id="eg-b" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#1D4ED8"/>
    </marker>
    <marker id="eg-o" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#D97706"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="244" rx="8" fill="#F8FAFC" stroke="#93C5FD" stroke-width="1.2"/>
  {_top_bar(14, 10, 712, 28, 5, "#1D4ED8")}
  <text x="50" y="28" text-anchor="middle" font-size="9.8" font-weight="700" fill="#FFFFFF">轮次</text>
  <text x="121" y="28" text-anchor="middle" font-size="9.8" font-weight="700" fill="#FDE68A">商 q</text>
  <text x="204" y="28" text-anchor="middle" font-size="9.8" font-weight="700" fill="#FFFFFF">余数 r</text>
  <text x="304" y="28" text-anchor="middle" font-size="9.8" font-weight="700" fill="#FFFFFF">系数 t</text>
  <text x="548" y="28" text-anchor="middle" font-size="9.6" font-weight="700" fill="#FFFFFF">每行：上上r ÷R 上r → q, r  ｜  t{_sub("本行")} = t{_sub("上上")} − q{_sub("本行")} × t{_sub("上")}</text>
  {"".join(tr_svg)}
  <!-- Column dividers -->
  <line x1="86" y1="10" x2="86" y2="{y_end:.1f}" stroke="#CBD5E1" stroke-width="0.7"/>
  <line x1="156" y1="10" x2="156" y2="{y_end:.1f}" stroke="#CBD5E1" stroke-width="0.7"/>
  <line x1="252" y1="10" x2="252" y2="{y_end:.1f}" stroke="#CBD5E1" stroke-width="0.7"/>
  <line x1="370" y1="10" x2="370" y2="{y_end:.1f}" stroke="#CBD5E1" stroke-width="0.7"/>

  <!-- Blue division-flow indicator on r column (row 0 & row 1 -> row 2) -->
  <path d="M 180 48.5 C 166 48.5, 166 86, 180 91.5" fill="none" stroke="#1D4ED8" stroke-width="1.35" marker-end="url(#eg-b)"/>
  <path d="M 180 70 C 171 70, 171 88, 180 91.5" fill="none" stroke="#1D4ED8" stroke-width="1.35"/>
  <text x="163" y="65" text-anchor="middle" font-size="8.8" font-weight="700" fill="#1D4ED8">÷</text>

  <!-- Orange q-multiplier hint into t row 2 + Red t-update bracket with explicit -q× tag -->
  <path d="M 134 91.5 C 148 99, 250 99, 280 92.5" fill="none" stroke="#D97706" stroke-width="1.2" stroke-dasharray="3,2" marker-end="url(#eg-o)"/>
  <path d="M 326 48.5 C 342 48.5, 342 86, 326 91.5" fill="none" stroke="#DC2626" stroke-width="1.35" marker-end="url(#eg-a)"/>
  <path d="M 326 70 C 336 70, 336 88, 326 91.5" fill="none" stroke="#DC2626" stroke-width="1.35"/>
  <rect x="339" y="62" width="27" height="15" rx="3" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="0.8"/>
  <text x="352.5" y="72.5" text-anchor="middle" font-size="7.8" font-weight="700" fill="#B91C1C">−q×</text>

  <!-- Bottom result banner -->
  <rect x="14" y="216" width="712" height="22" rx="5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.1"/>
  <text x="370" y="230.5" text-anchor="middle" font-size="9.8" font-weight="700" fill="#1E3A8A">
    化正：r = 1 时 t = −1082 &lt; 0，加模数得 −1082 + 4321 = <tspan fill="#DC2626" font-size="11">3239</tspan>  ｜  自检行 |t| = m 说明全程计算无误
  </text>
</svg>'''


def svg_fast_modexp() -> str:
    """Full-width 740 3-step template for Binary Fast Modular Exponentiation with bit-weight table."""
    # Build aligned 6-bit weight lookup for 53 = (110101)_2
    weights = [32, 16, 8, 4, 2, 1]
    bits = [1, 1, 0, 1, 0, 1]
    bit_cells = []
    bx0 = 25
    bw = 31.5
    for idx, (w, b) in enumerate(zip(weights, bits)):
        x = bx0 + idx * bw
        bg_w = "#EDE9FE" if b else "#F1F5F9"
        bg_b = "#6D28D9" if b else "#F8FAFC"
        tc_w = "#5B21B6" if b else "#94A3B8"
        tc_b = "#FFFFFF" if b else "#94A3B8"
        bit_cells.append(f'<rect x="{x:.1f}" y="102" width="{bw-2:.1f}" height="17" rx="2.5" fill="{bg_w}" stroke="#C4B5FD" stroke-width="0.7"/>')
        bit_cells.append(f'<text x="{x+(bw-2)/2:.1f}" y="113.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="{tc_w}" font-family="Menlo, monospace">{w}</text>')
        bit_cells.append(f'<rect x="{x:.1f}" y="121" width="{bw-2:.1f}" height="18" rx="2.5" fill="{bg_b}" stroke="#C4B5FD" stroke-width="0.7"/>')
        bit_cells.append(f'<text x="{x+(bw-2)/2:.1f}" y="133.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="{tc_b}" font-family="Menlo, monospace">{b}</text>')

    return f'''
<svg viewBox="0 0 740 184" class="diagram">
  <defs>
    <marker id="fm-p" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#6D28D9"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="182" rx="8" fill="#F8FAFC" stroke="#C4B5FD" stroke-width="1.2"/>
  <text x="16" y="21" font-size="10.4" font-weight="700" fill="#6D28D9">【通用模幂工具】反复平方法（快速模幂）三步流程 —— 示例：57{_sup("53")} mod 77（RSA / DH / ElGamal 通用）</text>

  <!-- Step 1 -->
  <rect x="14" y="30" width="212" height="142" rx="6" fill="#FFFFFF"/>
  {_top_bar(14, 30, 212, 24, 6, "#6D28D9")}
  <rect x="14" y="30" width="212" height="142" rx="6" fill="none" stroke="#6D28D9" stroke-width="1.2"/>
  <text x="120" y="46" text-anchor="middle" font-size="10.2" font-weight="700" fill="#FFFFFF">① 拆指数为 2 的幂次和</text>
  <text x="25" y="70" font-size="9.3" font-weight="700" fill="#1E293B">计算器 P{{{{P:sec-calc}}}}·操作④（BIN）：</text>
  <text x="25" y="84" font-size="8.8" fill="#475569">MENU → 3，输 53 =，按 log(BIN)</text>
  <text x="25" y="97" font-size="8.2" fill="#64748B">位权对齐（挑出为 1 的紫格）：</text>
  {"".join(bit_cells)}
  <text x="120" y="159" text-anchor="middle" font-size="9.8" font-weight="700" fill="#5B21B6" font-family="Menlo, monospace">53 = 32 + 16 + 4 + 1</text>

  <line x1="228" y1="101" x2="248" y2="101" stroke="#6D28D9" stroke-width="1.8" marker-end="url(#fm-p)"/>

  <!-- Step 2 -->
  <rect x="252" y="30" width="248" height="142" rx="6" fill="#FFFFFF"/>
  {_top_bar(252, 30, 248, 24, 6, "#6D28D9")}
  <rect x="252" y="30" width="248" height="142" rx="6" fill="none" stroke="#6D28D9" stroke-width="1.2"/>
  <text x="376" y="46" text-anchor="middle" font-size="10.2" font-weight="700" fill="#FFFFFF">② 逐次平方（每步取 mod 77）</text>
  <g font-family="Menlo, monospace" font-size="9.6">
    <rect x="260" y="59" width="232" height="16.5" rx="3" fill="#EDE9FE"/>
    <text x="267" y="70.5" fill="#5B21B6" font-weight="700">★ 57{_sup("1")}  ≡ 57</text>
    <text x="267" y="88.5" fill="#64748B">  57{_sup("2")}  = 3249 ≡ 15</text>
    <rect x="260" y="95" width="232" height="16.5" rx="3" fill="#EDE9FE"/>
    <text x="267" y="106.5" fill="#5B21B6" font-weight="700">★ 57{_sup("4")}  ≡ 15{_sup("2")} = 225  ≡ 71</text>
    <text x="267" y="124.5" fill="#64748B">  57{_sup("8")}  ≡ 71{_sup("2")} = 5041 ≡ 36</text>
    <rect x="260" y="131" width="232" height="16.5" rx="3" fill="#EDE9FE"/>
    <text x="267" y="142.5" fill="#5B21B6" font-weight="700">★ 57{_sup("16")} ≡ 36{_sup("2")} = 1296 ≡ 64</text>
    <rect x="260" y="149" width="232" height="16.5" rx="3" fill="#EDE9FE"/>
    <text x="267" y="160.5" fill="#5B21B6" font-weight="700">★ 57{_sup("32")} ≡ 64{_sup("2")} = 4096 ≡ 15</text>
  </g>

  <line x1="502" y1="101" x2="522" y2="101" stroke="#6D28D9" stroke-width="1.8" marker-end="url(#fm-p)"/>

  <!-- Step 3 -->
  <rect x="526" y="30" width="200" height="142" rx="6" fill="#FFFFFF"/>
  {_top_bar(526, 30, 200, 24, 6, "#6D28D9")}
  <rect x="526" y="30" width="200" height="142" rx="6" fill="none" stroke="#6D28D9" stroke-width="1.2"/>
  <text x="626" y="46" text-anchor="middle" font-size="10.2" font-weight="700" fill="#FFFFFF">③ 选 ★ 项两两相乘取模</text>
  <text x="538" y="74" font-size="9.8" font-weight="700" fill="#5B21B6" font-family="Menlo, monospace">15 × 64 × 71 × 57 (mod 77)</text>
  <text x="538" y="95" font-size="9.8" fill="#334155" font-family="Menlo, monospace">15 × 64 = 960  ≡ 36</text>
  <text x="538" y="113" font-size="9.8" fill="#334155" font-family="Menlo, monospace">36 × 71 = 2556 ≡ 15</text>
  <text x="538" y="131" font-size="9.8" fill="#334155" font-family="Menlo, monospace">15 × 57 = 855  ≡ 8</text>
  <rect x="536" y="142" width="180" height="23" rx="4.5" fill="#DCFCE7" stroke="#16A34A"/>
  <text x="626" y="157" text-anchor="middle" font-size="10" font-weight="700" fill="#15803D">结果 = 8（每步取模防溢出）</text>
</svg>'''


def svg_rsa_flow() -> str:
    """Full-width 740 dual-path RSA flowchart with proper branching into Encrypt ④ and Decrypt ⑤."""
    me = f'M{_sup("e")}'
    cd = f'C{_sup("d")}'
    return f'''
<svg viewBox="0 0 740 176" class="diagram">
  <defs>
    <marker id="rs-p" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.8" markerHeight="5.8" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#6D28D9"/>
    </marker>
    <marker id="rs-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.8" markerHeight="5.8" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#DC2626"/>
    </marker>
    <marker id="rs-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.8" markerHeight="5.8" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#15803D"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="174" rx="8" fill="#F8FAFC" stroke="#CBD5E1"/>

  <!-- Path A (Top): Normal RSA -->
  <rect x="14" y="14" width="160" height="54" rx="6" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.3"/>
  <text x="94" y="31" text-anchor="middle" font-size="10" font-weight="700" fill="#6D28D9">① 题型 A：正向加解密</text>
  <text x="94" y="47" text-anchor="middle" font-size="9.2" fill="#334155">已知素数 p, q、公钥 e、明文 M</text>
  <text x="94" y="61" text-anchor="middle" font-size="9" font-weight="700" fill="#6D28D9">先算 n = p × q</text>

  <!-- Path B (Bottom): Attack RSA -->
  <rect x="14" y="106" width="160" height="56" rx="6" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.3"/>
  <text x="94" y="123" text-anchor="middle" font-size="10" font-weight="700" fill="#B91C1C">① 题型 B：密文破译明文</text>
  <text x="94" y="139" text-anchor="middle" font-size="9.2" fill="#334155">只给 C, e, n（未给 p, q）</text>
  <text x="94" y="154" text-anchor="middle" font-size="8.8" font-weight="700" fill="#DC2626">FACT 拆 n=pq (P{{{{P:sec-calc}}}}·操作③)</text>

  <!-- Merge arrows to Step 2 -->
  <path d="M 174 41 L 194 41 L 194 80 L 210 80" fill="none" stroke="#6D28D9" stroke-width="1.7" marker-end="url(#rs-p)"/>
  <path d="M 174 134 L 194 134 L 194 96 L 210 96" fill="none" stroke="#DC2626" stroke-width="1.7" marker-end="url(#rs-r)"/>

  <!-- Shared Trunk Step 2 -->
  <rect x="214" y="47" width="134" height="82" rx="6" fill="#FFFFFF" stroke="#6D28D9" stroke-width="1.4"/>
  <text x="281" y="68" text-anchor="middle" font-size="10.2" font-weight="700" fill="#6D28D9">② 求欧拉函数</text>
  <text x="281" y="91" text-anchor="middle" font-size="11" font-weight="700" fill="#1E293B">φ(n) = (p−1)(q−1)</text>
  <text x="281" y="114" text-anchor="middle" font-size="8.8" fill="#64748B">确认 gcd(e, φ(n)) = 1</text>

  <line x1="348" y1="88" x2="372" y2="88" stroke="#6D28D9" stroke-width="1.8" marker-end="url(#rs-p)"/>

  <!-- Shared Trunk Step 3 -->
  <rect x="376" y="47" width="144" height="82" rx="6" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.4"/>
  <text x="448" y="67" text-anchor="middle" font-size="10.2" font-weight="700" fill="#1D4ED8">③ 求私钥指数 d</text>
  <text x="448" y="88" text-anchor="middle" font-size="10.6" font-weight="700" fill="#1E293B">e·d ≡ 1 (mod φ(n))</text>
  <text x="448" y="106" text-anchor="middle" font-size="8.6" fill="#1E40AF">P{{{{P:t2-2}}}}·3列表格法求逆</text>
  <text x="448" y="121" text-anchor="middle" font-size="8.8" font-weight="700" fill="#B91C1C">注意：模的是 φ(n) 不是 n</text>

  <!-- Explicit Two-Way Branch into ④ Encrypt and ⑤ Decrypt -->
  <path d="M 520 88 L 542 88 L 542 46 L 566 46" fill="none" stroke="#15803D" stroke-width="1.8" marker-end="url(#rs-g)"/>
  <path d="M 520 88 L 542 88 L 542 130 L 566 130" fill="none" stroke="#6D28D9" stroke-width="1.8" marker-end="url(#rs-p)"/>
  <text x="546" y="38" font-size="7.8" font-weight="700" fill="#15803D">用 e,n</text>
  <text x="546" y="144" font-size="7.8" font-weight="700" fill="#6D28D9">用 d,n</text>

  <!-- Step 4: Enc -->
  <rect x="570" y="14" width="156" height="65" rx="6" fill="#ECFDF5" stroke="#15803D" stroke-width="1.3"/>
  <text x="648" y="32" text-anchor="middle" font-size="10.2" font-weight="700" fill="#15803D">④ 加密（公钥 e, n）</text>
  <text x="648" y="53" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">C = {me} mod n</text>
  <text x="648" y="69" text-anchor="middle" font-size="8.6" fill="#166534">反复平方法，模的是 n</text>

  <!-- Step 5: Dec -->
  <rect x="570" y="97" width="156" height="65" rx="6" fill="#F5F3FF" stroke="#6D28D9" stroke-width="1.3"/>
  <text x="648" y="115" text-anchor="middle" font-size="10.2" font-weight="700" fill="#6D28D9">⑤ 解密（私钥 d, n）</text>
  <text x="648" y="136" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">M = {cd} mod n</text>
  <text x="648" y="152" text-anchor="middle" font-size="8.6" fill="#5B21B6">验算：用 {me} mod n 回验 C</text>
</svg>'''


def svg_rsa_modes() -> str:
    """P16 visual cheat diagram: RSA Confidentiality/Signature/Dual key flow + ModExp Method Decision Tree."""
    pub = f'PU{_sub("B")}'
    prb = f'PR{_sub("B")}'
    pua = f'PU{_sub("A")}'
    pra = f'PR{_sub("A")}'
    ak = f'a{_sup("k")}'
    return f'''
<svg viewBox="0 0 740 176" class="diagram">
  <defs>
    <marker id="rm-g" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#15803D"/>
    </marker>
    <marker id="rm-p" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#6D28D9"/>
    </marker>
    <marker id="rm-b" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#1D4ED8"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="174" rx="8" fill="#F8FAFC" stroke="#C4B5FD" stroke-width="1.2"/>

  <!-- Left Panel: RSA Key Flow (Confidentiality vs Signature vs Dual) -->
  <rect x="12" y="10" width="424" height="156" rx="6" fill="#FFFFFF"/>
  {_top_bar(12, 10, 424, 24, 6, "#6D28D9")}
  <rect x="12" y="10" width="424" height="156" rx="6" fill="none" stroke="#6D28D9" stroke-width="1.2"/>
  <text x="224" y="26" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">RSA 用哪把钥匙？加密 · 数字签名 · 双层保密认证流向对照</text>

  <!-- Row 1: Confidentiality -->
  <rect x="22" y="42" width="60" height="32" rx="4" fill="#ECFDF5" stroke="#15803D"/>
  <text x="52" y="56" text-anchor="middle" font-size="9" font-weight="700" fill="#15803D">① 保密</text>
  <text x="52" y="68" text-anchor="middle" font-size="8" fill="#166534">防窃听</text>
  <line x1="82" y1="58" x2="100" y2="58" stroke="#15803D" stroke-width="1.5" marker-end="url(#rm-g)"/>
  <rect x="104" y="43" width="108" height="30" rx="4" fill="#F0FDFA" stroke="#15803D"/>
  <text x="158" y="56" text-anchor="middle" font-size="9" font-weight="700" fill="#15803D">A 用收方公钥 {pub}</text>
  <text x="158" y="68" text-anchor="middle" font-size="8.2" fill="#334155">加密：C = M{_sup_sub("e","B")} mod n{_sub("B")}</text>
  <line x1="212" y1="58" x2="236" y2="58" stroke="#15803D" stroke-width="1.5" marker-end="url(#rm-g)"/>
  <rect x="240" y="43" width="112" height="30" rx="4" fill="#ECFDF5" stroke="#15803D"/>
  <text x="296" y="56" text-anchor="middle" font-size="9" font-weight="700" fill="#15803D">B 用自己私钥 {prb}</text>
  <text x="296" y="68" text-anchor="middle" font-size="8.2" fill="#334155">解密：M = C{_sup_sub("d","B")} mod n{_sub("B")}</text>
  <text x="394" y="61" text-anchor="middle" font-size="8.4" font-weight="700" fill="#15803D">仅 B 可解</text>

  <!-- Row 2: Signature -->
  <rect x="22" y="82" width="60" height="32" rx="4" fill="#F5F3FF" stroke="#6D28D9"/>
  <text x="52" y="96" text-anchor="middle" font-size="9" font-weight="700" fill="#6D28D9">② 签名</text>
  <text x="52" y="108" text-anchor="middle" font-size="8" fill="#5B21B6">防伪造</text>
  <line x1="82" y1="98" x2="100" y2="98" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#rm-p)"/>
  <rect x="104" y="83" width="108" height="30" rx="4" fill="#F5F3FF" stroke="#6D28D9"/>
  <text x="158" y="96" text-anchor="middle" font-size="9" font-weight="700" fill="#6D28D9">A 用自己私钥 {pra}</text>
  <text x="158" y="108" text-anchor="middle" font-size="8.2" fill="#334155">签名：S = M{_sup_sub("d","A")} mod n{_sub("A")}</text>
  <line x1="212" y1="98" x2="236" y2="98" stroke="#6D28D9" stroke-width="1.5" marker-end="url(#rm-p)"/>
  <rect x="240" y="83" width="112" height="30" rx="4" fill="#EDE9FE" stroke="#6D28D9"/>
  <text x="296" y="96" text-anchor="middle" font-size="9" font-weight="700" fill="#6D28D9">B 用发方公钥 {pua}</text>
  <text x="296" y="108" text-anchor="middle" font-size="8.2" fill="#334155">验签：M′ = S{_sup_sub("e","A")} mod n{_sub("A")}</text>
  <text x="394" y="101" text-anchor="middle" font-size="8.4" font-weight="700" fill="#6D28D9">核 M′ = M</text>

  <!-- Row 3: Dual -->
  <rect x="22" y="122" width="60" height="34" rx="4" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="52" y="137" text-anchor="middle" font-size="9" font-weight="700" fill="#1D4ED8">③ 双层</text>
  <text x="52" y="149" text-anchor="middle" font-size="7.8" fill="#1E40AF">保密+认证</text>
  <line x1="82" y1="139" x2="96" y2="139" stroke="#1D4ED8" stroke-width="1.5" marker-end="url(#rm-b)"/>
  <rect x="100" y="123" width="70" height="32" rx="4" fill="#F5F3FF" stroke="#6D28D9"/>
  <text x="135" y="137" text-anchor="middle" font-size="8.6" font-weight="700" fill="#6D28D9">1. {pra} 签名</text>
  <text x="135" y="149" text-anchor="middle" font-size="7.6" fill="#64748B">发方 A</text>
  <line x1="170" y1="139" x2="181" y2="139" stroke="#1D4ED8" stroke-width="1.4" marker-end="url(#rm-b)"/>
  <rect x="184" y="123" width="70" height="32" rx="4" fill="#ECFDF5" stroke="#15803D"/>
  <text x="219" y="137" text-anchor="middle" font-size="8.6" font-weight="700" fill="#15803D">2. {pub} 加密</text>
  <text x="219" y="149" text-anchor="middle" font-size="7.6" fill="#64748B">发方 A</text>
  <line x1="254" y1="139" x2="265" y2="139" stroke="#1D4ED8" stroke-width="1.4" marker-end="url(#rm-b)"/>
  <rect x="268" y="123" width="70" height="32" rx="4" fill="#ECFDF5" stroke="#15803D"/>
  <text x="303" y="137" text-anchor="middle" font-size="8.6" font-weight="700" fill="#15803D">3. {prb} 解密</text>
  <text x="303" y="149" text-anchor="middle" font-size="7.6" fill="#64748B">收方 B</text>
  <line x1="338" y1="139" x2="349" y2="139" stroke="#1D4ED8" stroke-width="1.4" marker-end="url(#rm-b)"/>
  <rect x="352" y="123" width="74" height="32" rx="4" fill="#F5F3FF" stroke="#6D28D9"/>
  <text x="389" y="137" text-anchor="middle" font-size="8.6" font-weight="700" fill="#6D28D9">4. {pua} 验签</text>
  <text x="389" y="149" text-anchor="middle" font-size="7.6" fill="#64748B">收方 B</text>

  <!-- Right Panel: Modular Exponentiation Method Decision Tree -->
  <rect x="448" y="10" width="280" height="156" rx="6" fill="#FFFFFF"/>
  {_top_bar(448, 10, 280, 24, 6, "#1E293B")}
  <rect x="448" y="10" width="280" height="156" rx="6" fill="none" stroke="#475569" stroke-width="1.2"/>
  <text x="588" y="26" text-anchor="middle" font-size="10" font-weight="700" fill="#FDE68A">大模幂 {ak} mod m 选法决策树</text>

  <rect x="458" y="40" width="260" height="20" rx="4" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="588" y="53.5" text-anchor="middle" font-size="8.8" font-weight="700" fill="#0F172A">预处理：底数 a ≥ m 时，先算 a ← a mod m</text>

  <rect x="458" y="66" width="260" height="28" rx="4" fill="#ECFDF5" stroke="#16A34A"/>
  <text x="467" y="78.5" font-size="8.8" font-weight="700" fill="#15803D">① m 为素数 p 且 gcd(a, p) = 1 → 费马降幂 (P{{{{P:t3-1}}}})</text>
  <text x="467" y="90" font-size="8.4" fill="#334155">指数化小：k′ = k mod (p−1)，再算 a{_sup("k′")} mod p</text>

  <rect x="458" y="99" width="260" height="28" rx="4" fill="#F5F3FF" stroke="#7C3AED"/>
  <text x="467" y="111.5" font-size="8.8" font-weight="700" fill="#6D28D9">② m 为合数且 gcd(a, m) = 1 → 欧拉降幂 (上方①)</text>
  <text x="467" y="123" font-size="8.4" fill="#334155">先算 φ(m)，指数化小 k′ = k mod φ(m) 再算</text>

  <rect x="458" y="132" width="260" height="28" rx="4" fill="#FFFBEB" stroke="#D97706"/>
  <text x="467" y="144.5" font-size="8.8" font-weight="700" fill="#B45309">③ 不互素 或 降幂后指数仍大 → 反复平方法 (P{{{{P:sec-modexp}}}})</text>
  <text x="467" y="156" font-size="8.4" fill="#334155">BIN 拆 2 的幂次和，步步平方取模（绝对通杀）</text>
</svg>'''


def svg_ecc_geometry() -> str:
    """Full-width 740 Elliptic curve geometry (fixed blue arrows & label placement) + Decision Tree."""
    pts_top, pts_bot = [], []
    xs = [-2.1038 + i * 0.04 for i in range(118)]
    for x in xs:
        rhs = x**3 - 3*x + 3
        if rhs >= 0:
            y = math.sqrt(rhs)
            sx = 82 + x * 23
            sy_top = 86 - y * 13.0
            sy_bot = 86 + y * 13.0
            if 22 < sy_top < 152:
                pts_top.append(f"{sx:.1f},{sy_top:.1f}")
                pts_bot.append(f"{sx:.1f},{sy_bot:.1f}")
    path_d = "M " + " L ".join(reversed(pts_bot)) + " L " + " L ".join(pts_top)

    px, py = 82 + 0*23, 86 - 1.732*13.0
    rx, ry_int = 82 + 0.75*23, 86 - 1.0825*13.0
    ry_ref = 86 + 1.0825*13.0
    tx1, ty1 = 82 + (-1.2)*23, 86 - (1.732 + 0.866*1.2)*13.0
    tx2, ty2 = 82 + (1.5)*23, 86 - (1.732 - 0.866*1.5)*13.0

    ax1, ay1 = 82 + (-1.8)*23, 86 - math.sqrt((-1.8)**3 - 3*(-1.8) + 3)*13.0
    aqx, aqy = 82 + (-0.4)*23, 86 - math.sqrt((-0.4)**3 - 3*(-0.4) + 3)*13.0
    lam_a = (math.sqrt((-0.4)**3 + 1.2 + 3) - math.sqrt((-1.8)**3 + 5.4 + 3)) / (-0.4 - (-1.8))
    x3_a = lam_a**2 - (-1.8) - (-0.4)
    y3_int = math.sqrt((-0.4)**3 + 1.2 + 3) + lam_a * (x3_a - (-0.4))
    arx, ary_int, ary_ref = 82 + x3_a*23, 86 - y3_int*13.0, 86 + y3_int*13.0

    x1 = f'x{_sub("1")}'
    y1 = f'y{_sub("1")}'
    x2 = f'x{_sub("2")}'
    y2 = f'y{_sub("2")}'
    x3 = f'x{_sub("3")}'
    y3 = f'y{_sub("3")}'
    inv1 = _sup("−1")

    return f'''
<svg viewBox="0 0 740 184" class="diagram">
  <defs>
    <marker id="ec-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.2" markerHeight="5.2" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#1D4ED8"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="182" rx="8" fill="#F8FAFC" stroke="#FECACA" stroke-width="1.2"/>

  <!-- Left panel: Doubling 2P -->
  <g transform="translate(10, 9)">
    <rect x="0" y="0" width="174" height="166" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
    <text x="87" y="17" text-anchor="middle" font-size="10" font-weight="700" fill="#B91C1C">倍点 2P = P + P（切线法）</text>
    <line x1="12" y1="86" x2="162" y2="86" stroke="#CBD5E1" stroke-width="1"/>
    <path d="{path_d}" fill="none" stroke="#94A3B8" stroke-width="1.6"/>
    <line x1="{tx1:.1f}" y1="{ty1:.1f}" x2="{tx2:.1f}" y2="{ty2:.1f}" stroke="#B91C1C" stroke-width="1.4"/>
    <line x1="{rx:.1f}" y1="{ry_int:.1f}" x2="{rx:.1f}" y2="{ry_ref-5:.1f}" stroke="#1D4ED8" stroke-width="1.4" stroke-dasharray="3,2" marker-end="url(#ec-b)"/>
    <circle cx="{px:.1f}" cy="{py:.1f}" r="3.5" fill="#B91C1C"/>
    <text x="{px+6:.1f}" y="{py-5:.1f}" font-size="9.6" font-weight="700" fill="#B91C1C">P</text>
    <circle cx="{rx:.1f}" cy="{ry_int:.1f}" r="2.8" fill="#FFFFFF" stroke="#B91C1C" stroke-width="1.5"/>
    <circle cx="{rx:.1f}" cy="{ry_ref:.1f}" r="3.8" fill="#1D4ED8"/>
    <text x="{rx:.1f}" y="{ry_ref+16:.1f}" text-anchor="middle" font-size="9.6" font-weight="700" fill="#1D4ED8">2P</text>
    <text x="87" y="158" text-anchor="middle" font-size="8.6" fill="#64748B">在 P 画切线 → 交点沿 x 轴翻折</text>
  </g>

  <!-- Middle panel: Addition P+Q -->
  <g transform="translate(192, 9)">
    <rect x="0" y="0" width="174" height="166" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
    <text x="87" y="17" text-anchor="middle" font-size="10" font-weight="700" fill="#0F766E">异点加 P + Q（连线法）</text>
    <line x1="12" y1="86" x2="162" y2="86" stroke="#CBD5E1" stroke-width="1"/>
    <path d="{path_d}" fill="none" stroke="#94A3B8" stroke-width="1.6"/>
    <line x1="{ax1-8:.1f}" y1="{ay1+2:.1f}" x2="{arx+6:.1f}" y2="{ary_int-2:.1f}" stroke="#0F766E" stroke-width="1.4"/>
    <line x1="{arx:.1f}" y1="{ary_int:.1f}" x2="{arx:.1f}" y2="{ary_ref-5:.1f}" stroke="#1D4ED8" stroke-width="1.4" stroke-dasharray="3,2" marker-end="url(#ec-b)"/>
    <circle cx="{ax1:.1f}" cy="{ay1:.1f}" r="3.5" fill="#0F766E"/>
    <text x="{ax1-11:.1f}" y="{ay1-4:.1f}" font-size="9.6" font-weight="700" fill="#0F766E">P</text>
    <circle cx="{aqx:.1f}" cy="{aqy:.1f}" r="3.5" fill="#0F766E"/>
    <text x="{aqx-3:.1f}" y="{aqy-6:.1f}" font-size="9.6" font-weight="700" fill="#0F766E">Q</text>
    <circle cx="{arx:.1f}" cy="{ary_int:.1f}" r="2.8" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.5"/>
    <circle cx="{arx:.1f}" cy="{ary_ref:.1f}" r="3.8" fill="#1D4ED8"/>
    <text x="{arx-25:.1f}" y="{ary_ref+4:.1f}" font-size="9.6" font-weight="700" fill="#1D4ED8">P+Q</text>
    <text x="87" y="158" text-anchor="middle" font-size="8.6" fill="#64748B">连线 PQ → 第 3 交点沿 x 轴翻折</text>
  </g>

  <!-- Right panel: 3-way Arithmetic Decision Tree -->
  <g transform="translate(376, 9)">
    <rect x="0" y="0" width="354" height="166" rx="6" fill="#FFFFFF"/>
    {_top_bar(0, 0, 354, 23, 6, "#B91C1C")}
    <rect x="0" y="0" width="354" height="166" rx="6" fill="none" stroke="#B91C1C" stroke-width="1.2"/>
    <text x="177" y="15.5" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">公式选择：计算 P({x1}, {y1}) + Q({x2}, {y2})</text>

    <rect x="9" y="29" width="336" height="33" rx="4.5" fill="#FEF2F2" stroke="#FCA5A5"/>
    <text x="18" y="42.5" font-size="9.3" font-weight="700" fill="#B91C1C">① 同一点（P = Q，且 {y1} ≠ 0）→ 倍点斜率：</text>
    <text x="18" y="56.5" font-size="10.2" font-weight="700" fill="#1E293B" font-family="STIX Two Text, Georgia, serif">λ ≡ (3{x1}{_sup("2")} + a) · (2{y1}){inv1}  (mod p)</text>

    <rect x="9" y="67" width="336" height="33" rx="4.5" fill="#F0FDFA" stroke="#5EEAD4"/>
    <text x="18" y="80.5" font-size="9.3" font-weight="700" fill="#0F766E">② 横坐标不同（{x1} ≠ {x2}）→ 异点斜率：</text>
    <text x="18" y="94.5" font-size="10.2" font-weight="700" fill="#1E293B" font-family="STIX Two Text, Georgia, serif">λ ≡ ({y2} − {y1}) · ({x2} − {x1}){inv1}  (mod p)</text>

    <rect x="9" y="105" width="336" height="21" rx="4" fill="#F1F5F9" stroke="#CBD5E1"/>
    <text x="18" y="119" font-size="8.8" font-weight="700" fill="#475569">③ 特殊：{x1} = {x2} 且 {y1} ≠ {y2}（或倍点 {y1} = 0）→ 无穷远点 O</text>

    <rect x="9" y="131" width="336" height="29" rx="4.5" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1"/>
    <text x="177" y="143" text-anchor="middle" font-size="9.2" font-weight="700" fill="#1D4ED8">坐标公式（①②共用）</text>
    <text x="177" y="156" text-anchor="middle" font-size="9.8" font-weight="700" fill="#1E293B" font-family="STIX Two Text, Georgia, serif">{x3} ≡ λ{_sup("2")} − {x1} − {x2}   ｜   {y3} ≡ λ({x1} − {x3}) − {y1}  (mod p)</text>
  </g>
</svg>'''


def svg_dh_sequence() -> str:
    """Full-width 740 Diffie-Hellman sequence diagram (chronological order + centered arrow pills)."""
    xa = f'X{_sub("A")}'
    xb = f'X{_sub("B")}'
    ya = f'Y{_sub("A")}'
    yb = f'Y{_sub("B")}'
    ka = f'K{_sub("A")}'
    kb = f'K{_sub("B")}'
    a_xa = f'α{_sup_sub("X", "A")}'
    a_xb = f'α{_sup_sub("X", "B")}'
    yb_xa = f'Y{_sub("B")}{_sup_sub("X", "A")}'
    ya_xb = f'Y{_sub("A")}{_sup_sub("X", "B")}'
    a_xaxb = (
        f'α<tspan baseline-shift="3.3" font-size="72%">X</tspan>'
        f'<tspan baseline-shift="1.3" font-size="56%">A</tspan>'
        f'<tspan baseline-shift="3.3" font-size="72%">·X</tspan>'
        f'<tspan baseline-shift="1.3" font-size="56%">B</tspan>'
    )
    return f'''
<svg viewBox="0 0 740 192" class="diagram">
  <defs>
    <marker id="dh-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#B45309"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="190" rx="8" fill="#F8FAFC" stroke="#FCD34D" stroke-width="1.2"/>

  <!-- Public top banner -->
  <rect x="166" y="8" width="408" height="24" rx="12" fill="#FEF3C7" stroke="#D97706"/>
  <text x="370" y="23.5" text-anchor="middle" font-size="10.2" font-weight="700" fill="#92400E">全网公开参数：素数 q、原根 α（例：q = 71, α = 7）</text>

  <!-- Alice column -->
  <rect x="14" y="39" width="212" height="143" rx="7" fill="#FFFFFF"/>
  {_top_bar(14, 39, 212, 23, 7, "#0F766E")}
  <rect x="14" y="39" width="212" height="143" rx="7" fill="none" stroke="#0F766E" stroke-width="1.4"/>
  <text x="120" y="54" text-anchor="middle" font-size="10.2" font-weight="700" fill="#FFFFFF">甲方 A（保密区）</text>
  <text x="24" y="76" font-size="9.6" font-weight="700" fill="#B91C1C">[私钥] {xa}（绝不公开）</text>
  <text x="24" y="94" font-size="9.8" fill="#1E293B">① 算公钥：<tspan font-weight="700" fill="#0F766E">{ya} = {a_xa} mod q</tspan></text>
  <line x1="24" y1="106" x2="216" y2="106" stroke="#E2E8F0"/>
  <text x="24" y="122" font-size="9.5" fill="#1E293B">③ 收到 {yb} 后算共享密钥：</text>
  <rect x="22" y="129" width="196" height="44" rx="5" fill="#ECFDF5" stroke="#15803D"/>
  <text x="120" y="147" text-anchor="middle" font-size="10.8" font-weight="700" fill="#15803D">{ka} = {yb_xa} mod q</text>
  <text x="120" y="164" text-anchor="middle" font-size="9.2" fill="#166534">= {a_xaxb} mod q</text>

  <!-- Bob column -->
  <rect x="514" y="39" width="212" height="143" rx="7" fill="#FFFFFF"/>
  {_top_bar(514, 39, 212, 23, 7, "#1D4ED8")}
  <rect x="514" y="39" width="212" height="143" rx="7" fill="none" stroke="#1D4ED8" stroke-width="1.4"/>
  <text x="620" y="54" text-anchor="middle" font-size="10.2" font-weight="700" fill="#FFFFFF">乙方 B（保密区）</text>
  <text x="524" y="76" font-size="9.6" font-weight="700" fill="#B91C1C">[私钥] {xb}（绝不公开）</text>
  <text x="524" y="94" font-size="9.8" fill="#1E293B">① 算公钥：<tspan font-weight="700" fill="#1D4ED8">{yb} = {a_xb} mod q</tspan></text>
  <line x1="524" y1="106" x2="716" y2="106" stroke="#E2E8F0"/>
  <text x="524" y="122" font-size="9.5" fill="#1E293B">③ 收到 {ya} 后算共享密钥：</text>
  <rect x="522" y="129" width="196" height="44" rx="5" fill="#ECFDF5" stroke="#15803D"/>
  <text x="620" y="147" text-anchor="middle" font-size="10.8" font-weight="700" fill="#15803D">{kb} = {ya_xb} mod q</text>
  <text x="620" y="164" text-anchor="middle" font-size="9.2" fill="#166534">= {a_xaxb} mod q</text>

  <!-- Middle exchange arrows: strictly BELOW ① (y=94) and PERFECTLY centered on pills -->
  <line x1="230" y1="98" x2="508" y2="98" stroke="#B45309" stroke-width="2" marker-end="url(#dh-a)"/>
  <rect x="302" y="88" width="136" height="20" rx="4.5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.1"/>
  <text x="370" y="101.5" text-anchor="middle" font-size="9.6" font-weight="700" fill="#92400E">② 公开传送 {ya} →</text>

  <line x1="510" y1="122" x2="232" y2="122" stroke="#B45309" stroke-width="2" marker-end="url(#dh-a)"/>
  <rect x="302" y="112" width="136" height="20" rx="4.5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.1"/>
  <text x="370" y="125.5" text-anchor="middle" font-size="9.6" font-weight="700" fill="#92400E">← 公开传送 {yb} ②</text>

  <!-- Eve warning box -->
  <rect x="242" y="138" width="256" height="44" rx="6" fill="#FEF2F2" stroke="#FCA5A5" stroke-dasharray="3,2"/>
  <text x="370" y="154" text-anchor="middle" font-size="9.2" font-weight="700" fill="#B91C1C">公开截获：q, α, {ya}, {yb}（无私钥无法直接求 K）</text>
  <text x="370" y="171" text-anchor="middle" font-size="9.6" font-weight="700" fill="#15803D">双向核验：{ka} 与 {kb} 必须严格相等</text>
</svg>'''


def svg_dh_mitm() -> str:
    """New P20 visual sequence diagram for Diffie-Hellman Man-in-the-Middle (MITM) attack."""
    xa = f'X{_sub("A")}'
    xb = f'X{_sub("B")}'
    ya = f'Y{_sub("A")}'
    yb = f'Y{_sub("B")}'
    xe1 = f'X{_sub("E1")}'
    xe2 = f'X{_sub("E2")}'
    ye1 = f'Y{_sub("E1")}'
    ye2 = f'Y{_sub("E2")}'
    k1 = f'K{_sub("1")}'
    k2 = f'K{_sub("2")}'
    return f'''
<svg viewBox="0 0 740 226" class="diagram">
  <defs>
    <marker id="mt-r" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#DC2626"/>
    </marker>
    <marker id="mt-o" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#B45309"/>
    </marker>
    <marker id="mt-g" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M0 1 L10 5 L0 9 z" fill="#15803D"/>
    </marker>
    <marker id="mt-b" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M0 1 L10 5 L0 9 z" fill="#1D4ED8"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="224" rx="8" fill="#F8FAFC" stroke="#FCA5A5" stroke-width="1.2"/>

  <!-- Top title pill -->
  <rect x="116" y="8" width="508" height="24" rx="12" fill="#FEF2F2" stroke="#DC2626"/>
  <text x="370" y="23.5" text-anchor="middle" font-size="10" font-weight="700" fill="#B91C1C">中间人攻击 (MITM) 拦截替换与双密钥流向图（括号内为上方 10.1 算例：q = 71, α = 7）</text>

  <!-- Left: Alice -->
  <rect x="14" y="40" width="166" height="174" rx="7" fill="#FFFFFF"/>
  {_top_bar(14, 40, 166, 24, 7, "#0F766E")}
  <rect x="14" y="40" width="166" height="174" rx="7" fill="none" stroke="#0F766E" stroke-width="1.3"/>
  <text x="97" y="55.5" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">甲方 A（不知情）</text>
  <text x="24" y="79" font-size="9.3" fill="#334155">私钥：{xa} <tspan fill="#64748B">(5)</tspan></text>
  <text x="24" y="95" font-size="9.3" font-weight="700" fill="#0F766E">算公钥：{ya} (51)</text>
  <line x1="24" y1="106" x2="170" y2="106" stroke="#E2E8F0"/>
  <text x="24" y="122" font-size="8.8" fill="#475569">收到假公钥 {ye1} (59)</text>
  <text x="24" y="136" font-size="8.4" fill="#94A3B8">（误以为来自乙方 B）</text>
  <rect x="22" y="146" width="150" height="34" rx="4.5" fill="#ECFDF5" stroke="#15803D"/>
  <text x="97" y="161" text-anchor="middle" font-size="9.4" font-weight="700" fill="#15803D">{k1} = {ye1}{_sup_sub("X","A")} mod q</text>
  <text x="97" y="174" text-anchor="middle" font-size="8.8" font-weight="700" fill="#166534">= 59{_sup("5")} mod 71 = 23</text>
  <text x="97" y="201" text-anchor="middle" font-size="8.5" fill="#0F766E">用 {k1} 加密发出密文</text>

  <!-- Center: Eve (Attacker) -->
  <rect x="272" y="40" width="196" height="174" rx="7" fill="#FFFFFF"/>
  {_top_bar(272, 40, 196, 24, 7, "#B91C1C")}
  <rect x="272" y="40" width="196" height="174" rx="7" fill="none" stroke="#B91C1C" stroke-width="1.5"/>
  <text x="370" y="55.5" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">攻击者 Eve（截获替换）</text>
  <text x="370" y="78" text-anchor="middle" font-size="9.1" font-weight="700" fill="#B91C1C">① 自选私钥：{xe1} (3), {xe2} (2)</text>
  <text x="370" y="94" text-anchor="middle" font-size="9.1" fill="#334155">算假公钥：{ye1} (59), {ye2} (49)</text>
  <line x1="282" y1="104" x2="458" y2="104" stroke="#FECACA"/>
  <text x="370" y="119" text-anchor="middle" font-size="9.1" font-weight="700" fill="#B91C1C">② 拦 {ya} 发 {ye2} ｜ 拦 {yb} 发 {ye1}</text>
  <rect x="280" y="128" width="180" height="44" rx="5" fill="#FEF2F2" stroke="#FCA5A5"/>
  <text x="370" y="142" text-anchor="middle" font-size="9" font-weight="700" fill="#15803D">③ A↔Eve：{k1} = {ya}{_sup_sub("X","E1")} = 23</text>
  <text x="370" y="156" text-anchor="middle" font-size="9" font-weight="700" fill="#1D4ED8">③ B↔Eve：{k2} = {yb}{_sup_sub("X","E2")} = 16</text>
  <text x="370" y="168" text-anchor="middle" font-size="7.9" fill="#991B1B">（分别与 A、B 双向核验一致）</text>
  <rect x="280" y="179" width="180" height="27" rx="4.5" fill="#991B1B"/>
  <text x="370" y="191.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="#FFFFFF">④ 中继：用 {k1} 解密偷看/篡改</text>
  <text x="370" y="202.5" text-anchor="middle" font-size="8.3" fill="#FEE2E2">再用 {k2} 重加密转发给 B</text>

  <!-- Right: Bob -->
  <rect x="560" y="40" width="166" height="174" rx="7" fill="#FFFFFF"/>
  {_top_bar(560, 40, 166, 24, 7, "#1D4ED8")}
  <rect x="560" y="40" width="166" height="174" rx="7" fill="none" stroke="#1D4ED8" stroke-width="1.3"/>
  <text x="643" y="55.5" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">乙方 B（不知情）</text>
  <text x="570" y="79" font-size="9.3" fill="#334155">私钥：{xb} <tspan fill="#64748B">(12)</tspan></text>
  <text x="570" y="95" font-size="9.3" font-weight="700" fill="#1D4ED8">算公钥：{yb} (4)</text>
  <line x1="570" y1="106" x2="716" y2="106" stroke="#E2E8F0"/>
  <text x="570" y="122" font-size="8.8" fill="#475569">收到假公钥 {ye2} (49)</text>
  <text x="570" y="136" font-size="8.4" fill="#94A3B8">（误以为来自甲方 A）</text>
  <rect x="568" y="146" width="150" height="34" rx="4.5" fill="#EFF6FF" stroke="#1D4ED8"/>
  <text x="643" y="161" text-anchor="middle" font-size="9.4" font-weight="700" fill="#1D4ED8">{k2} = {ye2}{_sup_sub("X","B")} mod q</text>
  <text x="643" y="174" text-anchor="middle" font-size="8.8" font-weight="700" fill="#1E40AF">= 49{_sup("12")} mod 71 = 16</text>
  <text x="643" y="201" text-anchor="middle" font-size="8.5" fill="#1D4ED8">用 {k2} 解密收到的密文</text>

  <!-- Exchange Arrows: Left gap (180..272) & Right gap (468..560) -->
  <!-- Row A->Eve->B (intercept YA, send YE2) -->
  <line x1="182" y1="90" x2="266" y2="90" stroke="#B45309" stroke-width="1.8" marker-end="url(#mt-o)"/>
  <text x="224" y="84" text-anchor="middle" font-size="8.4" font-weight="700" fill="#92400E">发 {ya} (51)</text>
  <line x1="470" y1="90" x2="554" y2="90" stroke="#DC2626" stroke-width="1.8" stroke-dasharray="4,2" marker-end="url(#mt-r)"/>
  <text x="512" y="84" text-anchor="middle" font-size="8.4" font-weight="700" fill="#DC2626">伪发 {ye2} (49)</text>

  <!-- Row B->Eve->A (intercept YB, send YE1) -->
  <line x1="558" y1="122" x2="474" y2="122" stroke="#B45309" stroke-width="1.8" marker-end="url(#mt-o)"/>
  <text x="516" y="116" text-anchor="middle" font-size="8.4" font-weight="700" fill="#92400E">发 {yb} (4)</text>
  <line x1="270" y1="122" x2="186" y2="122" stroke="#DC2626" stroke-width="1.8" stroke-dasharray="4,2" marker-end="url(#mt-r)"/>
  <text x="228" y="116" text-anchor="middle" font-size="8.4" font-weight="700" fill="#DC2626">伪发 {ye1} (59)</text>

  <!-- Resulting two separate channels (pills centered cleanly on double arrows) -->
  <line x1="186" y1="163" x2="266" y2="163" stroke="#15803D" stroke-width="2" marker-start="url(#mt-g)" marker-end="url(#mt-g)"/>
  <rect x="197" y="154" width="58" height="18" rx="4" fill="#DCFCE7" stroke="#16A34A"/>
  <text x="226" y="166" text-anchor="middle" font-size="8.8" font-weight="700" fill="#15803D">{k1} = 23</text>

  <line x1="474" y1="163" x2="554" y2="163" stroke="#1D4ED8" stroke-width="2" marker-start="url(#mt-b)" marker-end="url(#mt-b)"/>
  <rect x="485" y="154" width="58" height="18" rx="4" fill="#DBEAFE" stroke="#1D4ED8"/>
  <text x="514" y="166" text-anchor="middle" font-size="8.8" font-weight="700" fill="#1D4ED8">{k2} = 16</text>

  <!-- Relay arrow labels at bottom -->
  <line x1="182" y1="196" x2="266" y2="196" stroke="#0F766E" stroke-width="1.4" stroke-dasharray="3,2" marker-end="url(#mt-g)"/>
  <text x="224" y="191" text-anchor="middle" font-size="7.8" fill="#0F766E">E({k1}, M)</text>
  <line x1="470" y1="196" x2="554" y2="196" stroke="#1D4ED8" stroke-width="1.4" stroke-dasharray="3,2" marker-end="url(#mt-b)"/>
  <text x="512" y="191" text-anchor="middle" font-size="7.8" fill="#1D4ED8">E({k2}, M)</text>
</svg>'''


def svg_elgamal_flow() -> str:
    """Full-width 740 ElGamal Encryption, Decryption, and Reverse-k Diagram (crisp typography)."""
    xb = f'X{_sub("B")}'
    yb = f'Y{_sub("B")}'
    ktmp = f'K{_sub("tmp")}'
    c1 = f'C{_sub("1")}'
    c2 = f'C{_sub("2")}'
    a_xb = f'α{_sup_sub("X", "B")}'
    a_k = f'α{_sup("k")}'
    yb_k = f'Y{_sub("B")}{_sup("k")}'
    c1_xb = f'C{_sub("1")}{_sup_sub("X", "B")}'
    ktmp_inv = f'K{_sub("tmp")}{_sup("−1")}'
    return f'''
<svg viewBox="0 0 740 178" class="diagram">
  <defs>
    <marker id="el-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0 1 L10 5 L0 9 z" fill="#15803D"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="738" height="176" rx="8" fill="#F8FAFC" stroke="#86EFAC" stroke-width="1.2"/>

  <!-- Top public key pill -->
  <rect x="116" y="8" width="508" height="24" rx="12" fill="#DCFCE7" stroke="#16A34A"/>
  <text x="370" y="23.5" text-anchor="middle" font-size="10.2" font-weight="700" fill="#166534">接收方 B 公钥：&#123;q, α, {yb}&#125;（其中 {yb} = {a_xb} mod q，私钥 {xb} 仅 B 知道）</text>

  <!-- Left: Sender Encryption Card -->
  <rect x="14" y="39" width="280" height="129" rx="6" fill="#FFFFFF"/>
  {_top_bar(14, 39, 280, 23, 6, "#15803D")}
  <rect x="14" y="39" width="280" height="129" rx="6" fill="none" stroke="#15803D" stroke-width="1.4"/>
  <text x="154" y="54" text-anchor="middle" font-size="10.2" font-weight="700" fill="#FFFFFF">发送方加密明文 M（选随机数 k）</text>

  <rect x="23" y="68" width="262" height="35" rx="4.5" fill="#FEF3C7" stroke="#F59E0B"/>
  <text x="154" y="81.5" text-anchor="middle" font-size="9.4" font-weight="700" fill="#92400E">① 临时共享密钥（非密文）</text>
  <text x="154" y="96.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1E293B">{ktmp} = {yb_k} mod q</text>

  <rect x="23" y="109" width="262" height="38" rx="4.5" fill="#F0FDF4" stroke="#16A34A"/>
  <text x="154" y="122.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#15803D">② 密文有序对 C = ({c1}, {c2})</text>
  <text x="154" y="139" text-anchor="middle" font-size="10.2" font-weight="700" fill="#1E293B">{c1} = {a_k} mod q  ｜  {c2} = M · {ktmp} mod q</text>

  <text x="154" y="161" text-anchor="middle" font-size="8.8" font-weight="700" fill="#B91C1C">每次加密须换新 k（复用可按 M{_sub("2")}≡M{_sub("1")}C{_sub("2")}′C{_sub("2")}{_sup("−1")} 求明文）</text>

  <!-- Arrow Sender -> Receiver (centered on Receiver Decryption card) -->
  <line x1="296" y1="88" x2="360" y2="88" stroke="#15803D" stroke-width="2" marker-end="url(#el-g)"/>
  <rect x="299" y="63" width="58" height="20" rx="4.5" fill="#15803D"/>
  <text x="328" y="76.5" text-anchor="middle" font-size="9.6" font-weight="700" fill="#FFFFFF">({c1}, {c2})</text>

  <!-- Right Top: Receiver Decryption Card -->
  <rect x="366" y="39" width="360" height="78" rx="6" fill="#FFFFFF"/>
  {_top_bar(366, 39, 360, 22, 6, "#1D4ED8")}
  <rect x="366" y="39" width="360" height="78" rx="6" fill="none" stroke="#1D4ED8" stroke-width="1.3"/>
  <text x="546" y="53.5" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">接收方 B 解密（或验算恢复明文）</text>
  <text x="378" y="76" font-size="10" fill="#1E293B">① 恢复临时密钥：<tspan font-weight="700" fill="#1D4ED8">{ktmp} = {c1_xb} mod q</tspan></text>
  <text x="378" y="94" font-size="10" fill="#1E293B">② 乘逆元去掩码：<tspan font-weight="700" fill="#15803D">M = {c2} · {ktmp_inv} mod q</tspan></text>
  <text x="378" y="109.5" font-size="8.8" fill="#64748B">原理：{c1_xb} = ({a_k}){_sup_sub("X", "B")} = ({a_xb}){_sup("k")} = {yb_k} = {ktmp}</text>

  <!-- Right Bottom: Exam variant Card (Reverse k from C1) -->
  <rect x="366" y="122" width="360" height="46" rx="6" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.2"/>
  <text x="378" y="136.5" font-size="9.6" font-weight="700" fill="#B91C1C">[变体 · 习题 10.6(b)] 已知 {c1} 和明文 M，求 {c2}</text>
  <text x="378" y="150.5" font-size="9.1" fill="#334155">① 试算 α{_sup("1")}, α{_sup("2")}, α{_sup("3")}… mod q 直到等于 {c1} → 得出指数 k；</text>
  <text x="378" y="163" font-size="9.1" fill="#334155">② 代入算 {ktmp} = {yb_k} mod q → 再算 {c2} = M · {ktmp} mod q。</text>
</svg>'''
