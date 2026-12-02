"""Module 00 (Exam Index + Quick Reference Tables + Casio fx-991CN X) and Module 01 (Classical Cryptography)."""
from helpers import (
    kbd, kstep, mat2, eq_sys, nw, qref, sec_ref, prob_ref, step_badge,
    module_banner, type_header, info_grid, method_box, calc_tip, pitfall_box, orig_problem,
)
from svg_diagrams import (
    svg_mod_clock, svg_affine_pipeline, svg_playfair_split,
    svg_playfair_rules, svg_hill_matrix, svg_vigenere_strip,
)


def build_module_00() -> str:
    row1_l = "".join(f'<th>{chr(65+i)}</th>' for i in range(13))
    row1_n = "".join(f'<td>{i}</td>' for i in range(13))
    row2_l = "".join(f'<th>{chr(65+i)}</th>' for i in range(13, 26))
    row2_n = "".join(f'<td>{i}</td>' for i in range(13, 26))

    inv_pairs = [(1,1),(3,9),(5,21),(7,15),(9,3),(11,19),(15,7),(17,23),(19,11),(21,5),(23,17),(25,25)]
    inv_top = "".join(f'<th>{a}</th>' for a, _ in inv_pairs)
    inv_bot = "".join(f'<td><strong>{b}</strong></td>' for _, b in inv_pairs)

    primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,
              101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199]
    prime_items = "".join(f'<span>{p}</span>' for p in primes)
    sq_items = "".join(f'<span class="sq-chip"><b>{n}²</b>={n*n}</span>' for n in range(2, 31))
    pow2_items = "".join(f'<span class="sq-chip"><b>2<sup>{k}</sup></b>={1<<k}</span>' for k in range(0, 13))

    small_p_rows = []
    for sp in [5, 7, 11, 13, 17, 19, 23]:
        pairs, seen = [], set()
        for a in range(1, sp):
            inv = pow(a, -1, sp)
            if a not in seen:
                pairs.append(f'<span>{a}↔{a}</span>' if a == inv else f'<span><b>{a}</b>↔<b>{inv}</b></span>')
                seen.add(a)
                seen.add(inv)
        small_p_rows.append(
            f'<tr><th class="c" style="width:11%; background:#FEF2F2; color:#B91C1C;">mod {sp}</th>'
            f'<td class="inv-pairs">{" &nbsp; ".join(pairs)}</td></tr>'
        )
    small_p_table = "".join(small_p_rows)

    k_divr = '<span class="kseq"><kbd>A</kbd><span class="karr">→</span><kbd>ALPHA</kbd><span class="kplus">+</span><kbd>÷R</kbd><span class="karr">→</span><kbd>B</kbd><span class="karr">→</span><kbd>=</kbd></span>'
    k_ab = kstep("A", "÷", "B", "=")
    k_sd = kbd("S⇔D")
    k_amq = kstep("A", "−", "B", "×", "Q", "=")
    k_neg1 = kstep("−31", "+", "11", "=")
    k_neg2 = kstep("Ans", "+", "11", "=")
    k_eq = kbd("=")
    k_neg3 = kstep("−31", "+", "11", "×", "3", "=")
    k_fact = kbd("SHIFT", "°'″")
    k_m3 = kstep("MENU", "3")
    k_x2 = kbd("x²")
    k_log = kbd("log")
    k_m1 = kstep("MENU", "1")
    k_m7 = kstep("MENU", "7")
    k_x = kbd("x")
    k_calc = kbd("CALC")
    k_m4 = kstep("MENU", "4")
    k_optn = kbd("OPTN")
    k_ac = kbd("AC")
    k_det = kstep("OPTN", "↓", "2:行列式", "OPTN", "3:MatA", ")", "=")
    k_invk = kbd("x⁻¹")

    return f'''
<section class="page-section page-m0">
  <div class="cover-header" id="sec-radar">
    <div class="cover-left">
      <div class="cover-kicker">OPEN-BOOK EXAM REFERENCE · 期末开卷速查手册</div>
      <h1 class="cover-title">信息安全期末考试 · 题型速查与计算手册</h1>
      <div class="cover-sub">
        覆盖范围：古典密码学 · 模逆与数论 · RSA 算法 · 椭圆曲线 · Diffie–Hellman · ElGamal
        <br>适用工具：<strong>Casio fx-991CN X 中文版</strong> ｜ <b>打印建议：单面打印（保持右侧色标对齐），P1–P3 单独抽页放桌角</b>
      </div>
    </div>
    <div class="cover-badge-box">
      <div class="cb-big">6 大模块</div>
      <div class="cb-small">14 类计算题型<br>18 道原题全解<br>右侧色标定位</div>
    </div>
    <span class="page-marker">@@ANCHOR:sec-radar@@</span>
  </div>

  <div class="section-bar" style="background:#1E293B;">◆ 题型速查目录（按题干关键词查页码，配合右侧色标翻页）</div>
  <table class="radar-table">
    <thead>
      <tr>
        <th style="width:12%;">模块色标</th>
        <th style="width:27%;">题干常见关键词 / 符号</th>
        <th style="width:21%;">对应题型</th>
        <th style="width:29%;">核心公式与解题动作</th>
        <th style="width:11%;">页码</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><span class="pill p-m1">01 古典</span></td>
        <td><i>C</i>=(<i>ap</i>+<i>b</i>) mod 26、合法密钥、频率最多/次之</td>
        <td><strong>仿射密码</strong>（判定/破译）<br><span class="tiny">原题 3.1 / 3.3</span></td>
        <td>合法 ⇔ gcd(<i>a</i>,26)=1；假设 <i>e</i>(4),<i>t</i>(19) 列方程组消 <i>b</i></td>
        <td class="pg-col"><a href="#t1-1">P{{{{P:t1-1}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m1">01 古典</span></td>
        <td>Playfair、5×5 方阵、关键词去重、双字母加密</td>
        <td><strong>Playfair 密码</strong><br><span class="tiny">原题 3.10 / 3.11(a)</span></td>
        <td>构表只去重不插 X；加密仅同组相同才插 X；同行右/同列下/矩形换列</td>
        <td class="pg-col"><a href="#t1-2">P{{{{P:t1-2}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m1">01 古典</span></td>
        <td>2×2 / 3×3 矩阵、模 26 逆矩阵、Hill 密码</td>
        <td><strong>Hill 密码与矩阵模 26 求逆</strong><br><span class="tiny">原题 3.18(a)</span></td>
        <td>Δ=<i>ad</i>−<i>bc</i> 检互素 → <i>A</i><sup>−1</sup>≡Δ<sup>−1</sup>·adj(<i>A</i>) (mod 26)；行向量 <i>C</i>≡<i>PK</i></td>
        <td class="pg-col"><a href="#t1-3">P{{{{P:t1-3}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m1">01 古典</span></td>
        <td>Vigenère、维吉尼亚、循环关键词</td>
        <td><strong>Vigenère 密码</strong><br><span class="tiny">原题 3.19</span></td>
        <td>密钥循环对齐明文，加密 <i>c<sub>i</sub></i>=(<i>p<sub>i</sub></i>+<i>k<sub>i</sub></i>) mod 26，解密相减</td>
        <td class="pg-col"><a href="#t1-4">P{{{{P:t1-4}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m2">02 模逆</span></td>
        <td>欧几里得算法、最大公因子 gcd(<i>a</i>,<i>b</i>)</td>
        <td><strong>欧几里得求 gcd</strong><br><span class="tiny">原题 2.12(a)</span></td>
        <td>大除小取余接力，余数为 0 时的前一个非零余数即 gcd</td>
        <td class="pg-col"><a href="#t2-1">P{{{{P:t2-1}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m2">02 模逆</span></td>
        <td>扩展欧几里得、乘法逆元、<i>a</i><sup>−1</sup> mod <i>n</i>、贝祖等式</td>
        <td><strong>整数模逆元</strong><br><span class="tiny">原题 2.16(a)</span></td>
        <td>3 列表格法 <i>t</i><sub>本行</sub>=<i>t</i><sub>上上</sub>−<i>q</i><sub>本行</sub>·<i>t</i><sub>上</sub>；负数加模数；<i>s</i>=(1−<i>at</i>)/<i>m</i></td>
        <td class="pg-col"><a href="#t2-2">P{{{{P:t2-2}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m2">02 模逆</span></td>
        <td><i>ax</i> ≡ <i>b</i> (mod <i>n</i>)、全部整数解、同余方程组</td>
        <td><strong>一次同余方程 / CRT</strong><br><span class="tiny">原题 2.3 / CRT</span></td>
        <td>先约简 → <i>d</i>=gcd(<i>a,n</i>) 整除 <i>b</i> 同除 <i>d</i> 求逆 → <i>x</i>=<i>x</i><sub>0</sub>+(<i>n</i>/<i>d</i>)<i>t</i></td>
        <td class="pg-col"><a href="#t2-3">P{{{{P:t2-3}}}}–{{{{P:sec-crt}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m2">02 模逆</span></td>
        <td>证明模减法/乘法性质、剩余类 ℤ<sub><i>n</i></sub> 群判定</td>
        <td><strong>模运算证明 / 群判定</strong><br><span class="tiny">原题 2.9 / 5.2</span></td>
        <td>证明设带余除法 <i>a</i>=<i>qn</i>+<i>r</i>；群查 4 条（含 0 乘法无逆元）</td>
        <td class="pg-col"><a href="#t2-4">P{{{{P:t2-4}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m3">03 RSA</span></td>
        <td>欧拉函数 φ(<i>n</i>)、费马定理 / 欧拉定理求 <i>a<sup>k</sup></i> mod <i>n</i></td>
        <td><strong>欧拉函数 / 模幂降幂</strong><br><span class="tiny">原题 2.27(c) / 2.20</span></td>
        <td>FACT 拆质因子算 φ；素数模 <i>p</i> 指数模 (<i>p</i>−1)，合数模 φ(<i>n</i>)</td>
        <td class="pg-col"><a href="#t3-1">P{{{{P:t3-1}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m3">03 RSA</span></td>
        <td>RSA、素数 <i>p,q</i>、公钥 <i>e</i>、私钥 <i>d</i>、加解密 / 签名</td>
        <td><strong>RSA 标准加解密</strong><br><span class="tiny">原题 9.2(a)(c)</span></td>
        <td><i>n</i>=<i>pq</i>, φ=(<i>p</i>−1)(<i>q</i>−1), <i>d</i>=<i>e</i><sup>−1</sup> mod φ, <i>C</i>=<i>M<sup>e</sup></i>, <i>M</i>=<i>C<sup>d</sup></i> (mod <i>n</i>)</td>
        <td class="pg-col"><a href="#t3-2">P{{{{P:t3-2}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m3">03 RSA</span></td>
        <td>RSA 截获密文 <i>C</i>、已知公钥 (<i>e,n</i>) 求明文 <i>M</i></td>
        <td><strong>RSA 小模数破译</strong><br><span class="tiny">原题 9.3</span></td>
        <td>FACT 分解 <i>n</i>=<i>pq</i> → 求 φ(<i>n</i>) → 求 <i>d</i> → 算 <i>C<sup>d</sup></i> mod <i>n</i></td>
        <td class="pg-col"><a href="#t3-3">P{{{{P:t3-3}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m4">04 椭圆</span></td>
        <td>椭圆曲线 <i>E<sub>p</sub></i>(<i>a,b</i>)、基点 <i>G</i>(<i>P</i>)、2<i>G</i>/3<i>G</i>/<i>kG</i>、列全部点</td>
        <td><strong>椭圆曲线计算 / 列点</strong><br><span class="tiny">原题 10.14</span></td>
        <td>倍点 λ=(3<i>x</i><sub>1</sub><sup>2</sup>+<i>a</i>)(2<i>y</i><sub>1</sub>)<sup>−1</sup>；异点 λ=(<i>y</i><sub>2</sub>−<i>y</i><sub>1</sub>)(<i>x</i><sub>2</sub>−<i>x</i><sub>1</sub>)<sup>−1</sup>；代回验算</td>
        <td class="pg-col"><a href="#t4-1">P{{{{P:t4-1}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m5">05 DH</span></td>
        <td>Diffie–Hellman、素数 <i>q</i>(<i>p</i>)、原根 α(<i>g</i>)、共享密钥</td>
        <td><strong>DH 密钥交换 / 原根</strong><br><span class="tiny">原题 10.1</span></td>
        <td><i>Y<sub>A</sub></i>=α<sup><i>X<sub>A</sub></i></sup>, <i>Y<sub>B</sub></i>=α<sup><i>X<sub>B</sub></i></sup>；<i>K</i>=<i>Y<sub>B</sub><sup>X<sub>A</sub></sup></i>=<i>Y<sub>A</sub><sup>X<sub>B</sub></sup></i> (mod <i>q</i>) 双向核验</td>
        <td class="pg-col"><a href="#t5-1">P{{{{P:t5-1}}}}</a></td>
      </tr>
      <tr>
        <td><span class="pill p-m6">06 公钥</span></td>
        <td>ElGamal、素数 <i>q</i>(<i>p</i>)、原根 α(<i>g</i>)、随机数 <i>k</i>、(<i>C</i><sub>1</sub>,<i>C</i><sub>2</sub>)</td>
        <td><strong>ElGamal 加密/解密/反推</strong><br><span class="tiny">原题 10.6</span></td>
        <td><i>K</i><sub>tmp</sub>=<i>Y<sub>B</sub><sup>k</sup></i>, <i>C</i><sub>1</sub>=α<sup><i>k</i></sup>, <i>C</i><sub>2</sub>=<i>MK</i><sub>tmp</sub> (mod <i>q</i>)；解 <i>M</i>=<i>C</i><sub>2</sub>(<i>C</i><sub>1</sub><sup><i>X<sub>B</sub></i></sup>)<sup>−1</sup></td>
        <td class="pg-col"><a href="#t6-1">P{{{{P:t6-1}}}}</a></td>
      </tr>
    </tbody>
  </table>

  <div class="rules-strip">
    <div class="rs-title">▸ 计算与验算 6 条要点</div>
    <div class="rs-grid">
      <div><b>① 负数必化正：</b>模 <i>n</i> 的最终余数、逆元、坐标必须落在 <b>0 ~ <i>n</i>−1</b>，负数一律加 <i>n</i> 的整数倍。</div>
      <div><b>② 大模幂不硬算：</b>勿在计算器直接按 57<sup>53</sup>（超 10<sup>10</sup> 会变科学计数法丢精度），改用反复平方法步步取模。</div>
      <div><b>③ 区分 mod φ(<i>n</i>) 与 mod <i>n</i>：</b>RSA 求私钥 <i>d</i> 模 <b>φ(<i>n</i>)</b>；加密解密算 <i>M<sup>e</sup>, C<sup>d</sup></i> 模 <b><i>n</i></b>。</div>
      <div><b>④ 逆元必回乘：</b>求完 <i>a</i><sup>−1</sup> 验算 <i>a</i>×<i>a</i><sup>−1</sup> mod <i>n</i> = 1；矩阵逆验算 <i>AA</i><sup>−1</sup> ≡ <i>I</i> (mod 26)。</div>
      <div><b>⑤ 椭圆曲线双核：</b>每算出 2<i>G</i>、3<i>G</i> 代回曲线方程验 <i>x</i> 与 |<i>y</i>|，并单核 <i>y</i><sub>3</sub>=λ(<i>x</i><sub>1</sub>−<i>x</i><sub>3</sub>)−<i>y</i><sub>1</sub> 防误算负元。</div>
      <div><b>⑥ 区分临时密钥与密文：</b>ElGamal 密文是二元组 <b>(<i>C</i><sub>1</sub>, <i>C</i><sub>2</sub>)</b>，临时密钥 <i>K</i><sub>tmp</sub> 不是密文。</div>
    </div>
  </div>

  <div class="page-break"></div>
  <div class="section-bar" id="sec-tools" style="background:#1E293B; margin-bottom:6pt; padding:4.5pt 9pt;">◆ 常用数据表与符号对照（建议与 P3 计算器页一并抽页放桌角）<span class="page-marker">@@ANCHOR:sec-tools@@</span></div>

  <div class="ref-card" id="ref-t1" style="padding:4.5pt 7.5pt; margin-bottom:5pt;">
    <div class="ref-title" style="margin-bottom:3pt; font-size:8.4pt;">表 1：26 英文字母编号与频率速查表（A = 0 ~ Z = 25）</div>
    <table class="alpha-table">
      <tr>{row1_l}</tr>
      <tr class="num-row">{row1_n}</tr>
      <tr>{row2_l}</tr>
      <tr class="num-row">{row2_n}</tr>
    </table>
    <div class="freq-bar" style="margin-top:3.5pt; font-size:7pt; gap:2pt;">
      <strong>高频：</strong>
      <span class="f-hi">1.E(4)</span>&gt;<span class="f-hi">2.T(19)</span>&gt;<span>3.A(0)</span>&gt;<span>4.O(14)</span>&gt;<span>5.I(8)</span>&gt;<span>6.N(13)</span>&gt;<span>7.S(18)</span>&gt;<span>8.H(7)</span>&gt;<span>9.R(17)</span>&gt;<span>10.D(3)</span>&gt;<span>11.L(11)</span>&gt;<span>12.U(20)</span>
    </div>
  </div>

  <div class="ref-card" id="ref-t2" style="padding:4.5pt 7.5pt; margin-bottom:5pt;">
    <div class="ref-title" style="margin-bottom:3pt; font-size:8.4pt;">表 2：模 26 乘法逆元全表（12 个与 26 互素的数，上下互为逆元）</div>
    <table class="inv-table">
      <tr><th class="lbl-col">原数 <i>a</i></th>{inv_top}</tr>
      <tr><td class="lbl-col"><strong>逆元 <i>a</i><sup>−1</sup> mod 26</strong></td>{inv_bot}</tr>
    </table>
    <div class="tiny-note" style="margin-top:2.5pt; font-size:7.3pt;">
      <strong style="color:#B91C1C;">无逆元（14 个）：</strong>所有偶数 &#123;0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24&#125; 及 13（与 26 不互素）。
    </div>
  </div>

  <div class="two-col-tight" style="margin-bottom:5pt; gap:5.5pt;">
    <div class="ref-card" id="ref-t3" style="flex:1; padding:4.5pt 7pt; margin-bottom:0;">
      <div class="ref-title" style="margin-bottom:2.8pt; font-size:8.4pt;">表 3：200 以内素数表（46 个；1 不是素数）</div>
      <div class="prime-grid">{prime_items}</div>
    </div>
    <div class="ref-card" id="ref-t4" style="flex:1.18; padding:4.5pt 7pt; margin-bottom:0;">
      <div class="ref-title" style="margin-bottom:2.8pt; font-size:8.4pt;">表 4：常用平方数表（2<sup>2</sup> ~ 30<sup>2</sup>）</div>
      <div class="sq-grid" style="gap:2.5pt 3pt;">{sq_items}</div>
    </div>
  </div>

  <div class="ref-card" style="padding:4.2pt 7.5pt; margin-bottom:5pt;">
    <div class="ref-title" style="margin-bottom:2.5pt; font-size:8.2pt;">表 4 附：2 的幂次速查（2<sup>0</sup> ~ 2<sup>12</sup>，配合 BIN 二进制拆大指数为 2 的幂次和）</div>
    <div class="sq-grid" style="gap:2.5pt 3.2pt;">{pow2_items}</div>
  </div>

  <div class="ref-card" id="ref-t5" style="padding:4.8pt 7.5pt; margin-bottom:5pt; background:#F8FAFC;">
    <div class="ref-title" style="margin-bottom:3pt; font-size:8.4pt;">表 5：常用数学符号与不同试卷同义记号对照</div>
    <div class="sym-grid" style="font-size:7.4pt; line-height:1.4; gap:2.5pt 10pt;">
      <div class="sym-col">
        <p><b><i>a</i> mod <i>n</i> / ≡：</b>余数取 0~<i>n</i>−1（负数加 <i>n</i> 化正）；<i>a</i> ≡ <i>b</i> (mod <i>n</i>) ⇔ <i>n</i> 整除 <i>a</i>−<i>b</i>。</p>
        <p><b>gcd(<i>a,b</i>)：</b>最大公因子；=1 称<b>互素</b>（如 8 与 9 互素，不要求各自为素数）。</p>
        <p><b><i>a</i><sup>−1</sup> mod <i>n</i>：</b>模逆元，满足 <i>ax</i>≡1 (mod <i>n</i>)（<b>非小数 1/<i>a</i></b>，仅互素存在）；区别于普通整除 26/<i>d</i>。</p>
        <p><b>ℤ<sub><i>n</i></sub> / ℤ<sub><i>n</i></sub><sup>*</sup> / ∖ / ∏：</b>ℤ<sub><i>n</i></sub>=&#123;0,…,<i>n</i>−1&#125;，∖ 表示去掉（如 ℤ<sub><i>n</i></sub>∖&#123;0&#125; 去 0），ℤ<sub><i>n</i></sub><sup>*</sup> 为互素子集；∈ 属于，ℤ 整数集；∏ 连乘。</p>
      </div>
      <div class="sym-col">
        <p><b>DH / ElGamal 换字母：</b>素数 <b><i>q</i> ↔ <i>p</i></b>，原根 <b>α ↔ <i>g</i></b>，私钥 <b><i>X<sub>A</sub>, X<sub>B</sub></i> ↔ <i>a, b</i> / <i>x, y</i></b>，公钥 <b><i>Y<sub>A</sub>, Y<sub>B</sub></i> ↔ <i>A, B</i></b>。</p>
        <p><b>仿射密码：</b><i>C</i>=(<i>ap</i>+<i>b</i>) mod 26 ↔ <i>y</i>=(<i>ax</i>+<i>b</i>) mod 26（先核对是否为 <i>A</i>=0~<i>Z</i>=25）。</p>
        <p><b>椭圆曲线：</b>基点 <b><i>G</i> ↔ <i>P</i></b>，<i>E<sub>p</sub></i>(<i>a,b</i>) 即 <i>y</i><sup>2</sup> ≡ <i>x</i><sup>3</sup>+<i>ax</i>+<i>b</i> (mod <i>p</i>)。</p>
        <p><b>RSA / 公私钥 / 矩阵：</b>明密文 <b><i>M, C</i> ↔ <i>m, c</i></b>；<b><i>PU</i>=公钥(Public), <i>PR</i>=私钥(Private)</b>；det <i>A</i>=|<i>A</i>|, adj(<i>A</i>) 伴随。</p>
      </div>
    </div>
  </div>

  <div class="ref-card" id="ref-t6" style="padding:4.5pt 7.5pt; margin-bottom:0; border-color:#FCA5A5;">
    <div class="ref-title" style="margin-bottom:2.8pt; font-size:8.4pt; color:#B91C1C;">表 6：常用小素数模逆互配表（mod 5 ~ 23 · 模逆 / 一次同余 / ECC / ElGamal 通用）</div>
    <table class="compact-table" style="margin:0;">
      <tbody>{small_p_table}</tbody>
    </table>
    <div class="tiny-note" style="margin-top:2pt; font-size:7.1pt;">例：<code>3↔4</code> 表示 3<sup>−1</sup>≡4 且 4<sup>−1</sup>≡3；模数 <i>p</i> &gt; 23 时改用 {sec_ref("t2-2", "3列表格法", after="。")}</div>
  </div>

  <div class="page-break"></div>
  <div class="section-bar" id="sec-calc" style="background:#1E293B; margin-bottom:4pt; padding:4pt 9pt;">◆ Casio fx-991CN X 中文版 · 考场全流程实操指南（8 大神技 + 题型速配表）<span class="page-marker">@@ANCHOR:sec-calc@@</span></div>

  <div class="calc-master" style="margin-bottom:4.5pt;">
    <div class="cm-header" style="padding:3.5pt 8.5pt; font-size:8.3pt;">▸ 核心按键操作 ①–⑧（全部按中文版 fx-991CN X 真实菜单核对）</div>
    <div class="cm-grid" style="gap:3.6pt; padding:4.2pt;">
      <div class="cm-item" id="ref-c1" style="padding:3.6pt 5.8pt; font-size:7.25pt; line-height:1.32;">
        <div class="cm-h" style="font-size:7.8pt; margin-bottom:2pt; padding-bottom:1.5pt;">操作 ①：<code>÷R</code> 带余除法（求商与余数 · 首选）</div>
        <p><b>首选：</b>按 {k_divr}（红色 <b>÷R</b>）直出 <b>商 <i>Q</i>、余 <i>R</i></b>（例：<code>16762 ÷R 7378 =</code> → <b>Q=2, R=2006</b>）。</p>
        <p><b>降级兜底：</b>{k_ab}（分数按 {k_sd} 记商 <i>Q</i>）→ {k_amq} 得余数。</p>
        <p class="cm-warn"><b>4 大避坑：</b>① <code>Ans</code> 只存<b>商</b>不存余数（下步勿按 <code>Ans</code> 平方）；② 负数 / <i>A</i>&lt;<i>B</i> / 超大数自动降级普通除法；③ <code>÷R</code> 勿嵌套进算式中间；④ 单步超 10<sup>10</sup> 丢精度，须步步取模。</p>
      </div>
      <div class="cm-item" id="ref-c2" style="padding:3.6pt 5.8pt; font-size:7.25pt; line-height:1.32;">
        <div class="cm-h" style="font-size:7.8pt; margin-bottom:2pt; padding-bottom:1.5pt;">操作 ②：负数取模化正（小负数 / 大负数）</div>
        <p><b>小负数（−31 mod 11）：</b>{k_neg1} 后 {k_neg2} 连按 {k_eq} 直到变正；或估算倍数按 {k_neg3} → <b>2</b>。</p>
        <p><b>大负数（−12345 mod 77）：</b>先按 <code>12345 ÷R 77 =</code> 得余 25；余 0 得 0，否则 <b>77 − 25 = 52</b>。</p>
        <p class="cm-note"><b>适用：</b>仿射解密 <i>C</i>−<i>b</i>、扩展欧几里得 <i>t</i>&lt;0、Hill 伴随副对角变号、椭圆曲线 <i>y</i><sub>3</sub> 与负分母。</p>
      </div>
      <div class="cm-item" id="ref-c3" style="padding:3.6pt 5.8pt; font-size:7.25pt; line-height:1.32;">
        <div class="cm-h" style="font-size:7.8pt; margin-bottom:2pt; padding-bottom:1.5pt;">操作 ③：质因数分解（<code>FACT</code>）</div>
        <p>输 10 位内正整数（如 <code>231</code>）按 {k_eq} → {k_fact}（黄色 <b>FACT</b>）→ <b>3 × 7 × 11</b>（素数不变）。</p>
        <p><b>秒验 gcd：</b><code>24140 = 2²×5×17×71</code>、<code>16762 = 2×17²×29</code> → 公共质因子积 <b>2×17 = 34</b>。</p>
        <p class="cm-note">按 3 位以内素数（≤997）试除；括号部分如 <code>(10007)</code> 超上限，<b>未必是素数</b>，需核查。</p>
      </div>
      <div class="cm-item" id="ref-c4" style="padding:3.6pt 5.8pt; font-size:7.25pt; line-height:1.32;">
        <div class="cm-h" style="font-size:7.8pt; margin-bottom:2pt; padding-bottom:1.5pt;">操作 ④：十进制转二进制（<code>BIN</code> 拆 2 的幂和）</div>
        <p>① {k_m3} 进<b>「基数」</b>，确认 <code>Dec</code>（若停在 <code>Bin</code> 按 {k_x2} 切 <code>Dec</code>）；<br>② 输十进制指数（如 <code>53</code>）{k_eq} → {k_log}（<b>BIN</b>）忽略前导 0 得 <code>110101</code> = <b>32+16+4+1</b>（查 P2 表 4 附）。</p>
        <p class="cm-warn">算完务必按 {k_m1} 切回普通计算模式，否则无法输小数或分数。</p>
      </div>
      <div class="cm-item" id="ref-c5" style="padding:3.6pt 5.8pt; font-size:7.25pt; line-height:1.32;">
        <div class="cm-h" style="font-size:7.8pt; margin-bottom:2pt; padding-bottom:1.5pt;">操作 ⑤：<code>CALC</code> 单/多变量代值 &amp; 迭代累乘取模</div>
        <p><b>单变量 CALC：</b>输含 <i>X</i>（{k_x}）表达式（如仿射 <code>3X+15</code>、曲线 <code>X³+X+6</code>）→ {k_calc} 连续换值。</p>
        <p><b>多变量 CALC（扩展欧几里得神器）：</b>输 <code>A−C×B</code> → 每行按 {k_calc} 依次填 <i>t</i><sub>上上</sub>、商 <i>q</i>、<i>t</i><sub>上</sub>，自动处理负号防漏括号；用 <code>↑</code> 在 <code>÷R</code> 与 <code>A−C×B</code> 间切换。</p>
        <p><b>累乘找 <i>k</i>（<i>a<sup>k</sup></i> mod <i>m</i>）：</b>从 <i>a</i> 起每步手输余数乘 <i>a</i> 再 <code>÷R <i>m</i></code>（7→49→343÷R71→59 得 <i>k</i>=3）。</p>
      </div>
      <div class="cm-item" id="ref-c6" style="padding:3.6pt 5.8pt; font-size:7.25pt; line-height:1.32;">
        <div class="cm-h" style="font-size:7.8pt; margin-bottom:2pt; padding-bottom:1.5pt;">操作 ⑥：<code>MENU 4</code> 矩阵乘、行列式与伴随（Hill）</div>
        <p>① {k_m4} → <code>1:MatA</code> 选行列 (1~4) 录入；{k_ac} → {k_optn} → <code>1:定义矩阵</code> 录 <code>2:MatB</code>；{k_optn} 算 <code>MatA×MatB</code>。</p>
        <p>② <b>行列式：</b>{k_det}；<b>3×3 伴随：</b><code>Det(MatA)×MatA</code>{k_invk}（<b>必按专用 x⁻¹，勿用幂键</b>）{k_eq} 得 adj(<i>A</i>)，微差取整验算。</p>
        <p>③ <b>批量加解密：</b>最多 4 组行向量按行拼成 <code>4×2</code>/<code>4×3</code> 录 <code>MatB</code>，算一次 <code>MatB×MatA</code> 再 <code>÷R 26</code>。完后 {k_m1}。</p>
      </div>
      <div class="cm-item" id="ref-c7" style="padding:3.6pt 5.8pt; font-size:7.25pt; line-height:1.32;">
        <div class="cm-h" style="font-size:7.8pt; margin-bottom:2pt; padding-bottom:1.5pt;">操作 ⑦：<code>MENU 7</code> 函数表格（椭圆曲线批量列点）</div>
        <p>{k_m7} 进<b>「表格」</b>，输 <code>f(x)=x³+ax+b</code>、<code>g(x)=x²</code>，设 <code>0~p−1</code> 步长 <code>1</code>（双函数最多 30 行覆盖 <i>p</i>≤29；单函数 45 行）。</p>
        <p class="cm-warn"><b>勿用 <code>MENU 7</code> 直接算大指数 <i>a<sup>x</sup></i></b>（超 10<sup>10</sup> 失真）；完后 {k_m1} 切回。</p>
      </div>
      <div class="cm-item" id="ref-c8" style="padding:3.6pt 5.8pt; font-size:7.25pt; line-height:1.32;">
        <div class="cm-h" style="font-size:7.8pt; margin-bottom:2pt; padding-bottom:1.5pt;">操作 ⑧：考场一键急救与高频异常排查</div>
        <p>• <b>模式切乱/按键异常：</b>立刻按 {k_m1} 回「1:计算」主模式；分数看商按 {k_sd}。<br>
        • <b>出现 <code>×10¹²</code>：</b>已超精度丢低位，必须改反复平方步步取模。<br>
        • <b>带分数误区：</b>勿用 <code>SHIFT+S⇔D</code> 读分子当余数（会自动约分）。</p>
      </div>
    </div>
  </div>

  <div class="ref-card" style="padding:4pt 7pt; margin-bottom:0;">
    <div class="ref-title" style="margin-bottom:2.5pt; font-size:8pt;">▸ 按题型秒选计算器功能速配表（看到题型直接套对应组合）</div>
    <table class="radar-table" style="margin-bottom:0; font-size:7.05pt;">
      <thead>
        <tr><th style="width:16%; padding:2.5pt 4.5pt;">考试模块 / 题型</th><th style="width:44%; padding:2.5pt 4.5pt;">推荐计算器组合动作</th><th style="width:40%; padding:2.5pt 4.5pt;">考场最高频易错点</th></tr>
      </thead>
      <tbody>
        <tr><td style="padding:2.3pt 4.5pt;"><b>仿射密码</b></td><td style="padding:2.3pt 4.5pt;"><code>CALC</code> 输 <code>aX+b</code> 批量算 → 正数 <code class="nw">÷R 26</code> / 负数加 26 化正</td><td style="padding:2.3pt 4.5pt;">解密 <i>C</i>−<i>b</i> 常为负，勿直接对负数按 <code>÷R</code></td></tr>
        <tr><td style="padding:2.3pt 4.5pt;"><b>Hill 矩阵</b></td><td style="padding:2.3pt 4.5pt;"><code class="nw">MENU 4</code> 算 <code>Det</code>、<code>Det×MatA⁻¹</code> 伴随、<code>MatB×MatA</code> 批量乘</td><td style="padding:2.3pt 4.5pt;">求逆必按专用 <code>x⁻¹</code>；完后切回 <code class="nw">MENU 1</code></td></tr>
        <tr><td style="padding:2.3pt 4.5pt;"><b>欧几里得 / 模逆</b></td><td style="padding:2.3pt 4.5pt;"><code>÷R</code> 一步出 <i>q, r</i> + <code>CALC(A−C×B)</code> 算 <i>t</i> 列 + <code>FACT</code> 验 gcd</td><td style="padding:2.3pt 4.5pt;">终值 <i>t</i>&lt;0 必加 <i>m</i> 化正；<code class="nw">(a×答案) ÷R m</code> 验余 1</td></tr>
        <tr><td style="padding:2.3pt 4.5pt;"><b>RSA 算法</b></td><td style="padding:2.3pt 4.5pt;"><code>FACT</code> 拆 <i>n</i> 算 φ(<i>n</i>) + <code class="nw">MENU 3(BIN)</code> 拆指数 + 步步 <code class="nw">÷R n</code></td><td style="padding:2.3pt 4.5pt;">勿按 <code>Ans</code> 续平方（存商）；私钥模 φ(<i>n</i>)，加解密模 <i>n</i></td></tr>
        <tr><td style="padding:2.3pt 4.5pt;"><b>椭圆曲线 ECC</b></td><td style="padding:2.3pt 4.5pt;"><code class="nw">MENU 7</code> 双函数批量列点；算 2<i>G</i>/3<i>G</i> 后 <code>CALC</code> + <code class="nw">÷R p</code> 验点</td><td style="padding:2.3pt 4.5pt;">负分母先加 <i>p</i> 化正再查逆元；验方程后单核 <i>y</i><sub>3</sub> 符号</td></tr>
        <tr><td style="padding:2.3pt 4.5pt;"><b>DH / ElGamal</b></td><td style="padding:2.3pt 4.5pt;"><code class="nw">MENU 3(BIN)</code> + 步步 <code class="nw">÷R q</code> 算模幂；反推 <i>k</i> 手输余数累乘 <code class="nw">÷R q</code></td><td style="padding:2.3pt 4.5pt;">勿用 <code class="nw">MENU 7</code> 硬算大 <i>a<sup>x</sup></i>；ElGamal 密文是 (<i>C</i><sub>1</sub>, <i>C</i><sub>2</sub>)</td></tr>
      </tbody>
    </table>
  </div>
</section>'''


def build_module_01() -> str:
    C = "#0F766E"
    L = "#F0FDFA"

    pf_rows_data = [
        (1, "MU", "M(1,1), U(2,1)", '<span class="pf-r2">②同列下移</span>', "UZ"),
        (2, "ST", "S(5,2), T(5,3)", '<span class="pf-r1">①同行右移</span>', "TB"),
        (3, "SE", "S(5,2), E(4,1)", '<span class="pf-r3">③矩形换列</span>', "DL"),
        (4, "EY", "E(4,1), Y(3,5)", '<span class="pf-r3">③矩形换列</span>', "GZ"),
        (5, "OU", "O(2,3), U(2,1)", '<span class="pf-r1">①同行右移</span>', "PN"),
        (6, "OV", "O(2,3), V(3,2)", '<span class="pf-r3">③矩形换列</span>', "NW"),
        (7, "ER", "E(4,1), R(4,4)", '<span class="pf-r1">①同行右移</span>', "LG"),
        (8, "CA", "C(5,5), A(4,3)", '<span class="pf-r3">③矩形换列</span>', "TG"),
        (9, "DO", "D(5,1), O(2,3)", '<span class="pf-r3">③矩形换列</span>', "TU"),
        (10, "GA", "G(4,5), A(4,3)", '<span class="pf-r1">①同行右移</span>(G→E)', "ER"),
        (11, "NW", "N(2,2), W(3,3)", '<span class="pf-r3">③矩形换列</span>', "OV"),
        (12, "ES", "E(4,1), S(5,2)", '<span class="pf-r3">③矩形换列</span>', "LD"),
        (13, "TC", "T(5,3), C(5,5)", '<span class="pf-r1">①同行右移</span>(C→D)', "BD"),
        (14, "OM", "O(2,3), M(1,1)", '<span class="pf-r3">③矩形换列</span>', "UH"),
        (15, "IN", "I(1,4), N(2,2)", '<span class="pf-r3">③矩形换列</span>', "FP"),
        (16, "GA", "G(4,5), A(4,3)", '<span class="pf-r1">①同行右移</span>', "ER"),
        (17, "TO", "T(5,3), O(2,3)", '<span class="pf-r2">②同列下移</span>(T→H)', "HW"),
        (18, "NC", "N(2,2), C(5,5)", '<span class="pf-r3">③矩形换列</span>', "QS"),
        (19, "EX", "E(4,1), X(3,4)", '<span class="pf-r3">③矩形换列</span>', "RZ"),
    ]
    pf_side_rows = []
    for i in range(10):
        l = pf_rows_data[i]
        r = pf_rows_data[i + 10] if i + 10 < len(pf_rows_data) else None
        r_html = (
            f'<td class="c">{r[0]}</td><td class="c mono"><b>{r[1]}</b></td><td>{r[2]}</td><td>{r[3]}</td><td class="c mono ans-cell">{r[4]}</td>'
            if r else '<td colspan="5" style="background:#F8FAFC; color:#64748B; text-align:center;">（共 19 组，38 字母含末尾补 X）</td>'
        )
        pf_side_rows.append(
            f'<tr><td class="c">{l[0]}</td><td class="c mono"><b>{l[1]}</b></td><td>{l[2]}</td><td>{l[3]}</td><td class="c mono ans-cell">{l[4]}</td>'
            f'<td class="split-sep"></td>{r_html}</tr>'
        )
    pf_table_body = "".join(pf_side_rows)

    pt_s, kw_s, ct_s = "EXPLANATION", "LEGLEGLEGLE", "PBVWETLXOZR"
    vig_rows = []
    for i in range(11):
        pv, kv = ord(pt_s[i]) - 65, ord(kw_s[i]) - 65
        sv = pv + kv
        cv = sv % 26
        mark = ' style="background:#FEF2F2; font-weight:700; color:#B91C1C;"' if sv >= 26 else ""
        vig_rows.append(
            f'<tr><td class="c">{i+1}</td><td class="c mono"><b>{pt_s[i]}</b></td><td class="c">{pv}</td>'
            f'<td class="c mono">{kw_s[i]}</td><td class="c">{kv}</td>'
            f'<td class="c"{mark}>{sv}</td><td class="c"><b>{cv}</b></td><td class="c mono ans-cell">{ct_s[i]}</td></tr>'
        )
    vig_table_body = "".join(vig_rows)

    affine_method_html = f'''
    <div class="steps-2col">
      <div>
        <div class="sub-h" style="color:{C};">【考法 A】证明合法密钥条件 {prob_ref("p-3-1", "原题 3.1")}</div>
        <ol class="step-list">
          <li><b>分析 <i>b</i>：</b><i>ap</i>+<i>b</i> ≡ <i>aq</i>+<i>b</i> ⇔ <i>ap</i> ≡ <i>aq</i> (mod 26)，碰撞与 <i>b</i> 无关，故 <b><i>b</i> 可任取 0~25</b>。</li>
          <li><b>充分性：</b>若 gcd(<i>a</i>,26)=1，存在逆元 <i>a</i><sup>−1</sup>。由 <i>ap</i> ≡ <i>aq</i> 两边同乘 <i>a</i><sup>−1</sup> 得 <i>p</i> ≡ <i>q</i>，在 0~25 内必有 <i>p</i>=<i>q</i>，故单射可唯一解密。</li>
          <li><b>必要性（反例构造）：</b>若 <i>d</i> = gcd(<i>a</i>,26) &gt; 1，取不同明文 <b><i>p</i>=0</b> 与 <b><i>q</i> = 26/<i>d</i></b>（1 ≤ <i>q</i> ≤ 13）。则 <i>aq</i> − <i>ap</i> = (<i>a</i>/<i>d</i>)×26 ≡ 0 (mod 26)，故 <i>E</i>(0)=<i>E</i>(<i>q</i>) 发生碰撞。</li>
        </ol>
      </div>
      <div>
        <div class="sub-h" style="color:{C};">【考法 B】频率分析破译 {prob_ref("p-3-3", "原题 3.3")}</div>
        <ol class="step-list">
          <li><b>列假设并转编号：</b>默认最高频密文 <i>C</i><sub>1</sub> 对应 <b><i>e</i> (4)</b>，次高频 <i>C</i><sub>2</sub> 对应 <b><i>t</i> (19)</b>（若无解再试其他高频对）{qref("t1-freq", after="。")}</li>
          <li><b>列方程组消 <i>b</i>：</b>{eq_sys("4<i>a</i> + <i>b</i> ≡ <i>C</i><sub>1</sub> (mod 26)", "19<i>a</i> + <i>b</i> ≡ <i>C</i><sub>2</sub> (mod 26)")} 下减上得 {nw("<b>15<i>a</i> ≡ <i>C</i><sub>2</sub> − <i>C</i><sub>1</sub> (mod 26)</b>。")}</li>
          <li><b>乘逆元求 <i>a</i>：</b>查表 15<sup>−1</sup> ≡ <b>7</b> (mod 26) {qref("t2", after="，")}得 <b><i>a</i> ≡ 7×(<i>C</i><sub>2</sub>−<i>C</i><sub>1</sub>) (mod 26)</b>；检查 gcd(<i>a</i>,26)=1。</li>
          <li><b>回代求 <i>b</i> 与解密式：</b><i>b</i> ≡ (<i>C</i><sub>1</sub> − 4<i>a</i>) mod 26；查 <i>a</i><sup>−1</sup> {qref("t2", after="，")}写 <i>p</i> ≡ <i>a</i><sup>−1</sup>(<i>C</i> − <i>b</i>) (mod 26)。</li>
        </ol>
      </div>
    </div>'''

    p33_sol = f'''
    <p>{step_badge("考法B·步骤1", C, L)}<b>列假设并转编号：</b>令最高频 <i>e</i> → <i>B</i>、次高频 <i>t</i> → <i>U</i>，查 {qref("t1")} 得 <i>e</i>=4, <i>t</i>=19, <i>C</i><sub>1</sub>=<i>B</i>=1, <i>C</i><sub>2</sub>=<i>U</i>=20。</p>
    <p>{step_badge("考法B·步骤2", C, L)}<b>列方程组消 <i>b</i>：</b>{eq_sys("4<i>a</i> + <i>b</i> ≡ 1 (mod 26)", "19<i>a</i> + <i>b</i> ≡ 20 (mod 26)")}，下减上得 <b>15<i>a</i> ≡ 19 (mod 26)</b>。</p>
    <p>{step_badge("考法B·步骤3", C, L)}<b>乘逆元求 <i>a</i>：</b>因 15×7 = 105 = 4×26 + 1，查 {qref("t2")} 得 15<sup>−1</sup> ≡ 7 (mod 26)，故 <i>a</i> ≡ 7×19 = 133 ≡ <b>3</b> (mod 26)；检 gcd(3, 26) = 1，密钥合法。</p>
    <p>{step_badge("考法B·步骤4", C, L)}<b>回代求 <i>b</i>、写解密式并验算：</b>代回一式 <i>b</i> ≡ 1 − 4×3 = −11 ≡ <b>15</b> (mod 26) {qref("c2")}；查 3<sup>−1</sup> ≡ 9 (mod 26) {qref("t2")}，得 <i>p</i> ≡ 9(<i>C</i> − 15) ≡ 9<i>C</i> + 21 (mod 26)。<br>
    验算：3×4+15=27≡1(<i>B</i>)，3×19+15=72≡20(<i>U</i>) ✓。（注：此为频率假设下的候选密钥，若有完整密文应进一步核验语义。）</p>'''

    p318_sol = f'''
    <p>{step_badge("图① 行列式 & 查逆元", C, L)}det <i>A</i> = 2×22 − 3×1 = 41 ≡ <b>15</b> (mod 26)，gcd(15, 26) = 1 故可逆；查表 {qref("t2")} 或欧几里得（26=15+11, 15=11+4, 11=2×4+3, 4=3+1 回代得 1=7×15−4×26）得 Δ<sup>−1</sup> = 15<sup>−1</sup> ≡ <b>7</b> (mod 26)。</p>
    <p>{step_badge("图② 伴随矩阵口诀", C, L)}主对角 (2, 22) 互换、副对角 (3, 1) 变号 ⇒ adj(<i>A</i>) = {mat2('22','−3','−1','2')}。</p>
    <p>{step_badge("图③ 乘 Δ⁻¹ 取模", C, L)}<i>A</i><sup>−1</sup> ≡ 7 · {mat2('22','−3','−1','2')} = {mat2('154','−21','−7','14')} ≡ <b>{mat2('24','5','19','14')}</b> (mod 26)（154=5×26+24，−21+26=5，−7+26=19 {qref("c2", after="）。")}</p>
    <p>{step_badge("图④ 乘法验算", C, L)}按「行×列」左右相乘（如左上 2×24+3×19=105=4×26+1≡1，52=2×26≡0，442=17×26≡0，313=12×26+1≡1）：<br>
    {mat2('2','3','1','22')}{mat2('24','5','19','14')} = {mat2('105','52','442','313')} ≡ {mat2('1','0','0','1')} (mod 26)；&nbsp;
    {mat2('24','5','19','14')}{mat2('2','3','1','22')} = {mat2('53','182','52','365')} ≡ {mat2('1','0','0','1')} (mod 26) ✓。</p>'''

    parts = [
        '<section class="page-section page-m1">',
        module_banner("01", "古典密码学", "Classical Cryptography", C, L,
                      "仿射密码（判定/频率分析）、Playfair（构表/加密/解密）、Hill（矩阵模26求逆与加解密）、Vigenère | 原题：3.1、3.3、3.10、3.11(a)、3.18(a)、3.19",
                      "sec-m1"),
        f'<div class="prereq-hero">{svg_mod_clock()}</div>',

        # 1.1 Affine
        type_header("题型 1.1", "仿射 Caesar 密码（合法密钥判定、加解密、频率分析破译）", C, "t1-1", [("习题 3.1", "p-3-1"), ("习题 3.3", "p-3-3")]),
        info_grid(
            "<ul>"
            "<li>出现 <i>C</i> = (<i>ap</i> + <i>b</i>) mod 26（或 <i>y</i> = (<i>ax</i>+<i>b</i>) mod 26）、「仿射密码」。</li>"
            "<li>问法 A：求参数 <i>a, b</i> 的合法范围、不合法的 <i>a</i>、证明唯一可解条件。</li>"
            "<li>问法 B：给密文中出现最多和次之的两个字母，推测 (<i>a, b</i>) 并写解密公式。</li>"
            "<li>问法 C：给定 <i>a, b</i> 加密或解密单词（凯撒密码即 <i>a</i>=1 特例）。</li>"
            "</ul>",
            "<ul>"
            f"<li><b>字母编号：</b><i>A</i>=0, <i>B</i>=1, …, <i>Z</i>=25（页眉与 {qref('t1')} 可查；先确认题干是否从 0 编起）。</li>"
            "<li><b>单射与碰撞：</b>「单射」= 不同明文加密后不会撞成同一密文（撞车叫「碰撞」，会无法唯一解密）；「模 26 剩余类」即同余的一组数，标准代表取 0~25。</li>"
            f"<li><b>模 26 逆元：</b>不可除以 <i>a</i>，必须乘 <i>a</i><sup>−1</sup>（仅 gcd(<i>a</i>,26)=1 时存在）{qref('t2', after='。')}</li>"
            "</ul>"
        ),
        svg_affine_pipeline(),
        method_box("仿射密码解题步骤", affine_method_html, C, sec_id="m1-1"),
        calc_tip(f"批量算仿射加密/解密时，输入 <code>3X+15</code> 按 {kbd('CALC')} {qref('c5-calc')}，依次输入明文编号按 {kbd('=')}；正结果用 <code>结果 ÷R 26</code> 取余 {qref('c1')}，负结果按 {qref('c2')} 化正。"),
        pitfall_box(f"① 若用 <i>e</i>(4), <i>t</i>(19) 算出的 <i>a</i> 为偶数或 13，说明假设不成立，换 {sec_ref('sec-affine-ext', '备选高频组合')}；② 频率法为统计推测，答题末尾补一句“若有完整密文应进一步核验语义”；③ 算完把两高频字母代回 <i>ap</i>+<i>b</i> mod 26 验算。"),
        orig_problem(
            "3.1", "仿射 Caesar 密码的合法密钥（教材 P59）", "p-3-1",
            "以 <i>A</i>=0, <i>B</i>=1, …, <i>Z</i>=25 编号，考虑加密函数 <i>C</i> = (<i>ap</i> + <i>b</i>) mod 26。为保证不同明文字母能够被唯一解密，分析：(a) 参数 <i>b</i> 的选择是否需要限制；(b) 哪些 <i>a</i> 会使加密映射失去单射性；(c) 给出合法 <i>a</i> 的完整范围，并证明判定条件。",
            f'''
            <p>{step_badge("考法A·步骤1", C, L)}<b>(a) 分析 <i>b</i>：</b>若 <i>ap</i> + <i>b</i> ≡ <i>aq</i> + <i>b</i> (mod 26)，两边减 <i>b</i> 得 <i>ap</i> ≡ <i>aq</i> (mod 26)，碰撞与 <i>b</i> 无关。故 <i>b</i> 可任取模 26 剩余类，标准代表取 <i>b</i> ∈ &#123;0, 1, …, 25&#125;。</p>
            <p>{step_badge("不合法 a 判定", C, L)}<b>(b) 不合法的 <i>a</i>：</b>因 26 = 2 × 13，凡偶数或 13 的倍数均与 26 不互素，标准范围内为 <code>&#123;0, 2, 4, 6, 8, 10, 12, 13, 14, 16, 18, 20, 22, 24&#125;</code>。例：<i>a</i>=2 时 <i>E</i>(0) = <i>b</i> mod 26 = <i>E</i>(13)，发生碰撞。</p>
            <p><b>(c) 充要条件证明：</b><br>
            • {step_badge("考法A·步骤2 充分性", C, L)}若 gcd(<i>a</i>, 26) = 1，则 <i>a</i> 有模 26 逆元 <i>a</i><sup>−1</sup>。由 <i>ap</i> ≡ <i>aq</i> (mod 26) 两边同乘 <i>a</i><sup>−1</sup> 得 <i>p</i> ≡ <i>q</i> (mod 26)，因 <i>p, q</i> ∈ [0,25] 故 <i>p</i> = <i>q</i>，映射单射。<br>
            • {step_badge("考法A·步骤3 必要性反例", C, L)}若 <i>d</i> = gcd(<i>a</i>, 26) &gt; 1，取不同明文 <i>p</i> = 0 与 <i>q</i> = 26/<i>d</i>（1 ≤ <i>q</i> ≤ 13）。因 <i>d</i> 整除 <i>a</i>，有 <i>aq</i> − <i>ap</i> = (<i>a</i>/<i>d</i>) × 26 ≡ 0 (mod 26)，即 <i>E</i>(<i>p</i>) = <i>E</i>(<i>q</i>)，失去单射性。<br>
            综上，合法 <i>a</i> 为 <code>&#123;1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25&#125;</code>（共 12 个），解密公式为 <i>p</i> = <i>a</i><sup>−1</sup>(<i>C</i> − <i>b</i>) mod 26。</p>
            ''',
            "(a) <i>b</i> 可任取 0 ≤ <i>b</i> ≤ 25；(b) 偶数及 13（共 14 个）不合法；(c) 充要条件 <b>gcd(<i>a</i>, 26) = 1</b>，共 12 个合法 <i>a</i>。",
            color=C, method_anchor="m1-1", method_page_key="t1-1", method_label="题型1.1【考法A】步骤 1→3"
        ),
        orig_problem(
            "3.3", "用字母频率分析仿射密码（教材 P60）", "p-3-3",
            "某仿射密码密文中，<code>B</code> 出现最多，<code>U</code> 次之。使用英文的常见字母频率规律，推测其加密密钥并写出解密公式。",
            p33_sol,
            "<b><i>a</i> = 3, <i>b</i> = 15</b>；加密 <i>C</i> = (3<i>p</i> + 15) mod 26；解密 <b><i>p</i> = 9(<i>C</i> − 15) mod 26 ≡ (9<i>C</i> + 21) mod 26</b>。",
            color=C, method_anchor="m1-1", method_page_key="t1-1", method_label="题型1.1【考法B】步骤 1→4",
            params_html="最高频密文 <i>C</i><sub>1</sub> = <code>B</code>(1) ← 假设 <i>e</i>(4) ｜ 次高频密文 <i>C</i><sub>2</sub> = <code>U</code>(20) ← 假设 <i>t</i>(19)"
        ),
        method_box(
            "拓展：仿射/凯撒直接加解密 & 频率分析备选组合",
            '<ul class="bullet-tight">'
            '<li><b>凯撒（移位）密码（<i>a</i>=1 特例）：</b>加密 <i>C</i> = (<i>p</i> + <i>k</i>) mod 26，解密 <i>p</i> = (<i>C</i> − <i>k</i>) mod 26（经典凯撒 <i>k</i> = 3）。</li>'
            '<li><b>仿射加密例（<i>a</i>=3, <i>b</i>=15，加密 <code>CAT</code>）：</b>C(2)→(3×2+15)=21(<b>V</b>)；A(0)→15(<b>P</b>)；T(19)→(57+15)=72≡20(<b>U</b>) ⇒ <code>VPU</code>。</li>'
            f'<li><b>仿射解密例（解密 <code>VPU</code>）：</b>查 3<sup>−1</sup>=9 {qref("t2")}，算 9(<i>C</i>−15) mod 26：V(21)→9×6=54≡2(<b>C</b>)；P(15)→0(<b>A</b>)；U(20)→45≡19(<b>T</b>) ✓。</li>'
            '<li><b>频率分析 4 组常用高频对速查</b>（设最高频密文 <i>C</i><sub>1</sub>、次高频 <i>C</i><sub>2</sub>）：'
            '<br>• <b>(<i>e</i>=4, <i>t</i>=19)：</b>15<i>a</i> ≡ <i>C</i><sub>2</sub>−<i>C</i><sub>1</sub> ⇒ <i>a</i> ≡ 7(<i>C</i><sub>2</sub>−<i>C</i><sub>1</sub>) (mod 26)；'
            '<br>• <b>(<i>t</i>=19, <i>e</i>=4)：</b>15<i>a</i> ≡ <i>C</i><sub>1</sub>−<i>C</i><sub>2</sub> ⇒ <i>a</i> ≡ 7(<i>C</i><sub>1</sub>−<i>C</i><sub>2</sub>) (mod 26)（短文中 <i>t</i> 频率可能高于 <i>e</i>）；'
            '<br>• <b>(<i>e</i>=4, <i>a</i>=0)：</b>4<i>a</i> ≡ <i>C</i><sub>1</sub>−<i>C</i><sub>2</sub> (mod 26)（差为奇数无解；偶数先同除 2 解 2<i>a</i> ≡ (<i>C</i><sub>1</sub>−<i>C</i><sub>2</sub>)/2 mod 13，乘 2<sup>−1</sup>≡7 得 <i>a</i><sub>0</sub>，再取 <i>a</i><sub>0</sub>, <i>a</i><sub>0</sub>+13 中的合法奇数）；'
            '<br>• <b>(<i>e</i>=4, <i>o</i>=14)：</b>10<i>a</i> ≡ <i>C</i><sub>2</sub>−<i>C</i><sub>1</sub> (mod 26)（差为奇数无解；偶数同除 2 解 5<i>a</i> ≡ (<i>C</i><sub>2</sub>−<i>C</i><sub>1</sub>)/2 mod 13，乘 5<sup>−1</sup>≡8 得 <i>a</i><sub>0</sub>，再取 <i>a</i><sub>0</sub>, <i>a</i><sub>0</sub>+13 中的合法奇数）。</li>'
            '</ul>',
            C, sec_id="sec-affine-ext"
        ),

        # 1.2 Playfair
        '<div class="page-break"></div>',
        type_header("题型 1.2", "Playfair 密码（构造 5×5 密钥方阵 &amp; 双字母加密/解密）", C, "t1-2", [("习题 3.10", "p-3-10"), ("习题 3.11(a)", "p-3-11")]),
        info_grid(
            "<ul>"
            "<li>出现「Playfair」「5×5 字母方阵」「以某单词为关键词生成方阵」或「用给定方阵加密/解密」。</li>"
            "<li>两类问法：① 构造 5×5 方阵并说明重复字母处理；② 给方阵和英文句子加密或解密。</li>"
            "</ul>",
            "<ul>"
            "<li>26 个字母填入 5×5 = 25 格，故 <b>I 与 J 合并为一格 <code>I/J</code></b>。</li>"
            "<li>按<b>双字母组（每 2 个字母一组）</b>加密和解密。</li>"
            "<li><b>坐标与解密：</b>方阵按 <code>(行, 列) 1~5</code> 定位；解密将「右移/下移」改为<b>「左移/上移」</b>，矩形不变。</li>"
            "</ul>"
        ),
        method_box(
            f'构造 5×5 密钥方阵 4 步规则 {prob_ref("p-3-10", "原题 3.10", show_page=False)}',
            '<p style="margin:0;"><b>① 大写并合 <code>I/J</code></b> → <b>② 关键词去重</b>（从左到右仅保留首次出现，重复直接删掉，<b>不插 X</b>）→ <b>③ 补余字母</b>（未用字母按 A→Z 顺次接后）→ <b>④ 填入 5×5</b>（每行 5 格，自检共 25 格无遗漏）。</p>',
            C, sec_id="m1-2"
        ),
        svg_playfair_split(),
        svg_playfair_rules(),
        pitfall_box("① <b>两处易错：</b>(1) 构造密钥方阵遇重复字母（如 <code>OCCURRENCE</code>）<b>只去重、不插 X</b>；(2) 明文分组时仅<b>同组两字母相同</b>才插 X，跨组相邻相同（如 <code>ST | SE</code>）不插 X；若组内为 <code>XX</code> 或末尾落单恰好是 <code>X</code>，改用 <code>Q</code> 或 <code>Z</code> 填充。<br>② <b>矩形换列防写反：</b>「保各自的行，换对方的列」——第一个明文字母取「自己的行 + 第二个的列」，第二个取「自己的行 + 第一个的列」，前后顺序不可颠倒。<br>③ <b>抽检：</b>加密后抽 3~4 组密文用「左移/上移/矩形」倒推核对。"),
        orig_problem(
            "3.10", "构造两个 Playfair 密钥矩阵（教材 P61）", "p-3-10",
            "分别以 <code>largest</code>、<code>occurrence</code> 为关键词生成 Playfair 的 5×5 字母方阵，说明如何处理重复字母。",
            f'''
            <p>{step_badge("规则①② 重复处理", C, L)}统一大写、<code>I/J</code> 合并；扫描关键词只保留首次出现（<b>只去重、不插 X</b>），再按 {step_badge("规则③④ 补齐填表", C, L)} 补余字母逐行填入 5×5。</p>
            <div class="two-col-tight" style="margin-top:4px;">
              <div style="flex:1;">
                <p style="margin:0 0 3px 0;"><b>(a) <code>LARGEST</code></b>（①② 无重复字母）<br>
                <span class="tiny">③ 余下：B C D F H I/J K M N O P Q U V W X Y Z</span></p>
                <table class="pf-mat">
                  <tr><td class="pf-kw">L</td><td class="pf-kw">A</td><td class="pf-kw">R</td><td class="pf-kw">G</td><td class="pf-kw">E</td></tr>
                  <tr><td class="pf-kw">S</td><td class="pf-kw">T</td><td>B</td><td>C</td><td>D</td></tr>
                  <tr><td>F</td><td>H</td><td>I/J</td><td>K</td><td>M</td></tr>
                  <tr><td>N</td><td>O</td><td>P</td><td>Q</td><td>U</td></tr>
                  <tr><td>V</td><td>W</td><td>X</td><td>Y</td><td>Z</td></tr>
                </table>
              </div>
              <div style="flex:1;">
                <p style="margin:0 0 3px 0;"><b>(b) <code>OCCURRENCE</code></b> → ①② 去重得 <b><code>OCUREN</code></b>（浅青格为关键词）<br>
                <span class="tiny">③ 余下：A B D F G H I/J K L M P Q S T V W X Y Z</span></p>
                <table class="pf-mat">
                  <tr><td class="pf-kw">O</td><td class="pf-kw">C</td><td class="pf-kw">U</td><td class="pf-kw">R</td><td class="pf-kw">E</td></tr>
                  <tr><td class="pf-kw">N</td><td>A</td><td>B</td><td>D</td><td>F</td></tr>
                  <tr><td>G</td><td>H</td><td>I/J</td><td>K</td><td>L</td></tr>
                  <tr><td>M</td><td>P</td><td>Q</td><td>S</td><td>T</td></tr>
                  <tr><td>V</td><td>W</td><td>X</td><td>Y</td><td>Z</td></tr>
                </table>
              </div>
            </div>''',
            "<code>largest</code>：<code>LARGE / STBCD / FH(I/J)KM / NOPQU / VWXYZ</code>；<code>occurrence</code>：<code>OCURE / NABDF / GH(I/J)KL / MPQST / VWXYZ</code>。",
            color=C, method_anchor="m1-2", method_page_key="t1-2", method_label="构表 4 步规则 ①→④"
        ),
        '<div class="page-break"></div>',
        orig_problem(
            "3.11(a)", "用指定 Playfair 方阵加密（教材 P61）", "p-3-11",
            '''<div class="pf-prob-row">
              <table class="pf-mat pf-inline" style="margin:2px 0;">
                <tr><th class="pf-coord pf-corner">行/列</th><th class="pf-coord">1</th><th class="pf-coord">2</th><th class="pf-coord">3</th><th class="pf-coord">4</th><th class="pf-coord">5</th></tr>
                <tr><th class="pf-coord">1</th><td>M</td><td>F</td><td>H</td><td>I/J</td><td>K</td></tr>
                <tr><th class="pf-coord">2</th><td>U</td><td>N</td><td>O</td><td>P</td><td>Q</td></tr>
                <tr><th class="pf-coord">3</th><td>Z</td><td>V</td><td>W</td><td>X</td><td>Y</td></tr>
                <tr><th class="pf-coord">4</th><td>E</td><td>L</td><td>A</td><td>R</td><td>G</td></tr>
                <tr><th class="pf-coord">5</th><td>D</td><td>S</td><td>T</td><td>B</td><td>C</td></tr>
              </table>
              <div class="pf-prob-text">
                使用左侧 5×5 方阵（已附行列号 <code>1~5</code> 方便定位坐标），加密消息：<br>
                <code>Must see you over Cadogan West. Coming at once.</code><br>
                <span class="tiny">提示：坐标写成 <code>(行, 列)</code>，规则色标与上一页三图严格一致（<span class="pf-r1">①同行右移</span> / <span class="pf-r2">②同列下移</span> / <span class="pf-r3">③矩形换列</span>）。</span>
              </div>
            </div>''',
            f'''
            <p>{step_badge("P{{P:t1-2}}·分组① 清理", C, L)}去空格标点大写得 37 字母 <code>MUSTSEEYOUOVERCADOGANWESTCOMINGATONCE</code>。<br>
            {step_badge("P{{P:t1-2}}·分组②③④ 切组补X", C, L)}连续两两切分：<code>MU ST SE EY OU OV ER CA DO GA NW ES TC OM IN GA TO NC E</code>（无组内重复，两 S 跨组不插 X；末尾落单 <code>E</code> 补 <code>X</code> 成 <code>EX</code>，共 19 组）。</p>
            <p>{step_badge("P{{P:t1-2}}·替换规则 ①②③", C, L)}逐组按坐标（行,列 从 1 起）查表加密（规则颜色对应 P{{{{P:t1-2}}}} 三图）：</p>
            <table class="compact-table">
              <thead>
                <tr>
                  <th>#</th><th>明文</th><th>坐标</th><th>对应规则</th><th>密文</th>
                  <th class="split-sep"></th>
                  <th>#</th><th>明文</th><th>坐标</th><th>对应规则</th><th>密文</th>
                </tr>
              </thead>
              <tbody>{pf_table_body}</tbody>
            </table>
            <p style="margin-top:3px;">{step_badge("下方解密抽检", C, L)}对密文按同行左移、同列上移、矩形换列倒推，可恢复原 37 字母及末尾填充 <code>X</code> ✓。</p>''',
            "分组密文：<code>UZ TB DL GZ PN NW LG TG TU ER OV LD BD UH FP ER HW QS RZ</code><br>连续密文：<code><b>UZTBDLGZPNNWLGTGTUEROVLDBDUHFPERHWQSRZ</b></code>",
            break_avoid=False, color=C, method_anchor="t1-2", method_page_key="t1-2", method_label="分组 ①→④ + 替换规则 ①②③"
        ),
        method_box(
            "Playfair 解密步骤（密文 → 明文）",
            '<ol class="step-list">'
            '<li><b>两两切分密文：</b>密文长度必为偶数，直接每 2 字母切一组（解密阶段不插 X）。</li>'
            '<li><b>逆向替换规则：</b>'
            '<br>• <b>同行：</b>各自<b>向左</b>移 1 格（第 1 列循环回第 5 列）；'
            '<br>• <b>同列：</b>各自<b>向上</b>移 1 格（第 1 行循环回第 5 行）；'
            '<br>• <b>不同行列（矩形）：</b>规则不变，仍为「保各自的行，换对方的列」。</li>'
            '<li><b>后处理还原：</b>拼接双字母组，按英文语义去掉用于拆重或末尾补齐的填充字母 <code>X</code>，并确定 <code>I/J</code>。</li>'
            '</ol>'
            '<div class="worked-strip" style="background:#F0FDFA; border-color:#5EEAD4; border-left-color:#0F766E;">'
            '<b>【解密逆推示范（沿用上方 5×5 方阵，还原前 3 组密文 <code>UZ TB DL</code>）】</b><br>'
            '• <code>UZ</code>：U(2,1), Z(3,1) <span class="pf-r2">同列上移</span> → M(1,1), U(2,1) ⇒ <b><code>MU</code></b>；&nbsp;&nbsp;'
            '• <code>TB</code>：T(5,3), B(5,4) <span class="pf-r1">同行左移</span> → S(5,2), T(5,3) ⇒ <b><code>ST</code></b>；<br>'
            '• <code>DL</code>：D(5,1), L(4,2) <span class="pf-r3">矩形换列</span>（保行换列）→ S(5,2), E(4,1) ⇒ <b><code>SE</code></b>；&nbsp;&nbsp;'
            '拼接得 <code>MUSTSE…</code>（与原明文一致 ✓）。'
            '</div>',
            C
        ),

        # 1.3 Hill Matrix Inverse
        '<div class="page-break"></div>',
        type_header("题型 1.3", "Hill 密码与矩阵的模 26 逆", C, "t1-3", [("习题 3.18(a)", "p-3-18"), "跨模块：模逆"]),
        info_grid(
            "<ul>"
            "<li>给出 2×2（或 3×3）整数矩阵 <i>A</i>，要求求模 26 逆矩阵并用乘法验证。</li>"
            "<li>或给出 Hill 密码密钥矩阵 <i>K</i>，要求加密明文或先求 <i>K</i><sup>−1</sup> 再解密密文。</li>"
            "</ul>",
            f"<ul>"
            f"<li><b>二阶行列式与伴随：</b>det {mat2('<i>a</i>','<i>b</i>','<i>c</i>','<i>d</i>')} = <i>ad</i>−<i>bc</i>；adj = 主对角互换、副对角变号。</li>"
            f"<li><b>可逆条件：</b>模 26 下需 <b>gcd(det <i>A</i>, 26) = 1</b>（不是 det <i>A</i> ≠ 0）。</li>"
            f"<li><b>乘法（行×列）：</b>{mat2('<i>a</i>','<i>b</i>','<i>c</i>','<i>d</i>')}{mat2('<i>e</i>','<i>f</i>','<i>g</i>','<i>h</i>')} = {nw(mat2('<i>ae</i>+<i>bg</i>','<i>af</i>+<i>bh</i>','<i>ce</i>+<i>dg</i>','<i>cf</i>+<i>dh</i>') + '。')}</li>"
            f"</ul>"
        ),
        f'<div id="m1-3">{svg_hill_matrix()}</div>',
        method_box(
            "Hill 加解密算例与 3×3 矩阵求逆",
            '<ul class="bullet-tight">'
            f'<li><b>Hill 加密 / 解密约定：</b>按矩阵阶数分组（2 阶每 2 字母转数字向量 {qref("t1")}，不够长末尾补 <code>X</code>）。Stallings 教材默认<b>行向量右乘 <i>C</i> ≡ <i>PK</i> (mod 26)</b>、解密 <b><i>P</i> ≡ <i>CK</i><sup>−1</sup></b>（若题干给列向量则用 <i>C</i> ≡ <i>KP</i>、<i>P</i> ≡ <i>K</i><sup>−1</sup><i>C</i>）。</li>'
            '<li><b>完整数字示范（取下方 <i>K</i> = [[2,3],[1,22]]、<i>K</i><sup>−1</sup> = [[24,5],[19,14]]，行向量加密 <code>HI</code>）：</b>'
            '<br>• 加密 <code>HI</code>（<i>P</i>=[7, 8]）：<i>C</i> = [7, 8]<i>K</i> = [7×2+8×1, 7×3+8×22] = [22, 197] ≡ [22, 15] ⇒ 密文 <b><code>WP</code></b>；'
            '<br>• 解密 <code>WP</code>：<i>P</i> = [22, 15]<i>K</i><sup>−1</sup> = [22×24+15×19, 22×5+15×14] = [813, 320] ≡ [7, 8] ⇒ 明文 <b><code>HI</code></b> ✓。</li>'
            f'<li><b>3×3 矩阵模 26 求逆：</b>① <code>MENU 4</code> 算 det <i>A</i> 取模 26 查 Δ<sup>−1</sup> {qref("c6")}{qref("t2")}；② 直接在计算器算 <code>Det(MatA) × MatA⁻¹</code> 得整数伴随矩阵 adj(<i>A</i>)（免手算 9 个代数余子式与转置）；③ 逐项乘 Δ<sup>−1</sup> 取模 26 并验 <i>AA</i><sup>−1</sup> ≡ <i>I</i>。</li>'
            '</ul>',
            C
        ),
        calc_tip(f"<b>验算 <i>A</i><sup>−1</sup>：</b>{kstep('MENU','4')} 录 <code>MatA, MatB</code> {qref('c6')} 算 <code>MatA×MatB</code>，查对角线 ≡1、非对角线 ≡0 (mod 26)。<b>批量加解密：</b>最多 4 组行向量按行拼成 <code>4×2</code>（或 <code>4×3</code>）矩阵 <code>MatB</code>，一次 <code>MatB×MatA</code> 再逐项 <code>÷R 26</code>。"),
        orig_problem(
            "3.18(a)", "计算矩阵的模 26 逆（教材 P62）", "p-3-18",
            f"求矩阵 <i>A</i> = {mat2('2','3','1','22')} 在模 26 下的逆矩阵，并用矩阵乘法验证。",
            p318_sol,
            f"<b><i>A</i><sup>−1</sup> ≡ {mat2('24','5','19','14')} (mod 26)</b>",
            color=C, method_anchor="m1-3", method_page_key="t1-3", method_label="上方 4 步图 ①→④",
            params_html="对应二阶矩阵：<i>a</i> = 2, <i>b</i> = 3, <i>c</i> = 1, <i>d</i> = 22（模 26）"
        ),

        # 1.4 Vigenere
        '<div class="page-break"></div>',
        type_header("题型 1.4", "Vigenère（维吉尼亚）密码加密与解密", C, "t1-4", [("习题 3.19", "p-3-19")]),
        info_grid(
            "<ul>"
            "<li>出现「Vigenère / 维吉尼亚密码」「循环关键词」「多表代换加密/解密」。</li>"
            "<li>给定短关键词（如 <code>leg</code>）与明文（或密文），要求逐位加密或解密。</li>"
            "</ul>",
            "<ul>"
            "<li>关键词周期性循环重复，直到与明文/密文等长。</li>"
            "<li>加密做模 26 加法：<i>c<sub>i</sub></i> = (<i>p<sub>i</sub></i> + <i>k<sub>i</sub></i>) mod 26；解密做模 26 减法：<i>p<sub>i</sub></i> = (<i>c<sub>i</sub></i> − <i>k<sub>i</sub></i>) mod 26。</li>"
            "</ul>"
        ),
        svg_vigenere_strip(),
        method_box(
            f'Vigenère 加密与解密 4 步流程 {prob_ref("p-3-19", "原题 3.19", show_page=False)}',
            '<ol class="step-list">'
            '<li><b>对齐两行：</b>去掉空格，第一行逐格写明文（或密文，共 <i>L</i> 个字母），第二行循环写关键词至满 <i>L</i> 位。</li>'
            f'<li><b>字母转数字：</b>在字母下标出 0~25 编号（直接看页眉字母条或 {qref("t1")}）。</li>'
            f'<li><b>逐列运算并取模 26：</b>加密相加（和 ≥ 26 减 26）；解密用<b>密文减密钥</b>（差 &lt; 0 加 26 {qref("c2")}，勿写成 <i>k<sub>i</sub></i>−<i>c<sub>i</sub></i>）。</li>'
            '<li><b>转回字母并抽检：</b>查回大写字母；任抽 2~3 列反向加减核对。</li>'
            '</ol>',
            C, sec_id="m1-4"
        ),
        orig_problem(
            "3.19", "Vigenère 密码加密（教材 P62）", "p-3-19",
            "以 <code>leg</code> 为循环关键词，用 Vigenère 密码对 <code>explanation</code> 加密，列出字母与数值计算过程。",
            f'''
            <p>{step_badge("步骤①② 对齐与转数字", C, L)}明文 <code>EXPLANATION</code> 长 <i>L</i>=11，关键词 <code>LEG</code> 循环对齐为 <code>LEGLEGLEGLE</code>；查 {qref("t1")} 得 <code>LEG</code> = 11, 4, 6。</p>
            <p>{step_badge("步骤③④ 逐列相加取模 & 转字母", C, L)}按加密式 <i>c<sub>i</sub></i> = (<i>p<sub>i</sub></i> + <i>k<sub>i</sub></i>) mod 26 逐列计算：</p>
            <table class="compact-table">
              <thead>
                <tr><th>位置</th><th>明文字母(①)</th><th><i>p<sub>i</sub></i>(②)</th><th>密钥字母(①)</th><th><i>k<sub>i</sub></i>(②)</th><th>和 <i>p<sub>i</sub></i>+<i>k<sub>i</sub></i>(③)</th><th><i>c<sub>i</sub></i> mod 26(③)</th><th>密文字母(④)</th></tr>
              </thead>
              <tbody>{vig_table_body}</tbody>
            </table>
            <p style="margin-top:3px;">{step_badge("步骤④ 抽检（附解密示范）", C, L)}取密文 <code>PBVW</code> + 密钥 <code>LEGL</code>，用 <i>p<sub>i</sub></i> = (<i>c<sub>i</sub></i> − <i>k<sub>i</sub></i>) mod 26 倒推：
            P(15)−L(11)=4(<b>E</b>)；B(1)−E(4)=−3≡23(<b>X</b>)；V(21)−G(6)=15(<b>P</b>)；W(22)−L(11)=11(<b>L</b>) ⇒ 还原 <code>EXPL</code> ✓。</p>''',
            "明文：<code>EXPLANATION</code> ｜ 密钥：<code>LEGLEGLEGLE</code> ｜ 密文：<code><b>PBVWETLXOZR</b></code>",
            color=C, method_anchor="m1-4", method_page_key="t1-4", method_label="Vigenère 步骤 1→4"
        ),
        '</section>',
    ]
    return "\n".join(parts)
