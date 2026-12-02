"""Module 02 (Modular Inverse & Number Theory) and Module 03 (RSA Algorithm)."""
from helpers import (
    kbd, kstep, frac, nw, math_sym, qref, sec_ref, prob_ref, step_badge,
    module_banner, type_header, info_grid, method_box, calc_tip, pitfall_box, orig_problem,
)
from svg_diagrams import svg_gcd_relay, svg_egcd_table_flow, svg_fast_modexp, svg_rsa_flow, svg_rsa_modes


def build_module_02() -> str:
    C = "#1D4ED8"
    L = "#EFF6FF"
    k_eq = kbd("=")
    k_fact = kbd("SHIFT", "°'″")

    parts = [
        '<section class="page-section page-m2">',
        module_banner(
            "02", "模逆与数论基础", "Modular Inverse &amp; Number Theory", C, L,
            "欧几里得求 gcd、扩展欧几里得 3 列表格法、一次同余方程、中国剩余定理 (CRT)、模运算证明与群判定 | 原题：2.12(a)、2.16(a)、2.3、2.9、5.2",
            "sec-m2"
        ),
        f'''
        <div class="three-col-strip">
          <div class="concept-card" style="border-top: 3px solid {C};">
            <div class="cc-title">① 带余除法（商和余数）</div>
            <div class="cc-body">任意整数除以正整数 <i>b</i> 可唯一写成 <b><i>a</i> = <i>qb</i> + <i>r</i></b>（0 ≤ <i>r</i> &lt; <i>b</i>）。<br><span class="tiny">例：19 = 3×5 + 4，商 <i>q</i>=3，余数 <i>r</i>=4。</span></div>
          </div>
          <div class="concept-card" style="border-top: 3px solid {C};">
            <div class="cc-title">② 最大公因子 gcd 与互素</div>
            <div class="cc-body"><b>gcd(<i>a</i>, <i>b</i>)</b> 是能同时整除 <i>a, b</i> 的最大正整数；<b>gcd(<i>a</i>, <i>b</i>) = 1</b> 称互素。<br><span class="tiny">注：1 不是素数；互素不要求各自为素数（如 8 与 9 互素）。</span></div>
          </div>
          <div class="concept-card" style="border-top: 3px solid #DC2626;">
            <div class="cc-title">③ 模乘法逆元 <i>a</i><sup>−1</sup></div>
            <div class="cc-body">模运算下没有小数除法；若整数 <i>x</i> 满足 <b><i>a</i>·<i>x</i> ≡ 1 (mod <i>m</i>)</b>，称 <i>x</i> 为模逆元 <i>a</i><sup>−1</sup>。<b>存在充要条件：gcd(<i>a</i>,<i>m</i>) = 1</b>。</div>
          </div>
        </div>''',

        # 2.1 Euclidean gcd
        type_header("题型 2.1", "欧几里得算法求最大公因子 gcd(a, b)", C, "t2-1", [("习题 2.12(a)", "p-2-12")]),
        info_grid(
            "<ul><li>要求「使用欧几里得算法（辗转相除法）计算 gcd(<i>a</i>, <i>b</i>)」。</li><li>也是扩展欧几里得求逆元的第一阶段。</li></ul>",
            "<ul><li>递推依据：若 <i>a</i> = <i>qb</i> + <i>r</i>，则 <b>gcd(<i>a</i>, <i>b</i>) = gcd(<i>b</i>, <i>r</i>)</b>（能同时整除 <i>a, b</i> 的整数必整除 <i>r</i> = <i>a</i>−<i>qb</i>，反之亦然）。</li></ul>"
        ),
        svg_gcd_relay(),
        method_box(
            f'连续带余除法 3 步流程 {prob_ref("p-2-12", "原题 2.12(a)", show_page=False)}',
            '<ol class="step-list">'
            f'<li><b>大数在左、小数在右：</b>写 <code>大数 = 商 × 小数 + 余数</code>（计算器直接按 <code>大 ÷R 小</code> 一步出商 <i>q</i> 与余数 <i>r</i> {qref("c1")}）。</li>'
            '<li><b>顺移接力：</b>把上一行的「除数」移作下一行被除数，把上一行的「余数」移作新除数，重复带余除法。</li>'
            '<li><b>余数为 0 停止：</b><b>最后一个非零余数</b>（即最后一行的除数）就是 gcd(<i>a</i>, <i>b</i>)。</li>'
            '</ol>',
            C, sec_id="m2-1"
        ),
        calc_tip(f"用 <b>FACT</b> 验算 {qref('c3')}：原两数分别按 {k_eq} → {k_fact}，如 <code>24140 = 2²×5×17×71</code>、<code>16762 = 2×17²×29</code>，公共质因子乘积 <b>2×17 = 34</b> 即为 gcd。"),
        orig_problem(
            "2.12(a)", "欧几里得算法求最大公因子（教材 P40 起）", "p-2-12",
            "使用欧几里得算法计算 gcd(24140, 16762)。",
            f'''
            <p><b>递推依据：</b>若 <i>a</i> = <i>qb</i> + <i>r</i>，则同时整除 <i>a, b</i> 的整数必整除 <i>r</i> = <i>a</i> − <i>qb</i>，反之亦然，故 gcd(<i>a</i>, <i>b</i>) = gcd(<i>b</i>, <i>r</i>)。</p>
            <div class="eq-block">
              24140 = 1 × 16762 + 7378 <span class="eq-note">{step_badge("步骤①", C, L)}大数 24140 在左、小数 16762 在右</span><br>
              16762 = 2 × &nbsp;7378 + 2006 <span class="eq-note">{step_badge("步骤②", C, L)}顺移接力：除数 16762 移左，余数 7378 作新除数</span><br>
              &nbsp;7378 = 3 × &nbsp;2006 + 1360<br>
              &nbsp;2006 = 1 × &nbsp;1360 + &nbsp;646<br>
              &nbsp;1360 = 2 × &nbsp;&nbsp;646 + &nbsp;&nbsp;68<br>
              &nbsp;&nbsp;646 = 9 × &nbsp;&nbsp;&nbsp;68 + &nbsp;&nbsp;<b>34</b> <span class="eq-note">← 最后一个非零余数 = gcd</span><br>
              &nbsp;&nbsp;&nbsp;68 = 2 × &nbsp;&nbsp;&nbsp;34 + &nbsp;&nbsp;&nbsp;0 <span class="eq-note">{step_badge("步骤③", C, L)}余数为 0 停止</span>
            </div>
            <p><b>检验：</b>24140 = 34 × 710，16762 = 34 × 493，gcd(710, 493) = 1 ✓。</p>''',
            "<b>gcd(24140, 16762) = 34</b>",
            color=C, method_anchor="m2-1", method_page_key="t2-1", method_label="带余除法步骤 1→3",
            params_html="大数 <i>a</i> = 24140，小数 <i>b</i> = 16762"
        ),

        # 2.2 Extended Euclidean
        '<div class="page-break"></div>',
        type_header("题型 2.2", "扩展欧几里得算法求乘法逆元（3 列表格法）", C, "t2-2", [("习题 2.16(a)", "p-2-16"), "RSA/ECC/仿射共用"]),
        info_grid(
            "<ul><li>求 <i>a</i> 在模 <i>m</i> 下的乘法逆元 <i>a</i><sup>−1</sup> mod <i>m</i>，解 <i>ax</i> ≡ 1 (mod <i>m</i>)，或求<b>贝祖等式</b> <i>ms</i> + <i>at</i> = gcd(<i>m, a</i>)（即把 gcd 写成 <i>m</i> 与 <i>a</i> 的整数倍相加）。</li><li>RSA 求 <i>d</i> = <i>e</i><sup>−1</sup> mod φ(<i>n</i>)、椭圆曲线求斜率分母逆元、矩阵求 (det <i>A</i>)<sup>−1</sup> 均用此法。</li></ul>",
            "<ul><li><b>为什么用 3 列表格法：</b>传统“反向回代拆括号”正负号易错；表格法从上往下只用 1 条递推式，自带自检行，不易出错。</li><li>若需写完整贝祖等式 <i>m·s + a·t = d</i>，算出 <i>t</i> 后直接用 <b><i>s</i> = (<i>d</i> − <i>a·t</i>) ÷ <i>m</i></b> 反推另一系数。</li></ul>"
        ),
        method_box(
            f'3 列表格法 4 步流程（附贝祖系数反推） {prob_ref("p-2-16", "原题 2.16(a)", show_page=False)}',
            '<ol class="step-list">'
            '<li><b>建表填前两行：</b>画 3 列 <code>商 q | 余数 r | 系数 t</code>。第 0 行填 <code>q=—, r=模数m, t=0</code>；第 1 行填 <code>q=—, r=待求数a, t=1</code>（若 <i>a</i> ≥ <i>m</i> 先算 <i>a</i> mod <i>m</i>）。</li>'
            '<li><b>逐行递推：</b>'
            f'<br>• 直接按「上上行 <i>r</i>」<code>÷R</code>「上一行 <i>r</i>」一步得本行 <b>商 <i>q</i></b> 和 <b>余数 <i>r</i></b> {qref("c1")}；'
            f'<br>• 计算本行系数：<b><i>t</i><sub>本行</sub> = <i>t</i><sub>上上行</sub> − <i>q</i><sub>本行</sub> × <i>t</i><sub>上一行</sub></b>（可输 <code>A−C×B</code> 按 <code>CALC</code> {qref("c5-calc")} 依次填 <i>t</i><sub>上上</sub>、<i>q</i>、<i>t</i><sub>上</sub>，防负号出错）。</li>'
            '<li><b>看到 <i>r</i> = 1 停止：</b>该行 <i>t</i> 即为逆元（若 <i>r</i> 直接跳到 0 未出现 1，则不互素、无逆元）；多算一行 <i>r</i>=0 自检，必有 |<i>t</i>| = <i>m</i>。</li>'
            f'<li><b>化正、反推 <i>s</i> 与验算：</b>若 <i>t</i> &lt; 0，算 <i>t</i> + <i>m</i> 化至 0 ~ <i>m</i>−1 {qref("c2")}；验算 <b>(<i>a</i> × 答案) ÷R <i>m</i></b> 余 1。若题要线性组合 <i>ms</i>+<i>at</i>=1，算 <b><i>s</i> = (1 − <i>at</i>) ÷ <i>m</i></b>（下例 (1−1234×(−1082))÷4321 = 309）。</li>'
            '</ol>',
            C, sec_id="m2-2"
        ),
        svg_egcd_table_flow(),
        pitfall_box(f"① <b>区分「求余」与「求逆」：</b>1234 mod 4321 = 1234，而 1234<sup>−1</sup> mod 4321 = 3239。<br>② <b>小模数速算：</b>模 26 / 模小素数直接查表 {qref('t2')}{qref('ecc-inv')} 或心算（如模 11 求 3<sup>−1</sup>：3×4=12=11+1 ⇒ 4），大模数用表格法。<br>③ <b>卷面书写：</b>表格法可直接工整写在答卷上；若写正向除法 + 反向回代，表格法（正向递推）与反向回代的中间系数不同，用表格法最终 <i>t</i> 核对终值即可。"),
        orig_problem(
            "2.16(a)", "扩展欧几里得算法求乘法逆元（教材 P40 起）", "p-2-16",
            "利用扩展欧几里得算法，求 1234 在模 4321 意义下的乘法逆元，即求 <i>x</i> 使 1234<i>x</i> ≡ 1 (mod 4321)。",
            f'''
            <p>{step_badge("路线一·上方表格法 ①→④", C, L)}直接照上方表格：<b>①②</b> 第 0 行 <i>m</i>=4321、第 1 行 <i>a</i>=1234 逐行递推 → <b>③</b> 第 5 步 <i>r</i>=1 停止得 <i>t</i> = <b>−1082</b>（自检行 |<i>t</i>|=4321 ✓）→ <b>④</b> 化正 −1082+4321 = <b>3239</b>；反推 <i>s</i> = (1−1234×(−1082))÷4321 = <b>309</b>。</p>
            <p>{step_badge("路线二·教材反向回代对照", C, L)}正向除法：4321=3×1234+619；1234=1×619+615；619=1×615+4；615=153×4+3；4=1×3+1（gcd=1）。反向代入：</p>
            <div class="eq-block" style="padding:3pt 7pt; margin:2.5pt 0; line-height:1.42;">
              1 = 4 − (615 − 153×4) = 154×4 − 615 = 154(619 − 615) − 615 = 154×619 − 155×615<br>
              &nbsp;&nbsp;= 154×619 − 155(1234 − 619) = 309(4321 − 3×1234) − 155×1234 = <b>309 × 4321 − 1082 × 1234</b>
            </div>
            <p>{step_badge("步骤④ 化正与验算", C, L)}两种路线均得 (−1082)×1234 ≡ 1 (mod 4321)，化正得 <b>3239</b>；验算 1234×3239 = 925×4321 + 1 ≡ 1 ✓。</p>''',
            "<b>1234<sup>−1</sup> ≡ 3239 (mod 4321)</b>",
            color=C, method_anchor="m2-2", method_page_key="t2-2", method_label="3 列表格法 ①→④（附回代对照）",
            params_html="模数 <i>m</i> = 4321（表格第 0 行），待求数 <i>a</i> = 1234（表格第 1 行）"
        ),

        # 2.3 Linear congruence
        '<div class="page-break"></div>',
        type_header("题型 2.3", "求解一次同余方程 ax ≡ b (mod n)", C, "t2-3", [("习题 2.3", "p-2-3")]),
        info_grid(
            "<ul><li>形如 <i>ax</i> ≡ <i>b</i> (mod <i>n</i>)，要求求满足条件的整数 <i>x</i> 及<b>全部整数解</b>。</li></ul>",
            "<ul><li>模 <i>n</i> 同余的解构成剩余类：若 <i>x</i><sub>0</sub> 是特解，则 <i>x</i><sub>0</sub> + <i>nt</i>（<i>t</i> ∈ ℤ）全是解（非互素时周期缩小为 <i>n</i>/<i>d</i>）。</li></ul>"
        ),
        method_box(
            f'一次同余方程 4 步解法（含非互素 d > 1 算例） {prob_ref("p-2-3", "原题 2.3", show_page=False)}',
            '<ol class="step-list">'
            f'<li><b>约简系数：</b>先将 <i>a, b</i> 各自 mod <i>n</i> 化小 {qref("c1")}（如 5<i>x</i> ≡ 4 (mod 3) 化为 2<i>x</i> ≡ 1 (mod 3)）。</li>'
            '<li><b>判 <i>d</i> = gcd(<i>a</i>, <i>n</i>)：</b>'
            f'<br>• <b><i>d</i> = 1（互素）：</b>求 <i>a</i><sup>−1</sup> mod <i>n</i> {qref("t2")}{qref("ecc-inv")}，两边同乘得 <b><i>x</i> ≡ <i>a</i><sup>−1</sup><i>b</i> (mod <i>n</i>)</b>；'
            '<br>• <b><i>d</i> &gt; 1（非互素）：</b>若 <i>d</i> 不整除 <i>b</i> → <b>无解</b>；若 <i>d</i> 整除 <i>b</i> → <i>a, b, n</i> <b>三项同除 <i>d</i></b>，解 (<i>a</i>/<i>d</i>)<i>x</i> ≡ (<i>b</i>/<i>d</i>) (mod <i>n</i>/<i>d</i>) 得最小特解 <i>x</i><sub>0</sub> ∈ [0, <i>n</i>/<i>d</i>−1]。</li>'
            '<li><b>写全解：</b>通解周期为 <b><i>n</i>/<i>d</i></b>，写 <b><i>x</i> = <i>x</i><sub>0</sub> + (<i>n</i>/<i>d</i>)<i>t</i>, <i>t</i> ∈ ℤ</b>（模 <i>n</i> 下共 <i>d</i> 个不同解：<i>x</i><sub>0</sub> + <i>k</i>·(<i>n</i>/<i>d</i>), <i>k</i>=0,…,<i>d</i>−1）。</li>'
            f'<li><b>回代验算：</b>计算 (<i>a</i>·<i>x</i><sub>0</sub> − <i>b</i>) ÷ <i>n</i> 必须整除（正特解亦可直接按 <code>(<i>a</i>·<i>x</i><sub>0</sub>) ÷R <i>n</i></code> {qref("c1")} 核对余数等于 <i>b</i> mod <i>n</i>）。</li>'
            '</ol>'
            '<div class="worked-strip" style="background:#EFF6FF; border-color:#93C5FD; border-left-color:#1D4ED8;">'
            '<b>【非互素 <i>d</i> &gt; 1 算例】</b>解 4<i>x</i> ≡ 2 (mod 6)：① 已最简 → ② <i>d</i> = gcd(4, 6) = 2 整除 2，三项同除 2 得 2<i>x</i> ≡ 1 (mod 3)，2<sup>−1</sup>≡2 得特解 <i>x</i><sub>0</sub> = <b>2</b> → ③ 模 6 下共 2 个解 <i>x</i> ≡ <b>2, 5</b> (mod 6)，全解 <b><i>x</i> = 2 + 3<i>t</i> (<i>t</i> ∈ ℤ)</b> → ④ (4×2−2)÷6 = 1 ✓。'
            '</div>',
            C, sec_id="m2-3"
        ),
        orig_problem(
            "2.3", "求解一次同余方程（教材 P40 起）", "p-2-3",
            "分别求出满足下列条件的整数 <i>x</i>，并给出全部整数解：(a) 5<i>x</i> ≡ 4 (mod 3)；(b) 7<i>x</i> ≡ 6 (mod 5)；(c) 9<i>x</i> ≡ 8 (mod 7)。",
            '''
            <table class="compact-table" style="margin-top:2pt;">
              <thead>
                <tr>
                  <th style="width:21%;">原方程</th>
                  <th style="width:17%;">① 约简系数</th>
                  <th style="width:27%;">② 判 <i>d</i>=gcd 并乘逆元</th>
                  <th style="width:18%;">③ 写全解 (<i>t</i>∈ℤ)</th>
                  <th style="width:17%;">④ 回代验算</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><b>(a)</b> 5<i>x</i> ≡ 4 (mod 3)</td>
                  <td>2<i>x</i> ≡ 1 (mod 3)</td>
                  <td><i>d</i>=1；2×2≡1 ⇒ <i>x</i> ≡ <b>2</b></td>
                  <td><b><i>x</i> = 2 + 3<i>t</i></b></td>
                  <td>(5×2−4)÷3 = 2 ✓</td>
                </tr>
                <tr>
                  <td><b>(b)</b> 7<i>x</i> ≡ 6 (mod 5)</td>
                  <td>2<i>x</i> ≡ 1 (mod 5)</td>
                  <td><i>d</i>=1；2×3≡1 ⇒ <i>x</i> ≡ <b>3</b></td>
                  <td><b><i>x</i> = 3 + 5<i>t</i></b></td>
                  <td>(7×3−6)÷5 = 3 ✓</td>
                </tr>
                <tr>
                  <td><b>(c)</b> 9<i>x</i> ≡ 8 (mod 7)</td>
                  <td>2<i>x</i> ≡ 1 (mod 7)</td>
                  <td><i>d</i>=1；2×4≡1 ⇒ <i>x</i> ≡ <b>4</b></td>
                  <td><b><i>x</i> = 4 + 7<i>t</i></b></td>
                  <td>(9×4−8)÷7 = 4 ✓</td>
                </tr>
              </tbody>
            </table>''',
            "(a) <b><i>x</i> = 2 + 3<i>t</i></b>；(b) <b><i>x</i> = 3 + 5<i>t</i></b>；(c) <b><i>x</i> = 4 + 7<i>t</i></b>（各问 <i>t</i> ∈ ℤ 独立取值）。",
            color=C, method_anchor="m2-3", method_page_key="t2-3", method_label="一次同余 4 步法 ①→④"
        ),

        # 2.4 Proof & Group
        type_header("题型 2.4", "模运算性质证明 &amp; 剩余类群判定", C, "t2-4", [("习题 2.9", "p-2-9"), ("习题 5.2", "p-5-2")]),
        info_grid(
            "<ul><li><b>证明类（2.9）：</b>证明模加、模减、模乘满足「先取余再运算再取余 = 直接运算再取余」。</li><li><b>群判定类（5.2）：</b>判断集合（如 ℤ<sub><i>n</i></sub> 或 ℤ<sub><i>n</i></sub>∖&#123;0&#125;）在模加/模乘下是否构成群并说明理由。</li></ul>",
            "<ul><li><b>群的 4 条公理：</b>① <b>封闭性</b>（运算结果仍在集合内）；② <b>结合律</b> (<i>a</i>∘<i>b</i>)∘<i>c</i>=<i>a</i>∘(<i>b</i>∘<i>c</i>)；③ <b>单位元</b>（加法 0、乘法 1）；④ <b>逆元</b>（每个元素均有逆元）。若再满足交换律则为<b>交换群（阿贝尔群）</b>。</li></ul>"
        ),
        method_box(
            "证明步骤与群判定清单",
            f'''
            <div class="steps-2col">
              <div>
                <div class="sub-h" style="color:#1D4ED8;">【模运算性质证明步骤】 {prob_ref("p-2-9", "原题 2.9")}</div>
                <ol class="step-list">
                  <li><b>带余除法起手：</b>设存在整数 <i>q, s</i> 和唯一余数 <i>r, t</i>（0 ≤ <i>r, t</i> &lt; <i>n</i>）使 <b><i>a</i> = <i>qn</i> + <i>r</i>, <i>b</i> = <i>sn</i> + <i>t</i></b>，故 <i>a</i> mod <i>n</i> = <i>r</i>，<i>b</i> mod <i>n</i> = <i>t</i>。</li>
                  <li><b>展开提公因式 <i>n</i>：</b>代入 <i>a</i>−<i>b</i> 或 <i>ab</i>，说明 (<i>a</i>−<i>b</i>)−(<i>r</i>−<i>t</i>) 或 <i>ab</i>−<i>rt</i> 为 <i>n</i> 的整数倍。</li>
                  <li><b>收尾：</b>同余整数有相同最小非负余数，两边取 mod <i>n</i> 即证（点明外层 mod <i>n</i> 不可省）。</li>
                </ol>
              </div>
              <div>
                <div class="sub-h" style="color:#1D4ED8;">【剩余类群判定 4 条规则】 {prob_ref("p-5-2", "原题 5.2")}</div>
                <ol class="step-list">
                  <li><b>画运算表</b>（ℤ<sub>3</sub>, ℤ<sub>4</sub>, ℤ<sub>5</sub> 等小集合直接列出类似九九乘法表的运算表，又称凯莱表）。</li>
                  <li><b>模 <i>n</i> 加法：</b>(ℤ<sub><i>n</i></sub>, +) 恒构成<b>交换群</b>（单位元 0；<i>a</i> 的逆元为 (<i>n</i>−<i>a</i>) mod <i>n</i>）。</li>
                  <li><b>含 0 的模 <i>n</i> 乘法：</b>因 0·<i>x</i> ≡ 0 ≠ 1，<b>0 无乘法逆元</b>，直接判<b>不构成群</b>。</li>
                  <li><b>去掉 0 后（ℤ<sub><i>n</i></sub> ∖ &#123;0&#125;）：</b><b>仅 <i>n</i> 为素数</b>时构成乘法群；若 <i>n</i> 为合数（如去掉 0 的 &#123;1,2,3&#125; 模 4），写两理由：① <b>不封闭</b>（两非零数相乘取模变 0，称零因子，如 2×2≡0 {math_sym("∉")} 集合）；② <b>不互素元无逆元</b>（2 无逆元）。而 <b>ℤ<sub><i>n</i></sub><sup>*</sup></b>（与 <i>n</i> 互素集合）对任意 <i>n</i>≥2 恒为乘法交换群。</li>
                </ol>
              </div>
            </div>''',
            C, sec_id="m2-4"
        ),
        orig_problem(
            "2.9", "证明模运算的减法与乘法性质（教材 P40 起）", "p-2-9",
            "设 <i>a, b</i> 是整数，<i>n</i> 是正整数。证明：(a) [(<i>a</i> mod <i>n</i>) − (<i>b</i> mod <i>n</i>)] mod <i>n</i> = (<i>a</i> − <i>b</i>) mod <i>n</i>；(b) [(<i>a</i> mod <i>n</i>)(<i>b</i> mod <i>n</i>)] mod <i>n</i> = (<i>ab</i>) mod <i>n</i>。",
            f'''
            <p>{step_badge("步骤① 带余除法起手", C, L)}存在整数 <i>q, s</i> 和唯一余数 <i>r, t</i>（0 ≤ <i>r, t</i> &lt; <i>n</i>），使 <i>a</i> = <i>qn</i> + <i>r</i>，<i>b</i> = <i>sn</i> + <i>t</i>。因此 <i>a</i> mod <i>n</i> = <i>r</i>，<i>b</i> mod <i>n</i> = <i>t</i>（对负整数 <i>a, b</i> 亦成立）。</p>
            <p><b>(a) 证减法：</b>{step_badge("步骤② 展开提 n", C, L)}两式相减得 <i>a</i> − <i>b</i> = (<i>q</i> − <i>s</i>)<i>n</i> + (<i>r</i> − <i>t</i>)，故 (<i>a</i> − <i>b</i>) − (<i>r</i> − <i>t</i>) 是 <i>n</i> 的整数倍，即 <i>a</i> − <i>b</i> ≡ <i>r</i> − <i>t</i> (mod <i>n</i>)。{step_badge("步骤③ 收尾", C, L)}同余两整数有相同最小非负余数，故 (<i>a</i> − <i>b</i>) mod <i>n</i> = (<i>r</i> − <i>t</i>) mod <i>n</i> = [(<i>a</i> mod <i>n</i>) − (<i>b</i> mod <i>n</i>)] mod <i>n</i>（外层取余不可省，因 <i>r</i>−<i>t</i> 可能为负）。</p>
            <p><b>(b) 证乘法：</b>{step_badge("步骤② 展开提 n", C, L)}两式相乘得 <i>ab</i> = (<i>qn</i> + <i>r</i>)(<i>sn</i> + <i>t</i>) = <i>n</i>(<i>qsn</i> + <i>qt</i> + <i>sr</i>) + <i>rt</i>，故 <i>ab</i> − <i>rt</i> 是 <i>n</i> 的整数倍，即 <i>ab</i> ≡ <i>rt</i> (mod <i>n</i>)。{step_badge("步骤③ 收尾", C, L)}两边取最小非负余数即得 (<i>ab</i>) mod <i>n</i> = (<i>rt</i>) mod <i>n</i> = [(<i>a</i> mod <i>n</i>)(<i>b</i> mod <i>n</i>)] mod <i>n</i>（因 <i>rt</i> 可能 ≥ <i>n</i>，外层取余不可省）。</p>''',
            "减法与乘法两个模运算恒等式均成立（共同依据：增减 <i>n</i> 的整数倍不改变模 <i>n</i> 余数）。",
            color=C, method_anchor="m2-4", method_page_key="t2-4", method_label="模运算证明步骤 1→3"
        ),
        orig_problem(
            "5.2", "模 3 剩余类是否构成群（教材 P97）", "p-5-2",
            "模 3 剩余类集合 ℤ<sub>3</sub> = &#123;0, 1, 2&#125; 在下列运算下是否构成群？说明理由。(a) 模 3 加法；(b) 模 3 乘法。",
            f'''
            <div class="two-col-tight">
              <div style="flex:1.15;">
                <p style="margin:0 0 3px 0;"><b>(a) 模 3 加法（构成交换群）</b> {step_badge("规则①画表 + ②模n加法", C, L)}</p>
                <table class="mini-op-tbl">
                  <tr><th>+ mod 3</th><th>0</th><th>1</th><th>2</th></tr>
                  <tr><th>0</th><td>0</td><td>1</td><td>2</td></tr>
                  <tr><th>1</th><td>1</td><td>2</td><td>0</td></tr>
                  <tr><th>2</th><td>2</td><td>0</td><td>1</td></tr>
                </table>
                <p style="margin:3px 0 0 0;">逐查群 4 公理：① <b>封闭性</b>：结果均在 &#123;0,1,2&#125; 内；② <b>结合律</b>：由整数加法继承；③ <b>单位元</b>：0（<i>a</i>+0 ≡ <i>a</i>）；④ <b>加法逆元</b>：0→0, 1→2（−1 mod 3）, 2→1（−2 mod 3）；且满足交换律，故 (ℤ<sub>3</sub>, +) 是<b>交换群</b>。</p>
              </div>
              <div style="flex:1;">
                <p style="margin:0 0 3px 0;"><b>(b) 模 3 乘法（不构成群）</b> {step_badge("规则①画表 + ③含0乘法", C, L)}</p>
                <table class="mini-op-tbl">
                  <tr><th>× mod 3</th><th>0</th><th>1</th><th>2</th></tr>
                  <tr><th>0</th><td>0</td><td>0</td><td>0</td></tr>
                  <tr><th>1</th><td>0</td><td>1</td><td>2</td></tr>
                  <tr><th>2</th><td>0</td><td>2</td><td>1</td></tr>
                </table>
                <p style="margin:3px 0 0 0;">乘法单位元为 1，但对任意 <i>x</i> ∈ ℤ<sub>3</sub> 均有 <b>0·<i>x</i> ≡ 0 ≠ 1 (mod 3)</b>，即元素 <b>0 无乘法逆元</b>，不满足群定义（非零子集 ℤ<sub>3</sub><sup>*</sup> = &#123;1, 2&#125; 在模 3 乘法下构成交换群）。</p>
              </div>
            </div>''',
            "(a) <b>构成交换群</b>；(b) <b>不构成群</b>，因为元素 0 无乘法逆元。",
            color=C, method_anchor="m2-4", method_page_key="t2-4", method_label="群判定规则 1→3 + 4 条公理"
        ),
        method_box(
            "拓展题型：中国剩余定理（CRT）求解同余方程组",
            f'''
            <p style="margin:0 0 3px 0;"><b>适用：</b>联立方程 <i>x</i> ≡ <i>a</i><sub>1</sub> (mod <i>m</i><sub>1</sub>), <i>x</i> ≡ <i>a</i><sub>2</sub> (mod <i>m</i><sub>2</sub>), …, <i>x</i> ≡ <i>a<sub>k</sub></i> (mod <i>m<sub>k</sub></i>)（模数 <i>m<sub>i</sub></i> 两两互素）。</p>
            <ol class="step-list">
              <li><b>算总模数与各分模积：</b><i>M</i> = <i>m</i><sub>1</sub><i>m</i><sub>2</sub>…<i>m<sub>k</sub></i>；对每一项算 <b><i>M<sub>i</sub></i> = <i>M</i> / <i>m<sub>i</sub></i></b>。</li>
              <li><b>逐项求模逆元：</b>求 <b><i>y<sub>i</sub></i> ≡ <i>M<sub>i</sub></i><sup>−1</sup> (mod <i>m<sub>i</sub></i>)</b>（先算 <i>M<sub>i</sub></i> mod <i>m<sub>i</sub></i> 化小，再查表或用 {sec_ref("t2-2", "3列表格法", after="）。")}</li>
              <li><b>合并并取模：</b><b><i>x</i><sub>0</sub> ≡ (<i>a</i><sub>1</sub><i>M</i><sub>1</sub><i>y</i><sub>1</sub> + <i>a</i><sub>2</sub><i>M</i><sub>2</sub><i>y</i><sub>2</sub> + … + <i>a<sub>k</sub>M<sub>k</sub>y<sub>k</sub></i>) mod <i>M</i></b>，全部整数解 <b><i>x</i> = <i>x</i><sub>0</sub> + <i>Mt</i> (<i>t</i> ∈ ℤ)</b>。</li>
            </ol>
            <p style="margin:3px 0 0 0; background:#EFF6FF; padding:3pt 6pt; border-radius:4pt;">
              <b>算例：</b>解 <i>x</i> ≡ 2 (mod 3), <i>x</i> ≡ 3 (mod 5), <i>x</i> ≡ 2 (mod 7)。<br>
              <i>M</i> = 3×5×7 = <b>105</b>；<i>M</i><sub>1</sub>=35, <i>M</i><sub>2</sub>=21, <i>M</i><sub>3</sub>=15。化简求逆：35≡2 (mod 3) ⇒ <i>y</i><sub>1</sub>=<b>2</b>；21≡1 (mod 5) ⇒ <i>y</i><sub>2</sub>=<b>1</b>；15≡1 (mod 7) ⇒ <i>y</i><sub>3</sub>=<b>1</b>。<br>
              合并：<i>x</i><sub>0</sub> ≡ 2×35×2 + 3×21×1 + 2×15×1 = 140 + 63 + 30 = 233 ≡ <b>23</b> (mod 105) {qref("c1", after="。")}验算：23 mod 3=2，mod 5=3，mod 7=2 ✓。
            </p>''',
            C, sec_id="sec-crt"
        ),
        method_box(
            "拓展速查：群 → 交换群 → 环 → 域 递进判定表（防概念辨析丢分）",
            '''
            <table class="compact-table" style="margin:0;">
              <thead>
                <tr>
                  <th style="width:18%;">代数结构</th>
                  <th style="width:14%;">运算数</th>
                  <th style="width:42%;">在上级基础上新增的核心条件</th>
                  <th style="width:26%;">典型模运算例 / 反例</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><b>群 (<i>G</i>, ∘)</b></td>
                  <td class="c">1 种</td>
                  <td>封闭性 + 结合律 + 单位元 + 每个元素均有逆元（4 公理）</td>
                  <td>(ℤ<sub><i>n</i></sub>, +) 是群；(ℤ<sub><i>n</i></sub>, ×) 含 0 非群</td>
                </tr>
                <tr>
                  <td><b>交换群（阿贝尔群）</b></td>
                  <td class="c">1 种</td>
                  <td>群 + <b>交换律</b>（<i>a</i>∘<i>b</i> = <i>b</i>∘<i>a</i>）</td>
                  <td>(ℤ<sub><i>n</i></sub>, +)、(ℤ<sub><i>n</i></sub><sup>*</sup>, ×) 恒为交换群</td>
                </tr>
                <tr>
                  <td><b>环 (<i>R</i>, +, ×)</b></td>
                  <td class="c">2 种</td>
                  <td>(<i>R</i>, +) 是交换群 + 乘法封闭/结合 + 乘法对加法分配律</td>
                  <td>(ℤ<sub><i>n</i></sub>, +, ×) 对任意 <i>n</i>≥2 都是交换环</td>
                </tr>
                <tr>
                  <td><b>域 / 有限域 GF(<i>p</i>)</b></td>
                  <td class="c">2 种</td>
                  <td>交换环 + 乘法单位元 1 + <b>所有非零元均有乘法逆元</b>（无零因子）</td>
                  <td>ℤ<sub><i>p</i></sub>（<b><i>p</i> 为素数</b>）是域；ℤ<sub>4</sub>, ℤ<sub>6</sub> 非域</td>
                </tr>
              </tbody>
            </table>''',
            C
        ),
        '</section>',
    ]
    return "\n".join(parts)


def build_module_03() -> str:
    C = "#6D28D9"
    L = "#F5F3FF"
    k_eq = kbd("=")
    k_fact = kbd("SHIFT", "°'″")
    k_m3 = kstep("MENU", "3")
    k_log = kbd("log")
    k_m1 = kstep("MENU", "1")

    p227_sol = f'''
    <p>{step_badge("卡②·拆质因子", C, L)}用计算器 FACT {qref("c3")} 分解：231 = 3 × 77 = <b>3 × 7 × 11</b>（三个互异素数）。</p>
    <p>{step_badge("卡②·套 φ 公式", C, L)}由积性性质与 φ(<i>p</i>)=<i>p</i>−1 得：φ(231) = φ(3)φ(7)φ(11) = (3 − 1)(7 − 1)(11 − 1) = 2 × 6 × 10 = <b>120</b>。<br>
    通式验算：φ(231) = 231 × (1 − {frac("1","3")})(1 − {frac("1","7")})(1 − {frac("1","11")}) = 120 ✓。</p>'''

    rsa92c_tbl = '''
    <table class="mini-egcd">
      <tr><th>项</th><th>初始0</th><th>初始1</th><th>第1步 (60÷17)</th><th>第2步 (17÷9)</th><th>第3步 (9÷8)</th><th>自检 (8÷1)</th></tr>
      <tr><th>商 <i>q</i></th><td>—</td><td>—</td><td>3</td><td>1</td><td>1</td><td>8</td></tr>
      <tr><th>余数 <i>r</i></th><td>60</td><td>17</td><td>9</td><td>8</td><td class="hi-cell">1 (停)</td><td>0</td></tr>
      <tr><th>系数 <i>t</i></th><td>0</td><td>1</td><td>−3</td><td>4</td><td class="hi-cell">−7</td><td>60 = φ ✓</td></tr>
    </table>'''

    parts = [
        '<section class="page-section page-m3">',
        module_banner(
            "03", "RSA 算法", "RSA Public-Key Cryptosystem", C, L,
            "欧拉函数与费马/欧拉降幂、反复平方快速模幂、RSA 标准加解密、小模数破译与数字签名 | 原题：2.27(c)、2.20、9.2(a)(c)、9.3",
            "sec-m3"
        ),
        f'''
        <div class="three-col-strip">
          <div class="concept-card" style="border-top: 3px solid {C};">
            <div class="cc-title">① RSA 参数与选值规则</div>
            <div class="cc-body">选不同素数 <i>p, q</i> → <i>n</i>=<i>pq</i>，φ(<i>n</i>)=(<i>p</i>−1)(<i>q</i>−1)。公钥 <i>e</i> 须满足 1&lt;<i>e</i>&lt;φ(<i>n</i>) 且 gcd(<i>e</i>,φ)=1（自选时优先试 3,5,7,17）；私钥 <i>d</i>≡<i>e</i><sup>−1</sup> mod φ(<i>n</i>)；明文须 0 ≤ <i>M</i> &lt; <i>n</i>。</div>
          </div>
          <div class="concept-card" id="m3-phi" style="border-top: 3px solid {C};">
            <div class="cc-title">② 欧拉函数 φ(<i>n</i>) 公式 {prob_ref("p-2-27", "2.27(c)", show_page=False)}</div>
            <div class="cc-body"><b>φ(<i>n</i>) = <i>n</i>·∏(1 − 1/<i>p<sub>i</sub></i>)</b>（∏ 为连乘，<i>p<sub>i</sub></i> <b>只取互异质因子</b>，用 {qref("c3")}{qref("t3", after="）。")}<br>• 素数 φ(<i>p</i>)=<i>p</i>−1；素数幂 φ(<i>p<sup>k</sup></i>)=<i>p<sup>k</sup></i>−<i>p</i><sup><i>k</i>−1</sup><br>• 例：12=2²×3 ⇒ 12×(1−1/2)×(1−1/3)=<b>4</b>（勿乘两次 1−1/2）。</div>
          </div>
          <div class="concept-card" id="m3-fermat" style="border-top: 3px solid #15803D;">
            <div class="cc-title">③ 费马小定理降幂 {prob_ref("p-2-20", "2.20", show_page=False)}</div>
            <div class="cc-body"><b><i>p</i> 为素数且 gcd(<i>a</i>, <i>p</i>) = 1</b> 时，<b><i>a</i><sup><i>p</i>−1</sup> ≡ 1 (mod <i>p</i>)</b>，指数对 (<i>p</i>−1) 取余 {qref("t3", after="。")}<br>• <b>预处理：</b><i>a</i> ≥ <i>p</i> 先算 <i>a</i> mod <i>p</i>；若 <i>p</i> 整除 <i>a</i> 结果直接为 <b>0</b>。<br>• 合数模改用 {sec_ref("sec-euler-ext", "欧拉定理降幂", after="。")}</div>
          </div>
        </div>''',

        # 3.1 Euler, Fermat, Fast ModExp (ordered top-to-bottom: Concept Cards ②③ -> Problems 2.27/2.20 -> Shared Fast ModExp Tool)
        type_header("题型 3.1", "RSA 前置计算：欧拉函数 φ(n)、费马降幂与反复平方快速模幂", C, "t3-1", [("习题 2.27(c)", "p-2-27"), ("习题 2.20", "p-2-20")]),
        orig_problem(
            "2.27(c)", "计算欧拉函数（教材 P40 起）", "p-2-27",
            "利用欧拉函数的性质，计算 φ(231)。",
            p227_sol,
            "<b>φ(231) = 120</b>",
            color=C, method_anchor="m3-phi", method_page_key="t3-1", method_label="上方卡② 欧拉函数公式"
        ),
        orig_problem(
            "2.20", "利用费马定理求模幂（教材 P40 起）", "p-2-20",
            "利用费马定理计算：3<sup>201</sup> mod 11。",
            f'''
            <p>{step_badge("卡③·检素数与互素", "#15803D", "#F0FDF4")}模数 <i>p</i> = 11 为素数，且 gcd(3, 11) = 1，满足费马小定理：<b>3<sup>10</sup> ≡ 1 (mod 11)</b>。</p>
            <p>{step_badge("卡③·指数对 p−1 取余", "#15803D", "#F0FDF4")}201 = 20 × 10 + 1（余 1），故 3<sup>201</sup> = (3<sup>10</sup>)<sup>20</sup> · 3 ≡ 1<sup>20</sup> · 3 ≡ <b>3</b> (mod 11)。</p>''',
            "<b>3<sup>201</sup> mod 11 = 3</b>",
            color=C, method_anchor="m3-fermat", method_page_key="t3-1", method_label="上方卡③ 费马小定理降幂",
            params_html="底数 <i>a</i> = 3，指数 <i>k</i> = 201，素数模 <i>p</i> = 11（<i>p</i> − 1 = 10）"
        ),
        f'<div id="sec-modexp">{svg_fast_modexp()}</div>',
        calc_tip(f"算 φ(<i>n</i>)：输入 <i>n</i> → {k_eq} → {k_fact} (<b>FACT</b>) 拆质因数 {qref('c3')}。大指数模幂：用 {k_m3} → 输指数 {k_eq} → {k_log} (<b>BIN</b>) 拆 2 的幂次和 {qref('c4')}，逐次平方后用 <code>÷R <i>n</i></code> 取余 {qref('t4')}{qref('c1')}（手输余数勿按 <code>Ans</code>，完后 {k_m1} 切回）。"),

        # 3.2 RSA Standard
        '<div class="page-break"></div>',
        type_header("题型 3.2", "RSA 密钥生成与标准加解密", C, "t3-2", [("习题 9.2(a)(c)", "p-9-2")]),
        info_grid(
            "<ul>"
            "<li>给出两个素数 <i>p, q</i>、公钥指数 <i>e</i> 和明文 <i>M</i>，求公钥/私钥并完成加密与解密。</li>"
            "<li>若题目不给 <i>e</i> 要求自选，取满足 1 &lt; <i>e</i> &lt; φ(<i>n</i>) 且 gcd(<i>e</i>, φ)=1 的小奇数（如 3, 5, 7, 17）。</li>"
            "</ul>",
            "<ul>"
            f"<li><b>公钥 (<i>e, n</i>)</b>，<b>私钥 (<i>d, n</i>)</b>（确认 <i>p, q</i> 为素数 {qref('t3', after='）。')}</li>"
            f"<li>核心操作：① 模 φ(<i>n</i>) 用 {sec_ref('t2-2', '3列表格法')} 求逆得 <i>d</i>；② 模 <i>n</i> 用 {sec_ref('sec-modexp', '反复平方法')} 求幂 {qref('c4')}{qref('c1', after='。')}</li>"
            "</ul>"
        ),
        f'<div id="m3-rsa">{svg_rsa_flow()}</div>',
        pitfall_box("① <b>核心易错点：</b>求私钥 <i>d</i> 满足 <i>ed</i> ≡ 1 (<b>mod φ(<i>n</i>)</b>)，不要模成 <i>n</i>；加密 <i>M<sup>e</sup></i> 与解密 <i>C<sup>d</sup></i> 模的才是 <b><i>n</i></b>。<br>② <b>验算步骤：</b>算完 <i>d</i> 检验 (<i>e×d</i>) mod φ(<i>n</i>) = 1；解密完检查是否严格恢复原明文 <i>M</i>（破译题将 <i>M</i> 代回 <i>M<sup>e</sup></i> mod <i>n</i> 验回 <i>C</i>）。<br>③ <b>边界情况：</b>即使 gcd(<i>M, n</i>) ≠ 1（如 9.3 中 <i>M</i>=5, <i>n</i>=35），RSA 照常加解密。"),
        orig_problem(
            "9.2(a)、(c)", "RSA 加密与解密（教材 P198）", "p-9-2",
            "对下列参数，分别求出 RSA 公钥、私钥，并完成明文 <i>M</i> 的加密和对应密文的解密：<br>(a) <i>p</i> = 3, <i>q</i> = 11, <i>e</i> = 7, <i>M</i> = 5；&nbsp;&nbsp;(c) <i>p</i> = 7, <i>q</i> = 11, <i>e</i> = 17, <i>M</i> = 8。",
            f'''
            <p><b>【小题 (a)】<i>p</i> = 3, <i>q</i> = 11, <i>e</i> = 7, <i>M</i> = 5</b></p>
            <p>{step_badge("图①② 算 n 与 φ(n)", C, L)}<i>n</i> = 3 × 11 = <b>33</b>，φ(<i>n</i>) = (3−1)(11−1) = <b>20</b>；gcd(7, 20) = 1 有效。</p>
            <p>{step_badge("图③ 求 d (mod φ)", "#1D4ED8", "#EFF6FF")}7<i>d</i> ≡ 1 (mod 20)：因 3×7 − 20 = 1，得 <b><i>d</i> = 3</b>。公钥 (7, 33)，私钥 (3, 33)。</p>
            <p>{step_badge("图④ 加密 (mod n)", "#15803D", "#F0FDF4")}<i>C</i> = 5<sup>7</sup> mod 33（拆为 2 的幂和 7=4+2+1）：5<sup>2</sup>=25；5<sup>4</sup>≡25<sup>2</sup>=625=18×33+31≡31 ⇒ <i>C</i> ≡ 31×25×5 = 775×5 ≡ 16×5 = 80 = 2×33+14 ≡ <b>14</b> (mod 33)。</p>
            <p>{step_badge("图⑤ 解密 (mod n)", C, L)}<i>M</i> = 14<sup>3</sup> mod 33（3=2+1）：14<sup>2</sup>=196=5×33+31≡31；14<sup>3</sup> ≡ 31×14 = 434 = 13×33+5 ≡ <b>5</b> (mod 33) ✓。</p>
            <hr class="sol-div">
            <p><b>【小题 (c)】<i>p</i> = 7, <i>q</i> = 11, <i>e</i> = 17, <i>M</i> = 8</b></p>
            <p>{step_badge("图①② 算 n 与 φ(n)", C, L)}<i>n</i> = 7 × 11 = <b>77</b>，φ(<i>n</i>) = (7−1)(11−1) = <b>60</b>；gcd(17, 60) = 1 有效。</p>
            <p>{step_badge("图③ 求 d (mod φ)", "#1D4ED8", "#EFF6FF")}3 列表格法解 17<i>d</i> ≡ 1 (mod 60)（横向紧缩版，从左向右递推 <i>t</i><sub>本</sub>=<i>t</i><sub>左左</sub>−<i>q</i>·<i>t</i><sub>左</sub>，同 {sec_ref("t2-2", "3列表格法", after="）：")}{rsa92c_tbl}
            化正得 <i>d</i> = −7 + 60 = <b>53</b>（检：17×53 = 901 = 15×60 + 1 ✓）。公钥 (17, 77)，私钥 (53, 77)。</p>
            <p>{step_badge("图④ 加密 (mod n)", "#15803D", "#F0FDF4")}<i>C</i> = 8<sup>17</sup> mod 77（拆 2 的幂和 17=16+1，步步平方取模 {sec_ref("sec-modexp", "反复平方法")}）：<br>
            8<sup>2</sup>=64；8<sup>4</sup>≡64<sup>2</sup>=4096=53×77+15≡15；8<sup>8</sup>≡15<sup>2</sup>=225=2×77+71≡71；8<sup>16</sup>≡71<sup>2</sup>=5041=65×77+36≡36 ⇒ <i>C</i> ≡ 36×8 = 288 = 3×77+57 ≡ <b>57</b> (mod 77)。</p>
            <p>{step_badge("图⑤ 解密 (mod n)", C, L)}<i>M</i> = 57<sup>53</sup> mod 77（拆 2 的幂和 53=32+16+4+1 {qref("c4")}，每步平方立即 mod 77 {qref("c1")}）：<br>
            57<sup>2</sup>=3249=42×77+15≡15；57<sup>4</sup>≡15<sup>2</sup>=225≡71；57<sup>8</sup>≡71<sup>2</sup>=5041≡36；57<sup>16</sup>≡36<sup>2</sup>=1296=16×77+64≡64；57<sup>32</sup>≡64<sup>2</sup>=4096≡15。<br>
            两两相乘取模：15×64=960=12×77+36≡36；36×71=2556=33×77+15≡15；15×57=855=11×77+8 ≡ <b>8</b> (mod 77) ✓。</p>''',
            "(a) 公钥 <b>(7, 33)</b>、私钥 <b>(3, 33)</b>、密文 <b><i>C</i> = 14</b>、解密 <b><i>M</i> = 5</b>；<br>(c) 公钥 <b>(17, 77)</b>、私钥 <b>(53, 77)</b>、密文 <b><i>C</i> = 57</b>、解密 <b><i>M</i> = 8</b>。",
            break_avoid=False, color=C, method_anchor="m3-rsa", method_page_key="t3-2", method_label="RSA 流程图【题型A】①→⑤"
        ),

        # 3.3 RSA Factorization Attack & Extensions
        '<div class="page-break"></div>',
        type_header("题型 3.3", "RSA 小模数分解破译（已知公钥与密文求明文）", C, "t3-3", [("习题 9.3", "p-9-3")]),
        info_grid(
            "<ul><li>只给出截获密文 <i>C</i> 与接收方公钥 (<i>e, n</i>)（不给 <i>p, q</i> 和私钥 <i>d</i>），要求求原明文 <i>M</i>。</li></ul>",
            f"<ul><li>路线：走 {sec_ref('t3-2', 'RSA 流程图')}<b>【题型 B】</b>——先用 <b>FACT</b> {qref('c3')} 或素数表 {qref('t3')} 分解 <i>n</i>=<i>pq</i>，随后 ①→②→③→⑤ 与题型 3.2 完全一致。</li></ul>"
        ),
        orig_problem(
            "9.3", "由 RSA 密文求明文 / 小模数分解破译（教材 P198）", "p-9-3",
            "在 RSA 公钥系统中，已知截获的密文 <i>C</i> = 10，接收方的公钥参数为 <i>e</i> = 5, <i>n</i> = 35。求明文 <i>M</i>。",
            f'''
            <p>{step_badge("图① 题型B·分解 n", "#B91C1C", "#FEF2F2")}用计算器 FACT {qref("c3")} 或素数试除 {qref("t3")}：<i>n</i> = 35 = <b>5 × 7</b>（得 <i>p</i>=5, <i>q</i>=7）。</p>
            <p>{step_badge("图② 求 φ(n)", C, L)}φ(<i>n</i>) = (5 − 1)(7 − 1) = 4 × 6 = <b>24</b>。</p>
            <p>{step_badge("图③ 求私钥 d (mod φ)", "#1D4ED8", "#EFF6FF")}解 5<i>d</i> ≡ 1 (mod 24)：因 5 × 5 = 25 = 24 + 1，得 <b><i>d</i> = 5</b>。</p>
            <p>{step_badge("图⑤ 解密 M = Cᵈ mod n", C, L)}拆 2 的幂和 5=4+1：10<sup>2</sup>=100=2×35+30≡30；10<sup>4</sup>≡30<sup>2</sup>=900=25×35+25≡25；10<sup>5</sup>≡25×10=250=7×35+5≡<b>5</b> (mod 35)。</p>
            <p>{step_badge("图④ 加密回验 C", "#15803D", "#F0FDF4")}5<sup>5</sup> = 3125 = 89×35 + 10 ≡ <b>10</b> (mod 35)，与截获密文 <i>C</i>=10 一致 ✓。</p>''',
            "<b><i>M</i> = 5</b>（私钥指数 <i>d</i> = 5）",
            color=C, method_anchor="m3-rsa", method_page_key="t3-2", method_label="RSA 流程图【题型B】①→③→⑤",
            params_html="截获密文 <i>C</i> = 10，公钥 <i>e</i> = 5，模数 <i>n</i> = 35（未知 <i>p, q, d</i>）"
        ),
        '<div id="sec-euler-ext"><span class="page-marker">@@ANCHOR:sec-euler-ext@@</span></div>',
        method_box(
            "拓展计算：欧拉定理降幂 · RSA 数字签名 · 字母明文分块",
            '<ul class="bullet-tight">'
            '<li><b>① 欧拉定理降幂（模数 <i>n</i> 为合数）：</b>只要 gcd(<i>a, n</i>) = 1，就有 <b><i>a</i><sup>φ(<i>n</i>)</sup> ≡ 1 (mod <i>n</i>)</b>（底数 ≥ <i>n</i> 先取模化小）。'
            '<br><b>算例：</b>求 7<sup>100</sup> mod 15：gcd(7,15)=1，φ(15) = (3−1)(5−1) = 8，指数 100 mod 8 = 4 ⇒ 7<sup>100</sup> ≡ 7<sup>4</sup> = (7<sup>2</sup>)<sup>2</sup> = 49<sup>2</sup> ≡ 4<sup>2</sup> = 16 ≡ <b>1</b> (mod 15)。</li>'
            '<li><b>② RSA 数字签名与验签（公式与加解密对称）：</b>发送方 A 用<b>自己私钥 <i>d<sub>A</sub></i></b> 签名 <b><i>S</i> = <i>M</i><sup><i>d<sub>A</sub></i></sup> mod <i>n<sub>A</sub></i></b>；验签用 <b>A 的公钥 <i>e<sub>A</sub></i></b> 算 <b><i>M</i>′ = <i>S</i><sup><i>e<sub>A</sub></i></sup> mod <i>n<sub>A</sub></i></b>，检查 <i>M</i>′ = <i>M</i>。'
            '<br><b>算例（沿用 9.2(a)：<i>n</i>=33, <i>e</i>=7, <i>d</i>=3, <i>M</i>=5）：</b>签名 <i>S</i> = 5<sup>3</sup> mod 33 = 125 mod 33 = <b>26</b>；验签 26<sup>7</sup> mod 33（26<sup>2</sup>=676≡16，26<sup>4</sup>≡16<sup>2</sup>=256≡25，26<sup>7</sup>≡25×16×26=10400≡<b>5</b>）✓。</li>'
            '<li><b>③ 双层保密 + 认证计算顺序（记号 <i>PR</i>=私钥 Private，<i>PU</i>=公钥 Public）：</b>发送方 A 先用<b>自己私钥 <i>PR<sub>A</sub></i></b> 签名，再用<b>接收方公钥 <i>PU<sub>B</sub></i></b> 加密：<i>C</i> = <i>E</i>(<i>PU<sub>B</sub></i>, <i>E</i>(<i>PR<sub>A</sub></i>, <i>M</i>))；接收方 B 先用<b>自己私钥 <i>PR<sub>B</sub></i></b> 解密，再用 <b>A 的公钥 <i>PU<sub>A</sub></i></b> 验签。</li>'
            f'<li><b>④ 字母/字符串明文分块：</b>若题目给英文单词，按题干编码（通常 <i>A</i>=0~<i>Z</i>=25 {qref("t1")}）转为数字后逐字母或两位拼块（如 <code>HI</code> → 07, 08 或 0708）加密，须保证每块满足 <b>0 ≤ <i>M</i> &lt; <i>n</i></b>。</li>'
            '</ul>',
            C
        ),
        svg_rsa_modes(),
        '</section>',
    ]
    return "\n".join(parts)
