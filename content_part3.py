"""Module 04 (Elliptic Curve Arithmetic), Module 05 (Diffie-Hellman), and Module 06 (ElGamal & Master Index)."""
from helpers import (
    kbd, kstep, nw, qref, sec_ref, prob_ref, step_badge,
    module_banner, type_header, info_grid, method_box, calc_tip, pitfall_box, orig_problem,
)
from svg_diagrams import svg_ecc_geometry, svg_dh_sequence, svg_dh_mitm, svg_elgamal_flow


def _build_ecdh_ecc_bonus(color: str) -> str:
    """ECDH & ECC encryption/decryption formulas with worked numeric examples reusing E_11(1,6)."""
    return method_box(
        "ECDH 密钥交换 &amp; ECC 加解密公式（附 E₁₁(1, 6) 完整数字算例）",
        f'''
        <p style="margin:0 0 3.5pt 0;"><b>【小素数模逆速查入口】</b>计算斜率 λ 分母逆元时，<i>p</i> ≤ 23 直接查桌角 {qref("ecc-inv")}；若 <i>p</i> &gt; 23 改用 {sec_ref("t2-2", "3列表格法", after="。")}</p>
        <div class="steps-2col">
          <div>
            <div class="sub-h" style="color:{color};">① ECDH 密钥交换（与 DH 逻辑完全平行）</div>
            <p style="margin:0 0 3pt 0;">公开 <i>E<sub>p</sub></i>(<i>a, b</i>) 与基点 <i>G</i>：甲选私钥 <i>n<sub>A</sub></i> 算公钥 <b><i>P<sub>A</sub></i> = <i>n<sub>A</sub>G</i></b>，乙选 <i>n<sub>B</sub></i> 算 <b><i>P<sub>B</sub></i> = <i>n<sub>B</sub>G</i></b>；互换公钥后算共享点 <b><i>K</i> = <i>n<sub>A</sub>P<sub>B</sub></i> = <i>n<sub>B</sub>P<sub>A</sub></i> = (<i>n<sub>A</sub>n<sub>B</sub></i>)<i>G</i></b>（双方坐标必一致）。</p>
            <div class="worked-strip" style="background:#FEF2F2; border-color:#FCA5A5; border-left-color:{color};">
              <b>算例（沿用 10.14：<i>E</i><sub>11</sub>(1,6), <i>G</i>=(2,7)）：</b><br>
              甲选 <i>n<sub>A</sub></i>=2 ⇒ <i>P<sub>A</sub></i>=2<i>G</i>=<b>(5, 2)</b>；乙选 <i>n<sub>B</sub></i>=3 ⇒ <i>P<sub>B</sub></i>=3<i>G</i>=<b>(8, 3)</b>。<br>
              甲算 <i>K</i>=2<i>P<sub>B</sub></i>=倍点(8,3)：λ=(3×64+1)·6<sup>−1</sup>≡6×2≡<b>1</b>，<i>x</i><sub>3</sub>=1−16≡<b>7</b>，<i>y</i><sub>3</sub>=1(8−7)−3≡<b>9</b> ⇒ <b><i>K</i> = (7, 9)</b>（乙算 3<i>P<sub>A</sub></i>=6<i>G</i>=(7,9) ✓）。
            </div>
          </div>
          <div>
            <div class="sub-h" style="color:#0F766E;">② ECC 加密与解密（类比 ElGamal 点运算版）</div>
            <p style="margin:0 0 3pt 0;">接收方公钥 <i>P<sub>B</sub></i> = <i>n<sub>B</sub>G</i>。加密明文点 <i>P<sub>m</sub></i>（选随机数 <i>k</i>）得密文点对 <b><i>C</i> = (<i>C</i><sub>1</sub>, <i>C</i><sub>2</sub>) = (<i>kG</i>, <i>P<sub>m</sub></i> + <i>kP<sub>B</sub></i>)</b>；解密用点减法 <b><i>P<sub>m</sub></i> = <i>C</i><sub>2</sub> − <i>n<sub>B</sub>C</i><sub>1</sub> = <i>C</i><sub>2</sub> + (−<i>n<sub>B</sub>C</i><sub>1</sub>)</b>。</p>
            <div class="worked-strip" style="background:#F0FDFA; border-color:#5EEAD4; border-left-color:#0F766E;">
              <b>算例（<i>n<sub>B</sub></i>=2 ⇒ <i>P<sub>B</sub></i>=(5,2)，加密 <i>P<sub>m</sub></i>=(7,9)，选 <i>k</i>=2）：</b><br>
              • 加密：<i>C</i><sub>1</sub>=2<i>G</i>=<b>(5,2)</b>；<i>kP<sub>B</sub></i>=4<i>G</i>=倍点(5,2)=<b>(10,2)</b>；<i>C</i><sub>2</sub>=(7,9)+(10,2)（λ=(2−9)·3<sup>−1</sup>=4×4≡5）⇒ <b><i>C</i><sub>2</sub>=(8,8)</b>。<br>
              • 解密：−<i>n<sub>B</sub>C</i><sub>1</sub>=−(10,2)=<b>(10,9)</b>；(8,8)+(10,9)（λ=1·2<sup>−1</sup>=6）⇒ <b><i>P<sub>m</sub></i>=(7,9)</b> ✓。
            </div>
          </div>
        </div>''',
        color
    )


def build_module_04() -> str:
    C = "#B91C1C"
    L = "#FEF2F2"
    k_calc = kbd("CALC")
    k_eq = kbd("=")

    parts = [
        '<section class="page-section page-m4">',
        module_banner(
            "04", "椭圆曲线计算", "Elliptic Curve Arithmetic over Fp", C, L,
            "素曲线非奇异性检验、倍点 2G、异点加 P+Q、多倍点 kG、列举曲线全部点与 ECDH/ECC 加解密 | 原题：10.14",
            "sec-m4"
        ),
        type_header("题型 4.1", "有限域素曲线 Ep(a, b) 上的倍点 2G、点加 3G、多倍点 kG 与列点", C, "t4-1", [("习题 10.14", "p-10-14"), "斜率需模逆"]),
        info_grid(
            "<ul>"
            "<li>出现 <b><i>E<sub>p</sub></i>(<i>a</i>, <i>b</i>)</b> 或方程 <i>y</i><sup>2</sup> ≡ <i>x</i><sup>3</sup> + <i>ax</i> + <i>b</i> (mod <i>p</i>)。</li>"
            "<li>常见问法：① 已知基点 <i>G</i>（或 <i>P</i>）求 2<i>G</i>, 3<i>G</i>, <i>kG</i> 或 <i>P</i>+<i>Q</i>；② 列举曲线上全部点或求基点的阶；③ ECDH / ECC 加解密。</li>"
            "</ul>",
            "<ul>"
            "<li><b>记号解读：</b><i>E</i><sub>11</sub>(1, 6) 表示 <i>p</i>=11, <i>a</i>=1, <i>b</i>=6，方程 <i>y</i><sup>2</sup> ≡ <i>x</i><sup>3</sup> + <i>x</i> + 6 (mod 11)。</li>"
            "<li><b>负元、减法与无穷远点：</b>−<i>P</i> = (<i>x</i>, −<i>y</i> mod <i>p</i>)；点减法 <b><i>P</i> − <i>Q</i> = <i>P</i> + (−<i>Q</i>)</b>；<i>P</i> + (−<i>P</i>) = <b><i>O</i></b>，且 <b><i>P</i> + <i>O</i> = <i>P</i></b>。</li>"
            "<li><b>点的阶：</b>使 <i>nG</i> = <i>O</i> 成立的最小正整数 <i>n</i>。</li>"
            "</ul>"
        ),
        svg_ecc_geometry(),
        method_box(
            f'椭圆曲线倍点与点加 6 步流程 {prob_ref("p-10-14", "原题 10.14")}',
            f'''
            <ol class="step-list">
              <li><b>检曲线非奇异：</b>计算 <b>4<i>a</i><sup>3</sup> + 27<i>b</i><sup>2</sup> mod <i>p</i></b>，确认结果 <b>≠ 0</b>（保证曲线光滑无尖点或自交，切线斜率才有意义）。</li>
              <li><b>检基点在曲线上：</b>分别算 <i>y<sub>G</sub></i><sup>2</sup> mod <i>p</i> {qref("t4")} 与 (<i>x<sub>G</sub></i><sup>3</sup> + <i>ax<sub>G</sub></i> + <i>b</i>) mod <i>p</i>，确认相等。</li>
              <li><b>分子分母先 mod <i>p</i>，再求分母逆元得斜率 λ</b>（查 {qref("ecc-inv")}；若 <i>p</i> &gt; 23 用 {sec_ref("t2-2", "3列表格法")}）：
                <br>• <b>2<i>P</i>（倍点）</b>：分子 = (3<i>x</i><sub>1</sub><sup>2</sup> + <i>a</i>) mod <i>p</i>；分母 = (2<i>y</i><sub>1</sub>) mod <i>p</i>；λ ≡ 分子 × 分母<sup>−1</sup> (mod <i>p</i>)；
                <br>• <b><i>P</i> + <i>Q</i>（异点）</b>：分子 = (<i>y</i><sub>2</sub> − <i>y</i><sub>1</sub>) mod <i>p</i>；分母 = (<i>x</i><sub>2</sub> − <i>x</i><sub>1</sub>) mod <i>p</i>；λ ≡ 分子 × 分母<sup>−1</sup> (mod <i>p</i>)。</li>
              <li><b>算新坐标（算 λ<sup>2</sup> {qref("t4")}，负数加 <i>p</i> 化正 {qref("c2")}）：</b>
                <br><b><i>x</i><sub>3</sub> ≡ (λ<sup>2</sup> − <i>x</i><sub>1</sub> − <i>x</i><sub>2</sub>) mod <i>p</i></b>（倍点即 λ<sup>2</sup> − 2<i>x</i><sub>1</sub>）；&nbsp;
                <b><i>y</i><sub>3</sub> ≡ [λ(<i>x</i><sub>1</sub> − <i>x</i><sub>3</sub>) − <i>y</i><sub>1</sub>] mod <i>p</i></b>。</li>
              <li><b>代回曲线验算并复核 <i>y</i><sub>3</sub>：</b>验 <i>y</i><sub>3</sub><sup>2</sup> ≡ <i>x</i><sub>3</sub><sup>3</sup> + <i>ax</i><sub>3</sub> + <i>b</i> (mod <i>p</i>)；因 (−<i>y</i>)<sup>2</sup> ≡ <i>y</i><sup>2</sup>，<b>误算成负元 −<i>R</i> 也会通过方程检验</b>，必须再单核一次 <i>y</i><sub>3</sub> ≡ λ(<i>x</i><sub>1</sub> − <i>x</i><sub>3</sub>) − <i>y</i><sub>1</sub> (mod <i>p</i>) 的符号。</li>
              <li><b>多倍点 <i>kG</i> 拆分：</b>
                <span class="kchip-row">
                  <span><b>2<i>G</i></b> = 倍点(<i>G</i>)</span>
                  <span><b>3<i>G</i></b> = <i>G</i> + 2<i>G</i></span>
                  <span><b>4<i>G</i></b> = 倍点(2<i>G</i>)</span>
                  <span><b>5<i>G</i></b> = 4<i>G</i> + <i>G</i></span>
                  <span><b>6<i>G</i></b> = 倍点(3<i>G</i>)</span>
                  <span><b>7<i>G</i></b> = 6<i>G</i> + <i>G</i></span>
                  <span><b>8<i>G</i></b> = 倍点(4<i>G</i>)</span>
                </span>
                <div style="margin-top:2.5pt; font-size:7.3pt; color:#475569;"><b>通用 <i>kG</i>（二进制倍加）：</b>偶数 = 倍点((<i>k</i>/2)<i>G</i>)，奇数 = <i>G</i> + (<i>k</i>−1)<i>G</i>（如 9<i>G</i>=8<i>G</i>+<i>G</i>，10<i>G</i>=倍点(5<i>G</i>)）。</div>
              </li>
            </ol>''',
            C, sec_id="m4-1"
        ),
        calc_tip(f"先输入曲线右端 <code>X³+aX+b</code>（如 <code>X³+X+6</code>），算出新点 (<i>x, y</i>) 后按 {k_calc} {qref('c5-calc')} 输 <i>x</i>，结果再 <code class=\"nw\">÷R <i>p</i></code> {qref('c1')} 对照 <i>y</i>² mod <i>p</i> {qref('t4')} 验 <i>x</i> 与 |<i>y</i>|，再单核 <i>y</i><sub>3</sub> 符号。"),
        pitfall_box(f"① <b>纵坐标易错：</b><i>y</i><sub>3</sub> ≡ λ(<i>x</i><sub>1</sub> − <i>x</i><sub>3</sub>) − <i>y</i><sub>1</sub> (mod <i>p</i>)，勿把 (<i>x</i><sub>1</sub> − <i>x</i><sub>3</sub>) 写成 (<i>x</i><sub>3</sub> − <i>x</i><sub>1</sub>)，也勿漏掉翻折取反。<br>② <b>负分母处理：</b>如 <i>x</i><sub>2</sub> − <i>x</i><sub>1</sub> = −3 (mod 11)，先加 <i>p</i> 化正 {qref('c2')}（−3+11=8）再求 8<sup>−1</sup> {qref('ecc-inv', after='，')}或分子分母同乘 −1 变正分母再求逆。<br>③ <b>算 3<i>G</i> 必须用异点加法：</b>3<i>G</i> = <i>G</i> + 2<i>G</i> 横坐标不同，不可套倍点公式。"),
        orig_problem(
            "10.14", "计算椭圆曲线上的 2G 与 3G（教材 P215）", "p-10-14",
            "在椭圆曲线 <i>E</i><sub>11</sub>(1, 6) 上，给定点 <i>G</i> = (2, 7)，计算 2<i>G</i> 和 3<i>G</i>。（曲线方程为 <i>y</i><sup>2</sup> ≡ <i>x</i><sup>3</sup> + <i>x</i> + 6 (mod 11)）",
            f'''
            <p>{step_badge("步骤①② 检非奇异 + 检基点", C, L)}4<i>a</i><sup>3</sup>+27<i>b</i><sup>2</sup> = 4+27×36 = 976 ≡ 8 ≠ 0 (mod 11) 非奇异 ✓；基点 <i>G</i>(2,7)：7<sup>2</sup>=49≡5，2<sup>3</sup>+2+6=16≡5，在曲线上 ✓。</p>
            <p>{step_badge("步骤③④·倍点公式算 2G", C, L)}<i>x</i><sub>1</sub>=2, <i>y</i><sub>1</sub>=7 ≠ 0：<br>
            • <b>③ 斜率 λ：</b>分子 3<i>x</i><sub>1</sub><sup>2</sup>+<i>a</i> = 13 ≡ 2，分母 2<i>y</i><sub>1</sub> = 14 ≡ 3 (mod 11)；查 {qref("ecc-inv")} 得 3<sup>−1</sup> ≡ <b>4</b> ⇒ λ ≡ 2×4 = <b>8</b> (mod 11)。<br>
            • <b>④ 坐标：</b><i>x</i><sub>2<i>G</i></sub> ≡ 8<sup>2</sup> − 2×2 = 60 ≡ <b>5</b>；<i>y</i><sub>2<i>G</i></sub> ≡ 8(2 − 5) − 7 = −31 ≡ −31+33 = <b>2</b> (mod 11) {qref("c2")} ⇒ <b>2<i>G</i> = (5, 2)</b>。</p>
            <p>{step_badge("步骤⑥拆分 + ③④·异点公式算 3G", "#0F766E", "#F0FDFA")}按步骤⑥拆为 3<i>G</i> = <i>G</i>(2, 7) + 2<i>G</i>(5, 2)（<i>x</i><sub>1</sub>≠<i>x</i><sub>2</sub>，用异点公式）：<br>
            • <b>③ 斜率 λ：</b>(<i>y</i><sub>2</sub>−<i>y</i><sub>1</sub>)(<i>x</i><sub>2</sub>−<i>x</i><sub>1</sub>)<sup>−1</sup> = (2−7)(5−2)<sup>−1</sup> = (−5)×3<sup>−1</sup>；复用上步 3<sup>−1</sup>≡<b>4</b> 得 (−5)×4 = −20 ≡ −20+22 = <b>2</b> (mod 11) {qref("c2", after="。")}<br>
            • <b>④ 坐标：</b><i>x</i><sub>3<i>G</i></sub> ≡ 2<sup>2</sup> − 2 − 5 = −3 ≡ −3+11 = <b>8</b>；<i>y</i><sub>3<i>G</i></sub> ≡ 2(2 − 8) − 7 = −19 ≡ −19+22 = <b>3</b> (mod 11) ⇒ <b>3<i>G</i> = (8, 3)</b>。</p>
            <p>{step_badge("步骤⑤ 代回曲线验算并复核 y₃", C, L)}2<i>G</i>(5,2)：2<sup>2</sup>≡4，5<sup>3</sup>+5+6=136≡4 ✓（单核 8×(−3)−7=−31≡2 非负元）；3<i>G</i>(8,3)：3<sup>2</sup>≡9，8<sup>3</sup>+8+6=526≡9 ✓（单核 2×(−6)−7=−19≡3 非负元）。</p>''',
            "<b>2<i>G</i> = (5, 2)，&nbsp; 3<i>G</i> = (8, 3)</b>",
            color=C, method_anchor="m4-1", method_page_key="t4-1", method_label="椭圆曲线 6 步流程 ①→⑥",
            params_html="素数 <i>p</i> = 11，系数 <i>a</i> = 1, <i>b</i> = 6，基点 <i>G</i> = (<i>x</i><sub>1</sub>, <i>y</i><sub>1</sub>) = (2, 7)"
        ),
        _build_ecdh_ecc_bonus(C),
        method_box(
            "拓展题型：列举椭圆曲线 Ep(a, b) 上的全部点",
            f'''
            <ol class="step-list">
              <li><b>一步出表（推荐 <code>MENU 7</code> 表格 {qref("c7")}）：</b>按 {kstep("MENU","7")} 输 <code>f(x)=x³+ax+b</code>、<code>g(x)=x²</code>，设 <code>0 ~ p−1</code> 步长 <code>1</code>（双函数最多 30 行，覆盖 <i>p</i>≤29），一次扫出全部右端 <i>R</i> 与 <i>y</i>²（完后 {kstep("MENU","1")} 切回）。</li>
              <li><b>取模整理（或 <code>CALC</code> 逐代）：</b><i>y</i>² mod <i>p</i> 只需看 0~(<i>p</i>−1)/2（因 (<i>p</i>−<i>y</i>)<sup>2</sup>≡<i>y</i><sup>2</sup> 成对出现）；右端用 <code>÷R <i>p</i></code> {qref("c1")} 化至 0~<i>p</i>−1。</li>
              <li><b>查表配对 + 补 <i>O</i>：</b><i>R</i> = 0 得 1 点 (<i>x</i>, 0)；<i>R</i> 在平方表中得 2 点 (<i>x</i>, <i>y</i>), (<i>x</i>, <i>p</i>−<i>y</i>)；未出现则无点；最后加上无穷远点 <b><i>O</i></b>。</li>
            </ol>
            <p style="margin:3px 0 0 0; background:#FEF2F2; padding:3pt 6pt; border-radius:4pt;">
              <b>算例 <i>E</i><sub>7</sub>(1, 1)</b>（<i>y</i><sup>2</sup> ≡ <i>x</i><sup>3</sup>+<i>x</i>+1 mod 7，4+27=31≡3≠0 非奇异）：<br>
              平方表：0<sup>2</sup>=0；1<sup>2</sup>,6<sup>2</sup>≡<b>1</b>；2<sup>2</sup>,5<sup>2</sup>≡<b>4</b>；3<sup>2</sup>,4<sup>2</sup>≡<b>2</b>。代入 <i>x</i>=0..6 得 <i>R</i> = <b>1</b>, 3, <b>4</b>, 3, 6, 5, 6。<br>
              仅 <i>x</i>=0 (<i>R</i>=1) 与 <i>x</i>=2 (<i>R</i>=4) 命中 ⇒ 全部点为 <b>(0,1), (0,6), (2,2), (2,5), <i>O</i></b>（共 5 个点）。
            </p>''',
            C
        ),
        '</section>',
    ]
    return "\n".join(parts)


def build_module_05() -> str:
    C = "#B45309"
    L = "#FFFBEB"
    k_m3 = kstep("MENU", "3")

    parts = [
        '<section class="page-section page-m5">',
        module_banner(
            "05", "Diffie–Hellman 密钥交换", "Diffie–Hellman Key Exchange", C, L,
            "双方公钥计算、共享密钥双向核验、小参数试算破译、原根判定与求全部原根、MITM 计算 | 原题：10.1",
            "sec-m5"
        ),
        type_header("题型 5.1", "Diffie–Hellman 公钥生成与双方共享密钥计算", C, "t5-1", [("习题 10.1", "p-10-1"), "模幂运算"]),
        info_grid(
            "<ul>"
            "<li>出现「Diffie–Hellman / DH」「公开素数 <i>q</i>」「原根 α」「私钥 <i>X<sub>A</sub>, X<sub>B</sub></i>」「求公钥 <i>Y<sub>A</sub>, Y<sub>B</sub></i> 与共享密钥 <i>K</i>」。</li>"
            "<li><b>同义符号对照：</b>部分试卷记作素数 <b><i>p</i></b>、原根/生成元 <b><i>g</i></b>、私钥 <b><i>a, b</i></b>、公钥 <b><i>A, B</i></b>（计算完全相同）。</li>"
            "</ul>",
            "<ul>"
            "<li><b>原根 α：</b>α<sup>1</sup>, α<sup>2</sup>, …, α<sup><i>q</i>−1</sup> mod <i>q</i> 遍历 1 ~ <i>q</i>−1 所有整数。</li>"
            "<li><b>相等依据：</b>(α<sup><i>X<sub>B</sub></i></sup>)<sup><i>X<sub>A</sub></i></sup> ≡ α<sup><i>X<sub>A</sub>X<sub>B</sub></i></sup> ≡ (α<sup><i>X<sub>A</sub></i></sup>)<sup><i>X<sub>B</sub></i></sup> (mod <i>q</i>)。</li>"
            "</ul>"
        ),
        svg_dh_sequence(),
        method_box(
            f'Diffie–Hellman 计算与双向核验步骤 {prob_ref("p-10-1", "原题 10.1", show_page=False)}',
            f'''
            <ol class="step-list">
              <li><b>反复平方法算双方公钥（配合 {qref("t4")}{qref("c1")} 并复用幂次）：</b>
                <br>先算 <i>Y<sub>A</sub></i> = α<sup><i>X<sub>A</sub></i></sup> mod <i>q</i>；过程中算出的 α<sup>2</sup>, α<sup>4</sup>, α<sup>8</sup>… mod <i>q</i> 直接留给 <i>Y<sub>B</sub></i> = α<sup><i>X<sub>B</sub></i></sup> mod <i>q</i> 接着平方相乘，减少重复计算。</li>
              <li><b>先用较小私钥算共享密钥：</b>如 <i>X<sub>A</sub></i>=5 小于 <i>X<sub>B</sub></i>=12，先算 <i>K<sub>A</sub></i> = <i>Y<sub>B</sub></i><sup><i>X<sub>A</sub></i></sup> mod <i>q</i>。</li>
              <li><b>用另一方反向算 <i>K<sub>B</sub></i> = <i>Y<sub>A</sub></i><sup><i>X<sub>B</sub></i></sup> mod <i>q</i> 核验：</b>必须满足 <b><i>K<sub>A</sub></i> = <i>K<sub>B</sub></i></b>；若不等，立刻复查 <i>Y<sub>A</sub></i> 或 <i>Y<sub>B</sub></i>。</li>
              <li><b>变体（只给 <i>q, α, Y<sub>A</sub>, Y<sub>B</sub></i> 求共享密钥）：</b>
                <br>用迭代累乘取模 {qref("c5-iter")}（每乘一次 α 立刻 mod <i>q</i>）试算 α<sup>1</sup>, α<sup>2</sup>, α<sup>3</sup>… 找到满足 α<sup><i>X<sub>A</sub></i></sup> ≡ <i>Y<sub>A</sub></i> 的私钥 <i>X<sub>A</sub></i>，再算 <i>K</i> = <i>Y<sub>B</sub></i><sup><i>X<sub>A</sub></i></sup> mod <i>q</i>。</li>
            </ol>''',
            C, sec_id="m5-1"
        ),
        calc_tip(f"DH 全程为 4 次模幂运算：指数较大先用 {k_m3} 查 <b>BIN</b> {qref('c4')} 拆 2 的幂次和，每步平方后立即按 <code>÷R <i>q</i></code> 压回 0 ~ <i>q</i>−1 {qref('c1')}（手输余数，勿按 <code>Ans</code>）。"),
        pitfall_box("① <b>勿搞反底数：</b>算 <i>K<sub>A</sub></i> 是用<b>对方的公钥 <i>Y<sub>B</sub></i></b> 作底数、<b>自己的私钥 <i>X<sub>A</sub></i></b> 作指数（<i>Y<sub>B</sub></i><sup><i>X<sub>A</sub></i></sup>），不是 <i>Y<sub>A</sub></i><sup><i>X<sub>A</sub></i></sup>。<br>② <b>核对结果：</b>若题目未要求双向算，草稿纸也建议算另一侧确认 <i>K<sub>A</sub></i> = <i>K<sub>B</sub></i>。"),
        orig_problem(
            "10.1", "Diffie–Hellman 密钥交换（教材 P215）", "p-10-1",
            "A、B 使用 Diffie–Hellman 密钥交换。公开素数 <i>q</i> = 71，原根 α = 7。<br>(a) 若 A 的私钥 <i>X<sub>A</sub></i> = 5，求 A 的公钥 <i>Y<sub>A</sub></i>；(b) 若 B 的私钥 <i>X<sub>B</sub></i> = 12，求 B 的公钥 <i>Y<sub>B</sub></i>；(c) 求双方的共享密钥。",
            f'''
            <p>{step_badge("步骤① 算公钥 Y<sub>A</sub>", C, L)}<b>(a) <i>Y<sub>A</sub></i> = α<sup><i>X<sub>A</sub></i></sup> mod <i>q</i> = 7<sup>5</sup> mod 71（拆 2 的幂和 5=4+1 {sec_ref("sec-modexp", "反复平方法")}）：</b><br>
            7<sup>2</sup> = 49；&nbsp; 7<sup>4</sup> = 49<sup>2</sup> = 2401 = 33×71 + 58 ≡ 58 (mod 71) ⇒ <i>Y<sub>A</sub></i> ≡ 7<sup>4</sup>·7 = 58×7 = 406 = 5×71+51 ≡ <b>51</b> (mod 71)。</p>
            <p>{step_badge("步骤① 复用幂次算 Y<sub>B</sub>", C, L)}<b>(b) <i>Y<sub>B</sub></i> = α<sup><i>X<sub>B</sub></i></sup> mod <i>q</i> = 7<sup>12</sup> mod 71（拆 12=8+4，复用 7<sup>4</sup> ≡ 58）：</b><br>
            7<sup>8</sup> ≡ 58<sup>2</sup> = 3364 = 47×71 + 27 ≡ 27 (mod 71) ⇒ <i>Y<sub>B</sub></i> ≡ 7<sup>8</sup>·7<sup>4</sup> ≡ 27×58 = 1566 = 22×71+4 ≡ <b>4</b> (mod 71)。</p>
            <p><b>(c) 求共享密钥（先小私钥，再双向核验）：</b><br>
            • {step_badge("步骤② 小私钥先算 K<sub>A</sub>", "#15803D", "#F0FDF4")}<b><i>K<sub>A</sub></i> = <i>Y<sub>B</sub></i><sup><i>X<sub>A</sub></i></sup> = 4<sup>5</sup> mod 71（5=4+1）：</b>4<sup>2</sup>=16，4<sup>4</sup>=256=3×71+43≡43 ⇒ <i>K<sub>A</sub></i> ≡ 43×4 = 172 = 2×71+30 ≡ <b>30</b> (mod 71)。<br>
            • {step_badge("步骤③ 反向核验 K<sub>B</sub>", "#1D4ED8", "#EFF6FF")}<b><i>K<sub>B</sub></i> = <i>Y<sub>A</sub></i><sup><i>X<sub>B</sub></i></sup> = 51<sup>12</sup> mod 71（12=8+4）：</b>51<sup>2</sup>=2601=36×71+45≡45；51<sup>4</sup>≡45<sup>2</sup>=2025=28×71+37≡37；51<sup>8</sup>≡37<sup>2</sup>=1369=19×71+20≡20 ⇒ <i>K<sub>B</sub></i> ≡ 20×37 = 740 = 10×71+30 ≡ <b>30</b> (mod 71)。双方严格一致：<i>K<sub>A</sub></i> = <i>K<sub>B</sub></i> = 30 ✓。</p>''',
            "<b><i>Y<sub>A</sub></i> = 51，&nbsp; <i>Y<sub>B</sub></i> = 4，&nbsp; 共享密钥 <i>K<sub>A</sub></i> = <i>K<sub>B</sub></i> = 30</b>",
            color=C, method_anchor="m5-1", method_page_key="t5-1", method_label="DH 流程图 & 步骤 1→3",
            params_html="公开素数 <i>q</i> = 71，原根 α = 7，私钥 <i>X<sub>A</sub></i> = 5、<i>X<sub>B</sub></i> = 12"
        ),
        method_box(
            "拓展变体：原根判定 / 求全部原根 &amp; 中间人攻击 (MITM) 计算（含完整数字算例）",
            f'''
            <div class="steps-2col">
              <div>
                <div class="sub-h" style="color:#B45309;">【变体 ①】判定原根 &amp; 求素数 <i>q</i> 的全部原根</div>
                <ol class="step-list">
                  <li><b>检查范围并分解 <i>q</i>−1（FACT {qref("c3")}）：</b>确认 <b>2 ≤ α ≤ <i>q</i>−1</b>（即 gcd(α, <i>q</i>)=1），找出 <i>q</i>−1 的所有不同质因子 <i>p</i><sub>1</sub>, <i>p</i><sub>2</sub>, …（例：<i>q</i>=13 时 <i>q</i>−1=12=2<sup>2</sup>×3，质因子为 2, 3）。</li>
                  <li><b>计算关键幂次：</b>对每个 <i>p<sub>i</sub></i> 算 <b>α<sup>(<i>q</i>−1)/<i>p<sub>i</sub></i></sup> mod <i>q</i></b>（指数是 (<i>q</i>−1)/<i>p<sub>i</sub></i>）；<b>全部 ≠ 1</b> 则 α 是原根，只要有一个 ≡ 1 就不是。</li>
                  <li><b>求全部原根：</b>找到 1 个原根 <i>g</i> 后，对所有满足 <b>gcd(<i>k</i>, <i>q</i>−1) = 1</b> 的 <i>k</i> 计算 <b><i>g<sup>k</sup></i> mod <i>q</i></b>，总数为 <b>φ(<i>q</i>−1)</b>。</li>
                </ol>
                <div class="worked-strip" style="background:#FFFBEB; border-color:#FCD34D; border-left-color:#B45309;">
                  <b>【原根完整算例】求素数 <i>q</i> = 13 的全部原根：</b><br>
                  • <b>步骤①</b> <i>q</i>−1 = 12 = 2<sup>2</sup>×3，互异质因子为 2, 3。<br>
                  • <b>步骤②</b> 试 α = 2：2<sup>12/2</sup>=2<sup>6</sup>=64≡<b>12</b>≠1；2<sup>12/3</sup>=2<sup>4</sup>=16≡<b>3</b>≠1 ⇒ <b>2 是原根</b> ✓。<br>
                  • <b>步骤③</b> 与 12 互素的 <i>k</i> ∈ &#123;1, 5, 7, 11&#125;（共 φ(12)=4 个）：<br>
                  &nbsp;&nbsp;2<sup>1</sup>=<b>2</b>；2<sup>5</sup>=32≡<b>6</b>；2<sup>7</sup>=128=9×13+11≡<b>11</b>；2<sup>11</sup>≡2<sup>7</sup>·2<sup>4</sup>=11×3=33≡<b>7</b> (mod 13)。<br>
                  &nbsp;&nbsp;⇒ 模 13 全部原根为 <b>&#123;2, 6, 7, 11&#125;</b>。
                </div>
              </div>
              <div>
                <div class="sub-h" style="color:#B91C1C;">【变体 ②】中间人攻击 (MITM) 密钥计算流程</div>
                <ol class="step-list">
                  <li><b>攻击者选私钥：</b>Eve 选私钥 <i>X</i><sub><i>E</i>1</sub>, <i>X</i><sub><i>E</i>2</sub>（若题目只给 1 把私钥 <i>X<sub>E</sub></i>，令 <i>X</i><sub><i>E</i>1</sub>=<i>X</i><sub><i>E</i>2</sub>=<i>X<sub>E</sub></i>），算公钥 <i>Y</i><sub><i>E</i>1</sub> = α<sup><i>X</i><sub><i>E</i>1</sub></sup> mod <i>q</i>，<i>Y</i><sub><i>E</i>2</sub> = α<sup><i>X</i><sub><i>E</i>2</sub></sup> mod <i>q</i>。</li>
                  <li><b>拦截替换：</b>截获 A 的 <i>Y<sub>A</sub></i> 后发 <i>Y</i><sub><i>E</i>2</sub> 给 B；截获 B 的 <i>Y<sub>B</sub></i> 后发 <i>Y</i><sub><i>E</i>1</sub> 给 A。</li>
                  <li><b>建立两把共享密钥：</b>
                    <br>• A 与 Eve：<b><i>K</i><sub>1</sub> = <i>Y<sub>A</sub></i><sup><i>X</i><sub><i>E</i>1</sub></sup> mod <i>q</i> = <i>Y</i><sub><i>E</i>1</sub><sup><i>X<sub>A</sub></i></sup> mod <i>q</i></b>；
                    <br>• B 与 Eve：<b><i>K</i><sub>2</sub> = <i>Y<sub>B</sub></i><sup><i>X</i><sub><i>E</i>2</sub></sup> mod <i>q</i> = <i>Y</i><sub><i>E</i>2</sub><sup><i>X<sub>B</sub></i></sup> mod <i>q</i></b>。</li>
                  <li><b>中继通信：</b>Eve 用 <i>K</i><sub>1</sub> 解密 A 的消息，再用 <i>K</i><sub>2</sub> 重新加密转发给 B。</li>
                </ol>
                <div class="worked-strip" style="background:#FEF2F2; border-color:#FCA5A5; border-left-color:#B91C1C;">
                  <b>【MITM 完整数字算例】沿用 10.1（<i>q</i>=71, α=7, <i>X<sub>A</sub></i>=5→<i>Y<sub>A</sub></i>=51, <i>X<sub>B</sub></i>=12→<i>Y<sub>B</sub></i>=4），设 Eve 选 <i>X</i><sub><i>E</i>1</sub>=3, <i>X</i><sub><i>E</i>2</sub>=2：</b><br>
                  • <b>步骤①</b> 算假公钥：<i>Y</i><sub><i>E</i>1</sub>=7<sup>3</sup>=343=4×71+59≡<b>59</b>；<i>Y</i><sub><i>E</i>2</sub>=7<sup>2</sup>=<b>49</b>。<br>
                  • <b>步骤②</b> 拦 <i>Y<sub>A</sub></i>=51 发 <i>Y</i><sub><i>E</i>2</sub>=49 给 B；拦 <i>Y<sub>B</sub></i>=4 发 <i>Y</i><sub><i>E</i>1</sub>=59 给 A。<br>
                  • <b>步骤③</b> 算两把共享密钥并双向核验：<br>
                  &nbsp;&nbsp;– <b>A↔Eve (<i>K</i><sub>1</sub>)：</b>Eve 算 51<sup>3</sup>≡45×51=2295=32×71+23≡<b>23</b>；A 算 59<sup>5</sup>（59<sup>2</sup>=3481=49×71+2≡2，59<sup>4</sup>≡4，4×59=236≡<b>23</b>）✓。<br>
                  &nbsp;&nbsp;– <b>B↔Eve (<i>K</i><sub>2</sub>)：</b>Eve 算 4<sup>2</sup>=<b>16</b>；B 算 49<sup>12</sup>（49<sup>2</sup>≡58，49<sup>4</sup>≡27，49<sup>8</sup>≡27<sup>2</sup>=729≡19，19×27=513=7×71+16≡<b>16</b>）✓。<br>
                  • <b>步骤④</b> Eve 用 <i>K</i><sub>1</sub>=23 解 A 的密文，再用 <i>K</i><sub>2</sub>=16 重加密发给 B（双方毫不知情）。
                </div>
              </div>
            </div>''',
            C
        ),
        svg_dh_mitm(),
        '</section>',
    ]
    return "\n".join(parts)


def build_module_06() -> str:
    C = "#15803D"
    L = "#F0FDF4"

    parts = [
        '<section class="page-section page-m6">',
        module_banner(
            "06", "ElGamal 与总索引", "ElGamal Cryptosystem &amp; Master Index", C, L,
            "ElGamal 加密、已知 C₁ 反推 k、私钥解密、复用 k 破译 + 公钥计算公式速查表 + 全册 18 题答案与页码索引 | 原题：10.6",
            "sec-m6"
        ),
        type_header("题型 6.1", "ElGamal 加密、已知 C₁ 反推 k 与私钥解密", C, "t6-1", [("习题 10.6", "p-10-6")]),
        info_grid(
            "<ul>"
            "<li>出现「ElGamal」「公开素数 <i>q</i>(<i>p</i>)、原根 α(<i>g</i>)、公钥 <i>Y<sub>B</sub></i>(<i>y</i>)」「随机整数 <i>k</i>」「密文 (<i>C</i><sub>1</sub>, <i>C</i><sub>2</sub>)」。</li>"
            "<li>三类问法：① 给 <i>k, M</i> 求 (<i>C</i><sub>1</sub>, <i>C</i><sub>2</sub>)；② 给 <i>C</i><sub>1</sub>, <i>M</i> 求 <i>C</i><sub>2</sub>；③ 给私钥 <i>X<sub>B</sub></i>(<i>x</i>) 解密求 <i>M</i>。</li>"
            "</ul>",
            "<ul>"
            "<li><b>公钥生成：</b>由私钥 <i>X<sub>B</sub></i> 算 <b><i>Y<sub>B</sub></i> = α<sup><i>X<sub>B</sub></i></sup> mod <i>q</i></b>，公钥 &#123;<i>q</i>, α, <i>Y<sub>B</sub></i>&#125;。</li>"
            "<li><b>加密机制：</b>选随机数 <i>k</i> 算临时掩码 <i>K</i><sub>tmp</sub> = <i>Y<sub>B</sub><sup>k</sup></i> mod <i>q</i> 乘在明文上，附 <i>C</i><sub>1</sub> = α<sup><i>k</i></sup> mod <i>q</i>（换 <i>k</i> 密文不同）。</li>"
            "</ul>"
        ),
        svg_elgamal_flow(),
        method_box(
            "ElGamal 三类考法计算步骤",
            f'''
            <div class="steps-3col">
              <div>
                <div class="sub-h" style="color:#15803D;">【考法 A】正向加密 {prob_ref("p-10-6", "10.6(a)", show_page=False)}</div>
                <ol class="step-list">
                  <li>算临时密钥：<b><i>K</i><sub>tmp</sub> = <i>Y<sub>B</sub><sup>k</sup></i> mod <i>q</i></b></li>
                  <li>算分量一：<b><i>C</i><sub>1</sub> = α<sup><i>k</i></sup> mod <i>q</i></b></li>
                  <li>算分量二：<b><i>C</i><sub>2</sub> = (<i>M</i> · <i>K</i><sub>tmp</sub>) mod <i>q</i></b></li>
                  <li>密文写成对：<b><i>C</i> = (<i>C</i><sub>1</sub>, <i>C</i><sub>2</sub>)</b></li>
                </ol>
              </div>
              <div>
                <div class="sub-h" style="color:#B91C1C;">【考法 B】已知 <i>C</i><sub>1</sub> 求 <i>C</i><sub>2</sub> {prob_ref("p-10-6", "10.6(b)", show_page=False)}</div>
                <ol class="step-list">
                  <li>由 α<sup><i>k</i></sup> ≡ <i>C</i><sub>1</sub> (mod <i>q</i>)，累乘取模 {qref("c5-iter")} 找 <i>k</i>；</li>
                  <li>代入算 <b><i>K</i><sub>tmp</sub> = <i>Y<sub>B</sub><sup>k</sup></i> mod <i>q</i></b>；</li>
                  <li>算 <b><i>C</i><sub>2</sub> = (<i>M</i> · <i>K</i><sub>tmp</sub>) mod <i>q</i></b>。</li>
                </ol>
              </div>
              <div>
                <div class="sub-h" style="color:#1D4ED8;">【考法 C】私钥解密 {prob_ref("m6-c-ex", "下页算例①", show_page=False)}</div>
                <ol class="step-list">
                  <li>恢复临时密钥：<b><i>K</i><sub>tmp</sub> = <i>C</i><sub>1</sub><sup><i>X<sub>B</sub></i></sup> mod <i>q</i></b>；</li>
                  <li>求逆元 <b><i>K</i><sub>tmp</sub><sup>−1</sup> mod <i>q</i></b>（小素数查 {qref("ecc-inv")}，大模数用 {sec_ref("t2-2", "3列表格法", after="）；")}</li>
                  <li>还原明文：<b><i>M</i> = (<i>C</i><sub>2</sub> · <i>K</i><sub>tmp</sub><sup>−1</sup>) mod <i>q</i></b>。</li>
                </ol>
              </div>
            </div>''',
            C, sec_id="m6-1"
        ),
        calc_tip(f"<b>正向加密：</b>大指数按 {qref('c4')} 拆 2 的幂和，步步 <code>÷R <i>q</i></code> {qref('c1')}（手输余数勿按 <code>Ans</code>）。<b>反推 <i>k</i>：</b>从 α 起每步 <code>× α ÷R <i>q</i></code> 累乘 {qref('c5-iter')} 找 <i>C</i><sub>1</sub>；<b>验解密：</b>算 <code>(<i>C</i><sub>2</sub>×<i>K</i><sub>tmp</sub><sup>−1</sup>) ÷R <i>q</i></code> 核对回明文 <i>M</i>。"),
        pitfall_box("① <b>勿混写：</b>临时共享密钥 <b><i>K</i><sub>tmp</sub></b> 不是密文；最终密文是二元组 <b>(<i>C</i><sub>1</sub>, <i>C</i><sub>2</sub>)</b>，作答分别标清。<br>② <b>变体（复用同一 <i>k</i> 破译）：</b>若同一 <i>k</i> 加密两条明文得 (<i>C</i><sub>1</sub>, <i>C</i><sub>2</sub>) 与 (<i>C</i><sub>1</sub>, <i>C</i><sub>2</sub>′)，已知 <i>M</i><sub>1</sub> 求 <i>M</i><sub>2</sub> 直接套成品公式：<b><i>M</i><sub>2</sub> ≡ <i>M</i><sub>1</sub> · <i>C</i><sub>2</sub>′ · <i>C</i><sub>2</sub><sup>−1</sup> (mod <i>q</i>)</b>（算例见下一页）。"),
        orig_problem(
            "10.6", "ElGamal 加密（教材 P215）", "p-10-6",
            "采用 ElGamal 加密，公开素数为 <i>q</i> = 71，原根为 α = 7，B 的公钥值为 <i>Y<sub>B</sub></i> = 3。<br>(a) 若发送方选择随机整数 <i>k</i> = 2，求明文 <i>M</i> = 30 的密文；同时列出临时共享密钥。<br>(b) 若更换 <i>k</i> 后，同一明文 <i>M</i> = 30 的密文为 <i>C</i> = (59, <i>C</i><sub>2</sub>)，求 <i>C</i><sub>2</sub>。",
            f'''
            <p><b>【小题 (a)】<i>k</i> = 2, <i>M</i> = 30</b> {step_badge("套用【考法A】步骤 1→4", C, L)}<br>
            • <b>① 临时密钥：</b><i>K</i><sub>tmp</sub> = <i>Y<sub>B</sub><sup>k</sup></i> mod <i>q</i> = 3<sup>2</sup> mod 71 = <b>9</b>；&nbsp;<b>② 分量一：</b><i>C</i><sub>1</sub> = α<sup><i>k</i></sup> mod <i>q</i> = 7<sup>2</sup> mod 71 = <b>49</b>。<br>
            • <b>③④ 分量二与密文：</b><i>C</i><sub>2</sub> = 30×9 = 270 = 3×71+57 ≡ <b>57</b> (mod 71) ⇒ 密文 <i>C</i> = <b>(49, 57)</b>。<br>
            • <b>验算 <i>C</i><sub>2</sub>（用已得 <i>K</i><sub>tmp</sub>=9 套考法C ②③步）：</b>9×8=72≡1 ⇒ 9<sup>−1</sup>≡8，57×8 = 456 = 6×71+30 ≡ 30 = <i>M</i> ✓。</p>
            <p><b>【小题 (b)】已知 <i>C</i><sub>1</sub> = 59, <i>M</i> = 30</b> {step_badge("套用【考法B】步骤 1→3", "#B91C1C", "#FEF2F2")}<br>
            • <b>① 反推 <i>k</i>：</b>试算小指数 {qref("c5-iter")} 7<sup>1</sup>≡7，7<sup>2</sup>≡49，7<sup>3</sup>=343=4×71+59 ≡ <b>59</b> (mod 71) ⇒ <b><i>k</i> = 3</b>（原根保证 1~69 内唯一）。<br>
            • <b>② 临时密钥：</b><i>K</i><sub>tmp</sub> = 3<sup>3</sup> mod 71 = <b>27</b>；&nbsp;<b>③ 分量二：</b><i>C</i><sub>2</sub> = 30×27 = 810 = 11×71+29 ≡ <b>29</b> (mod 71) ⇒ <i>C</i> = <b>(59, 29)</b>。<br>
            • <b>验算 <i>C</i><sub>2</sub>（用已得 <i>K</i><sub>tmp</sub>=27 套考法C ②③步）：</b>27×50=1350≡1 ⇒ 27<sup>−1</sup>≡50；29×50 = 1450 = 20×71+30 ≡ 30 = <i>M</i> ✓。</p>''',
            "(a) 临时共享密钥 <b><i>K</i><sub>tmp</sub> = 9</b>，密文 <b><i>C</i> = (49, 57)</b>；<br>(b) <b><i>k</i> = 3</b>，临时共享密钥 <b><i>K</i><sub>tmp</sub> = 27</b>，<b><i>C</i><sub>2</sub> = 29</b>（密文 <b><i>C</i> = (59, 29)</b>）。",
            color=C, method_anchor="m6-1", method_page_key="t6-1", method_label="【考法A】(a) +【考法B】(b)",
            params_html="素数 <i>q</i> = 71，原根 α = 7，B 公钥 <i>Y<sub>B</sub></i> = 3，明文 <i>M</i> = 30"
        ),

        # 6.2 Worked ElGamal Decryption + Pure Formula Table + 18-problem Index
        '<div class="page-break"></div>',
        method_box(
            "ElGamal 考法 C（公钥生成 + 私钥解密）与复用 k 破译算例",
            f'''
            <div class="steps-2col">
              <div>
                <div class="sub-h" style="color:#15803D;">【算例 ①】由私钥算公钥、加密并解密</div>
                <p style="margin:0;">设 <i>q</i> = 19, α = 2，B 的私钥 <i>X<sub>B</sub></i> = 5：<br>
                <b>1. 公钥生成：</b><i>Y<sub>B</sub></i> = 2<sup>5</sup> mod 19 = 32 mod 19 = <b>13</b>，公钥 &#123;19, 2, 13&#125;。<br>
                <b>2. 加密（<i>k</i>=3, <i>M</i>=14）：</b><i>K</i><sub>tmp</sub>=13<sup>3</sup> mod 19=<b>12</b>，<i>C</i><sub>1</sub>=2<sup>3</sup>=<b>8</b>，<i>C</i><sub>2</sub>=14×12=168≡<b>16</b> ⇒ <i>C</i>=<b>(8, 16)</b>。<br>
                <b>3. 私钥解密（套 {sec_ref("t6-1", "考法C")} ①→③，<i>X<sub>B</sub></i>=5, <i>C</i>=(8,16)）：</b><br>
                • ① <i>K</i><sub>tmp</sub> = 8<sup>5</sup> mod 19（8<sup>2</sup>≡7，8<sup>4</sup>≡11，8<sup>5</sup>≡88≡<b>12</b>）；<br>
                • ② 查逆元 12<sup>−1</sup> ≡ <b>8</b> (mod 19) {qref("ecc-inv")}；<br>
                • ③ <i>M</i> = 16 × 8 = 128 ≡ <b>14</b> (mod 19) ✓。</p>
              </div>
              <div>
                <div class="sub-h" style="color:#B91C1C;">【算例 ②】复用同一随机数 <i>k</i> 破译第二条明文</div>
                <p style="margin:0;">沿用左例 <i>q</i> = 19：已知第一条明文 <i>M</i><sub>1</sub> = 14 的密文为 (8, 16)；发送方误用<b>同一个 <i>k</i></b> 加密另一明文 <i>M</i><sub>2</sub> 得密文 (8, 3)（因 <i>C</i><sub>1</sub> 相同，<i>K</i><sub>tmp</sub> 相同）。求 <i>M</i><sub>2</sub>：<br>
                <b>1. 求 <i>C</i><sub>2</sub><sup>−1</sup> mod <i>q</i>：</b>查表 16<sup>−1</sup> ≡ <b>6</b> (mod 19)（16×6=96=5×19+1）{qref("ecc-inv", after="；")}<br>
                <b>2. 套公式：</b><i>M</i><sub>2</sub> ≡ <i>M</i><sub>1</sub> · <i>C</i><sub>2</sub>′ · <i>C</i><sub>2</sub><sup>−1</sup> = 14 × 3 × 6 = 252 ≡ <b>5</b> {nw("(mod 19)；")}<br>
                <b>3. 验算：</b>5 × <i>K</i><sub>tmp</sub> = 5 × 12 = 60 ≡ <b>3</b> = <i>C</i><sub>2</sub>′ (mod 19) ✓。</p>
              </div>
            </div>''',
            C, sec_id="m6-c-ex"
        ),
        type_header("总览 6.2", "公钥算法计算公式对照 &amp; 全册 18 道原题索引", C, "t6-2", ["公式与答案索引"]),
        '''
        <table class="summary-table">
          <thead>
            <tr>
              <th style="width:14%;">算法</th>
              <th style="width:30%;">公开参数与公私钥</th>
              <th style="width:48%;">核心计算公式</th>
              <th style="width:8%;">页码</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><b>RSA</b></td>
              <td>公：(<i>e</i>, <i>n</i>)；私：(<i>d</i>, <i>n</i>)<br><i>n</i>=<i>pq</i>，<i>ed</i>≡1 (mod φ(<i>n</i>))</td>
              <td>加密：<i>C</i> = <i>M<sup>e</sup></i> mod <i>n</i> ｜ 解密：<i>M</i> = <i>C<sup>d</sup></i> mod <i>n</i><br>签名：<i>S</i> = <i>M<sup>d</sup></i> mod <i>n</i> ｜ 验签：<i>M</i> = <i>S<sup>e</sup></i> mod <i>n</i></td>
              <td class="pg-col"><a href="#t3-2">P{{P:t3-2}}</a></td>
            </tr>
            <tr>
              <td><b>Diffie–Hellman</b></td>
              <td>公开：<i>q</i>(<i>p</i>), α(<i>g</i>)<br>私：<i>X<sub>A</sub>, X<sub>B</sub></i>；公：<i>Y</i>=α<sup><i>X</i></sup> mod <i>q</i></td>
              <td>共享密钥：<i>K</i> = <i>Y<sub>B</sub><sup>X<sub>A</sub></sup></i> mod <i>q</i> = <i>Y<sub>A</sub><sup>X<sub>B</sub></sup></i> mod <i>q</i></td>
              <td class="pg-col"><a href="#t5-1">P{{P:t5-1}}</a></td>
            </tr>
            <tr>
              <td><b>ElGamal</b></td>
              <td>公：&#123;<i>q</i>, α, <i>Y<sub>B</sub></i>&#125;（<i>Y<sub>B</sub></i>=α<sup><i>X<sub>B</sub></i></sup>）<br>私：<i>X<sub>B</sub></i>；随机：每次新 <i>k</i></td>
              <td>加密：<i>K</i><sub>tmp</sub>=<i>Y<sub>B</sub><sup>k</sup></i>，<i>C</i><sub>1</sub>=α<sup><i>k</i></sup>，<i>C</i><sub>2</sub>=<i>MK</i><sub>tmp</sub> (mod <i>q</i>)<br>解密：<i>M</i> = <i>C</i><sub>2</sub>·(<i>C</i><sub>1</sub><sup><i>X<sub>B</sub></i></sup>)<sup>−1</sup> (mod <i>q</i>)</td>
              <td class="pg-col"><a href="#t6-1">P{{P:t6-1}}</a></td>
            </tr>
            <tr>
              <td><b>ECC 椭圆曲线</b></td>
              <td>公开：<i>E<sub>p</sub></i>(<i>a,b</i>)（<i>y</i><sup>2</sup>≡<i>x</i><sup>3</sup>+<i>ax</i>+<i>b</i>）, <i>G</i><br>私：<i>n<sub>A</sub></i>；公：<i>P<sub>A</sub></i>=<i>n<sub>A</sub>G</i></td>
              <td>倍点/点加得 <i>kG</i>；ECDH：<i>K</i>=<i>n<sub>A</sub>P<sub>B</sub></i>=<i>n<sub>B</sub>P<sub>A</sub></i><br>加解密：<i>C</i>=(<i>kG</i>, <i>P<sub>m</sub></i>+<i>kP<sub>B</sub></i>)，<i>P<sub>m</sub></i>=<i>C</i><sub>2</sub>−<i>n<sub>B</sub>C</i><sub>1</sub></td>
              <td class="pg-col"><a href="#t4-1">P{{P:t4-1}}</a></td>
            </tr>
          </tbody>
        </table>

        <div class="section-bar" style="background:#1E293B; margin-top:6px;">◆ 全册 18 道原题 · 解题方法与答案页码总索引</div>
        <table class="idx-table">
          <thead>
            <tr>
              <th style="width:9%;">原题号</th>
              <th style="width:20%;">题目概要</th>
              <th style="width:22%;">对应解题方法（点查）</th>
              <th style="width:41%;">最终答案核对</th>
              <th style="width:8%;">原题页</th>
            </tr>
          </thead>
          <tbody>
            <tr><td class="c"><b>2.3</b></td><td>求解三个一次同余方程</td><td><span class="pill-s p-m2">02</span> <a class="m-idx-link" href="#m2-3">一次同余 4步法·P{{P:t2-3}}</a></td><td>(a) <i>x</i>=2+3<i>t</i>；(b) <i>x</i>=3+5<i>t</i>；(c) <i>x</i>=4+7<i>t</i></td><td class="pg-col"><a href="#p-2-3">P{{P:p-2-3}}</a></td></tr>
            <tr><td class="c"><b>2.9</b></td><td>证明模减法与模乘法性质</td><td><span class="pill-s p-m2">02</span> <a class="m-idx-link" href="#m2-4">模运算证明 1→3·P{{P:t2-4}}</a></td><td>带余除法证两恒等式均成立（外层 mod 不可省）</td><td class="pg-col"><a href="#p-2-9">P{{P:p-2-9}}</a></td></tr>
            <tr><td class="c"><b>2.12(a)</b></td><td>欧几里得算法求最大公因子</td><td><span class="pill-s p-m2">02</span> <a class="m-idx-link" href="#m2-1">带余除法 1→3·P{{P:t2-1}}</a></td><td>gcd(24140, 16762) = <b>34</b></td><td class="pg-col"><a href="#p-2-12">P{{P:p-2-12}}</a></td></tr>
            <tr><td class="c"><b>2.16(a)</b></td><td>扩展欧几里得算法求逆元</td><td><span class="pill-s p-m2">02</span> <a class="m-idx-link" href="#m2-2">3列表格法 ①→④·P{{P:t2-2}}</a></td><td>1234<sup>−1</sup> ≡ <b>3239</b> (mod 4321)</td><td class="pg-col"><a href="#p-2-16">P{{P:p-2-16}}</a></td></tr>
            <tr><td class="c"><b>2.20</b></td><td>利用费马定理求模幂</td><td><span class="pill-s p-m3">03</span> <a class="m-idx-link" href="#m3-fermat">卡③ 费马降幂·P{{P:t3-1}}</a></td><td>3<sup>201</sup> mod 11 = <b>3</b></td><td class="pg-col"><a href="#p-2-20">P{{P:p-2-20}}</a></td></tr>
            <tr><td class="c"><b>2.27(c)</b></td><td>计算欧拉函数 φ(231)</td><td><span class="pill-s p-m3">03</span> <a class="m-idx-link" href="#m3-phi">卡② 欧拉函数·P{{P:t3-1}}</a></td><td>φ(231) = φ(3)φ(7)φ(11) = <b>120</b></td><td class="pg-col"><a href="#p-2-27">P{{P:p-2-27}}</a></td></tr>
            <tr><td class="c"><b>3.1</b></td><td>仿射密码合法密钥判定</td><td><span class="pill-s p-m1">01</span> <a class="m-idx-link" href="#m1-1">仿射【考法A】·P{{P:t1-1}}</a></td><td><i>b</i> 任取 0~25；<b>gcd(<i>a</i>,26)=1</b>（共 12 个合法 <i>a</i>）</td><td class="pg-col"><a href="#p-3-1">P{{P:p-3-1}}</a></td></tr>
            <tr><td class="c"><b>3.3</b></td><td>字母频率分析仿射密码</td><td><span class="pill-s p-m1">01</span> <a class="m-idx-link" href="#m1-1">仿射【考法B】·P{{P:t1-1}}</a></td><td><i>e</i>↦<i>B</i>, <i>t</i>↦<i>U</i> 得 <b><i>a</i>=3, <i>b</i>=15</b>，<i>p</i>=9(<i>C</i>−15) mod 26</td><td class="pg-col"><a href="#p-3-3">P{{P:p-3-3}}</a></td></tr>
            <tr><td class="c"><b>3.10</b></td><td>构造两个 Playfair 方阵</td><td><span class="pill-s p-m1">01</span> <a class="m-idx-link" href="#m1-2">构表规则 ①→④·P{{P:t1-2}}</a></td><td><code>largest</code> / <code>occurrence</code>（去重 <code>OCUREN</code>，不插 X）</td><td class="pg-col"><a href="#p-3-10">P{{P:p-3-10}}</a></td></tr>
            <tr><td class="c"><b>3.11(a)</b></td><td>用指定 Playfair 方阵加密</td><td><span class="pill-s p-m1">01</span> <a class="m-idx-link" href="#t1-2">分组+替换规则·P{{P:t1-2}}</a></td><td><code>UZTBDLGZPNNWLGTGTUEROVLDBDUHFPERHWQSRZ</code></td><td class="pg-col"><a href="#p-3-11">P{{P:p-3-11}}</a></td></tr>
            <tr><td class="c"><b>3.18(a)</b></td><td>计算二阶矩阵的模 26 逆</td><td><span class="pill-s p-m1">01</span> <a class="m-idx-link" href="#m1-3">矩阵求逆 ①→④·P{{P:t1-3}}</a></td><td>逆矩阵逐行为 <b>(24, 5)</b>、<b>(19, 14)</b></td><td class="pg-col"><a href="#p-3-18">P{{P:p-3-18}}</a></td></tr>
            <tr><td class="c"><b>3.19</b></td><td>Vigenère 密码加密</td><td><span class="pill-s p-m1">01</span> <a class="m-idx-link" href="#m1-4">Vigenère 1→4·P{{P:t1-4}}</a></td><td>明文 <code>EXPLANATION</code> + <code>LEG</code> → <code><b>PBVWETLXOZR</b></code></td><td class="pg-col"><a href="#p-3-19">P{{P:p-3-19}}</a></td></tr>
            <tr><td class="c"><b>5.2</b></td><td>模 3 剩余类是否构成群</td><td><span class="pill-s p-m2">02</span> <a class="m-idx-link" href="#m2-4">群判定规则 1→3·P{{P:t2-4}}</a></td><td>(a) 加法构成交换群；(b) 乘法<b>不构成群</b>（0 无逆元）</td><td class="pg-col"><a href="#p-5-2">P{{P:p-5-2}}</a></td></tr>
            <tr><td class="c"><b>9.2(a)(c)</b></td><td>RSA 密钥生成与加解密</td><td><span class="pill-s p-m3">03</span> <a class="m-idx-link" href="#m3-rsa">RSA【题型A】·P{{P:t3-2}}</a></td><td>(a) <i>n</i>=33,<i>d</i>=3,<i>C</i>=14,<i>M</i>=5；(c) <i>n</i>=77,<i>d</i>=53,<i>C</i>=57,<i>M</i>=8</td><td class="pg-col"><a href="#p-9-2">P{{P:p-9-2}}</a></td></tr>
            <tr><td class="c"><b>9.3</b></td><td>由 RSA 密文求明文</td><td><span class="pill-s p-m3">03</span> <a class="m-idx-link" href="#m3-rsa">RSA【题型B】·P{{P:t3-2}}</a></td><td>35=5×7, φ=24, <b><i>d</i> = 5</b>, <b><i>M</i> = 5</b></td><td class="pg-col"><a href="#p-9-3">P{{P:p-9-3}}</a></td></tr>
            <tr><td class="c"><b>10.1</b></td><td>Diffie–Hellman 密钥交换</td><td><span class="pill-s p-m5">05</span> <a class="m-idx-link" href="#m5-1">DH 步骤 1→3·P{{P:t5-1}}</a></td><td><b><i>Y<sub>A</sub></i> = 51</b>, <b><i>Y<sub>B</sub></i> = 4</b>, <b><i>K</i> = 30</b></td><td class="pg-col"><a href="#p-10-1">P{{P:p-10-1}}</a></td></tr>
            <tr><td class="c"><b>10.6</b></td><td>ElGamal 加密与反推 <i>k</i></td><td><span class="pill-s p-m6">06</span> <a class="m-idx-link" href="#m6-1">考法A + 考法B·P{{P:t6-1}}</a></td><td>(a) <i>K</i><sub>tmp</sub>=9, <i>C</i>=(49,57)；(b) <i>k</i>=3, <i>K</i><sub>tmp</sub>=27, <i>C</i><sub>2</sub>=29</td><td class="pg-col"><a href="#p-10-6">P{{P:p-10-6}}</a></td></tr>
            <tr><td class="c"><b>10.14</b></td><td>椭圆曲线计算 2<i>G</i> 与 3<i>G</i></td><td><span class="pill-s p-m4">04</span> <a class="m-idx-link" href="#m4-1">椭圆曲线 6步流·P{{P:t4-1}}</a></td><td><b>2<i>G</i> = (5, 2)</b>, <b>3<i>G</i> = (8, 3)</b></td><td class="pg-col"><a href="#p-10-14">P{{P:p-10-14}}</a></td></tr>
          </tbody>
        </table>''',
        '</section>',
    ]
    return "\n".join(parts)
