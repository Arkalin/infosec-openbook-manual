"""Shared HTML/math/UI helpers for the exam manual."""

QUICK_REFS = {
    # key: (target_id, page_anchor_key, kind, default_label)
    "t1":      ("ref-t1",      "sec-tools",   "tbl",  "表1 字母表"),
    "t1-freq": ("ref-t1",      "sec-tools",   "tbl",  "表1 字母频率"),
    "t2":      ("ref-t2",      "sec-tools",   "tbl",  "表2 模26逆元"),
    "t3":      ("ref-t3",      "sec-tools",   "tbl",  "表3 素数表"),
    "t4":      ("ref-t4",      "sec-tools",   "tbl",  "表4 平方表"),
    "t5":      ("ref-t5",      "sec-tools",   "tbl",  "表5 符号对照"),
    "c1":      ("ref-c1",      "sec-calc",    "calc", "操作① ÷R求商余"),
    "c2":      ("ref-c2",      "sec-calc",    "calc", "操作② 负数化正"),
    "c3":      ("ref-c3",      "sec-calc",    "calc", "操作③ FACT"),
    "c4":      ("ref-c4",      "sec-calc",    "calc", "操作④ BIN"),
    "c5":      ("ref-c5",      "sec-calc",    "calc", "操作⑤ CALC/累乘"),
    "c5-calc": ("ref-c5",      "sec-calc",    "calc", "操作⑤ CALC"),
    "c5-iter": ("ref-c5",      "sec-calc",    "calc", "操作⑤ 累乘取模"),
    "c6":      ("ref-c6",      "sec-calc",    "calc", "操作⑥ MENU4矩阵"),
    "c7":      ("ref-c7",      "sec-calc",    "calc", "操作⑦ MENU7表格"),
    "ecc-inv": ("ref-t6",      "sec-tools",   "tbl",  "表6 小素数逆元"),
}


def nw(html: str) -> str:
    """Wrap short inline code or badge+punctuation to prevent awkward orphan line breaks."""
    return f'<span class="nw">{html}</span>'


def math_sym(sym: str) -> str:
    """Render mathematical relation symbols cleanly with STIX Two Math (prevents PingFang glyph glitches like ∉)."""
    return f'<span class="math-sym">{sym}</span>'


def qref(key: str, label: str = None, after: str = "") -> str:
    """Render a compact clickable inline badge pointing from main text to a quick-ref item."""
    anchor, page_key, kind, default_label = QUICK_REFS[key]
    text = label or default_label
    link = f'<a class="qref qref-{kind}" href="#{anchor}">↗ P{{{{P:{page_key}}}}}·{text}</a>'
    return f'<span class="nw">{link}{after}</span>' if after else link


def sec_ref(sec_id: str, label: str, after: str = "") -> str:
    """Render a compact clickable inline badge pointing to another main-text section."""
    link = f'<a class="qref qref-sec" href="#{sec_id}">↗ P{{{{P:{sec_id}}}}}·{label}</a>'
    return f'<span class="nw">{link}{after}</span>' if after else link


def prob_ref(prob_id: str, label: str, show_page: bool = True) -> str:
    """Render a compact forward badge from a method block to its corresponding original problem."""
    pg = f"·P{{{{P:{prob_id}}}}}" if show_page else ""
    return f'<a class="pref" href="#{prob_id}">↘ {label}{pg}</a>'


def step_badge(label: str, color: str, light: str = None) -> str:
    """Render an inline step-correspondence pill inside a worked solution."""
    bg = light or "#F8FAFC"
    return f'<span class="sbadge" style="color:{color}; border-color:{color}; background:{bg};">{label}</span>'


def method_link_badge(anchor_id: str, page_key: str, label: str, color: str) -> str:
    """Render a clickable header pill in an original problem pointing back to its solving method."""
    return (
        f'<a class="mref" href="#{anchor_id}" '
        f'style="border-color:{color}; color:{color};">'
        f'↗ 套用方法：P{{{{P:{page_key}}}}}·{label}</a>'
    )


def kbd(*keys) -> str:
    """Render Casio fx-991CN X keycap sequence."""
    return '<span class="kseq">' + '<span class="kplus">+</span>'.join(
        f'<kbd>{k}</kbd>' for k in keys
    ) + '</span>'


def kstep(*steps) -> str:
    """Render sequential button press arrow chain."""
    return '<span class="kseq">' + '<span class="karr">→</span>'.join(
        f'<kbd>{k}</kbd>' for k in steps
    ) + '</span>'


def frac(num: str, den: str) -> str:
    return f'<span class="frac"><span class="num">{num}</span><span class="den">{den}</span></span>'


def mat2(a: str, b: str, c: str, d: str) -> str:
    return (
        '<span class="mat2">'
        '<span class="mb-l"></span>'
        '<span class="mgrid">'
        f'<span>{a}</span><span>{b}</span>'
        f'<span>{c}</span><span>{d}</span>'
        '</span>'
        '<span class="mb-r"></span>'
        '</span>'
    )


def eq_sys(eq1: str, eq2: str) -> str:
    return (
        '<span class="eqsys">'
        '<span class="brace">{</span>'
        f'<span class="sys-rows"><span>{eq1}</span><span>{eq2}</span></span>'
        '</span>'
    )


def module_banner(num: str, title: str, en_sub: str, color: str, light: str, scope_note: str, sec_id: str) -> str:
    return f'''
<div class="mod-banner" id="{sec_id}" data-anchor="{sec_id}" style="border-left: 6px solid {color}; background: {light};">
  <div class="mod-num" style="background: {color};">{num}</div>
  <div class="mod-meta">
    <div class="mod-title" style="color: {color};">{title} <span class="mod-en">{en_sub}</span></div>
    <div class="mod-scope">{scope_note}</div>
  </div>
  <span class="page-marker">@@ANCHOR:{sec_id}@@</span>
</div>'''


def type_header(code: str, title: str, color: str, sec_id: str, tags: list) -> str:
    tag_parts = []
    for t in tags:
        if isinstance(t, tuple):
            label, href_id = t
            tag_parts.append(
                f'<a class="tag tag-link" href="#{href_id}" style="border-color:{color}; color:{color};">↘ {label}</a>'
            )
        else:
            tag_parts.append(f'<span class="tag" style="border-color:{color}; color:{color};">{t}</span>')
    tag_html = "".join(tag_parts)
    return f'''
<div class="type-head" id="{sec_id}" style="border-bottom: 2px solid {color};">
  <span class="type-badge" style="background:{color};">{code}</span>
  <h2 class="type-title">{title}</h2>
  <div class="type-tags">{tag_html}</div>
  <span class="page-marker">@@ANCHOR:{sec_id}@@</span>
</div>'''


def info_grid(recognize_html: str, prereq_html: str) -> str:
    return f'''
<div class="two-col-cards">
  <div class="mini-card card-rec">
    <div class="mini-title">◆ 题型识别（常见关键词与问法）</div>
    <div class="mini-body">{recognize_html}</div>
  </div>
  <div class="mini-card card-pre">
    <div class="mini-title">▸ 必要基础</div>
    <div class="mini-body">{prereq_html}</div>
  </div>
</div>'''


def method_box(title: str, body_html: str, color: str, sec_id: str = None) -> str:
    id_attr = f' id="{sec_id}"' if sec_id else ""
    return f'''
<div class="method-box"{id_attr} style="border-color: {color};">
  <div class="method-head" style="background: {color};">▸ {title}</div>
  <div class="method-body">{body_html}</div>
</div>'''


def calc_tip(body_html: str) -> str:
    return f'''
<div class="callout callout-calc">
  <span class="co-tag">[计算器操作]</span>
  <div class="co-body">{body_html}</div>
</div>'''


def pitfall_box(body_html: str) -> str:
    return f'''
<div class="callout callout-warn">
  <span class="co-tag">[易错点与验算]</span>
  <div class="co-body">{body_html}</div>
</div>'''


def orig_problem(
    prob_no: str,
    title: str,
    sec_id: str,
    statement_html: str,
    solution_html: str,
    answer_html: str,
    break_avoid: bool = True,
    color: str = None,
    method_anchor: str = None,
    method_page_key: str = None,
    method_label: str = None,
    params_html: str = None,
) -> str:
    cls = "orig-box no-break" if break_avoid else "orig-box"
    box_style = f' style="border-left: 3pt solid {color};"' if color else ""
    mref_html = ""
    if method_anchor and method_page_key and method_label:
        mref_html = method_link_badge(method_anchor, method_page_key, method_label, color or "#0F172A")
    map_html = f'\n  <div class="orig-map"><strong>【符号代入】</strong>{params_html}</div>' if params_html else ""
    return f'''
<div class="{cls}" id="{sec_id}"{box_style}>
  <div class="orig-head">
    <span class="orig-badge">作业原题 {prob_no}</span>
    <span class="orig-title">{title}</span>
    {mref_html}
    <span class="page-marker">@@ANCHOR:{sec_id}@@</span>
  </div>
  <div class="orig-q"><strong>【原题】</strong>{statement_html}</div>{map_html}
  <div class="orig-sol"><strong>【详细解答】</strong>{solution_html}</div>
  <div class="orig-ans"><strong>【最终答案】</strong>{answer_html}</div>
</div>'''
