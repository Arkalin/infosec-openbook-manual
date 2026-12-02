"""Assemble HTML manual, verify math, and sync exact PDF page numbers."""
import argparse
import re
import subprocess
from pathlib import Path

from verify_math import verify_all
from svg_diagrams import MODULES
from content_part1 import build_module_00, build_module_01
from content_part2 import build_module_02, build_module_03
from content_part3 import build_module_04, build_module_05, build_module_06

OUT_DIR = Path(__file__).resolve().parent

MODULE_HINTS = {
    "m0": "题型速查目录 · 数据表 · 符号对照 · Casio fx-991CN X 按键操作",
    "m1": "A0 B1 C2 D3 E4 F5 G6 H7 I8 J9 K10 L11 M12 | N13 O14 P15 Q16 R17 S18 T19 U20 V21 W22 X23 Y24 Z25",
    "m2": "扩展欧几里得表格法：t(本行) = t(上上) − q(本行)·t(上) · 负数加模数化正",
    "m3": "n=pq · φ=(p−1)(q−1) · d=e⁻¹ mod φ(n) · 加解密模 n",
    "m4": "倍点 λ=(3x₁²+a)(2y₁)⁻¹ · 异点 λ=(y₂−y₁)(x₂−x₁)⁻¹ · 代回曲线并复核 y₃",
    "m5": "公开 q(p), α(g) · 公钥 Y = αˣ mod q · 双方共享密钥 K 双向核验",
    "m6": "ElGamal：K_tmp ≠ 密文 (C₁, C₂) · 公钥公式速查与 18 题索引",
}


def build_css() -> str:
    page_rules = []
    # Available right-margin height = 297 - 12.5 - 11.5 = 273mm. Each tab = 33mm tall.
    for idx, m in enumerate(MODULES):
        mid = m["id"]
        hint = MODULE_HINTS[mid]
        header_label = f'{m["num"]} {m["name"]}'
        tab_label = f'{m["num"]} {m["short"]}'
        top_off = 8 + idx * 37
        bot_off = 273 - top_off - 33
        if mid == "m1":
            top_right_style = '''
    font-family: "Menlo", "Monaco", monospace;
    font-size: 6.1pt;
    font-weight: 700;
    letter-spacing: -0.2pt;
    color: #0F766E;'''
        else:
            top_right_style = '''
    font-family: "PingFang SC", "Hiragino Sans GB", sans-serif;
    font-size: 7.1pt;
    color: #64748B;'''
        page_rules.append(f'''
@page {mid} {{
  @top-left {{
    content: "{header_label}";
    font-family: "PingFang SC", "Hiragino Sans GB", sans-serif;
    font-size: 7.8pt;
    font-weight: 700;
    color: {m["color"]};
    border-bottom: 0.8pt solid {m["color"]};
    padding-bottom: 2.5pt;
    margin-bottom: 4pt;
    vertical-align: bottom;
  }}
  @top-right {{
    content: "{hint}";{top_right_style}
    border-bottom: 0.8pt solid #CBD5E1;
    padding-bottom: 2.5pt;
    margin-bottom: 4pt;
    vertical-align: bottom;
  }}
  @right-top {{
    content: "{tab_label}";
    writing-mode: vertical-rl;
    text-combine-upright: digits 2;
    font-family: "PingFang SC", "Hiragino Sans GB", sans-serif;
    font-size: 8.4pt;
    font-weight: 800;
    letter-spacing: 0.8pt;
    color: #FFFFFF;
    background-color: {m["color"]};
    padding: 4pt 4.5pt 4pt 2.5pt;
    margin-top: {top_off}mm;
    margin-bottom: {bot_off}mm;
    margin-left: 3.5mm;
    border-radius: 5pt 0 0 5pt;
    vertical-align: middle;
    text-align: center;
  }}
}}
.page-{mid} {{
  page: {mid};
  {"" if idx == 0 else "page-break-before: always; break-before: page;"}
}}''')

    return f'''
@page {{
  size: A4 portrait;
  margin: 12.5mm 14.5mm 11.5mm 11.5mm;
  @bottom-left {{
    content: "信息安全期末考试 · 开卷计算速查手册（Casio fx-991CN X）";
    font-family: "PingFang SC", "Hiragino Sans GB", sans-serif;
    font-size: 7.2pt;
    color: #64748B;
    border-top: 0.5pt solid #CBD5E1;
    padding-top: 3pt;
    vertical-align: top;
  }}
  @bottom-right {{
    content: "第 " counter(page) " 页 / 共 " counter(pages) " 页";
    font-family: "PingFang SC", "Hiragino Sans GB", sans-serif;
    font-size: 7.8pt;
    font-weight: 700;
    color: #1E293B;
    border-top: 0.5pt solid #CBD5E1;
    padding-top: 3pt;
    vertical-align: top;
  }}
}}
{"".join(page_rules)}
@page m0:first {{
  margin-top: 10mm;
  @top-left {{ content: none; border: none; }}
  @top-right {{ content: none; border: none; }}
  @right-top {{
    margin-top: 10.5mm;
    margin-bottom: 232mm;
  }}
}}

* {{
  box-sizing: border-box;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}}

body {{
  margin: 0;
  padding: 0;
  font-family: "PingFang SC", "Hiragino Sans GB", "STHeiti", -apple-system, sans-serif;
  font-size: 8.6pt;
  line-height: 1.46;
  color: #1E293B;
  background: #FFFFFF;
}}

a {{
  color: inherit;
  text-decoration: none;
}}

code {{
  font-family: "Menlo", "Monaco", monospace;
  font-size: 8.1pt;
  background: #F1F5F9;
  padding: 0.5pt 3pt;
  border-radius: 3pt;
  color: #0F172A;
}}

i {{
  font-family: "STIX Two Text", "Georgia", "Times New Roman", serif;
  font-style: italic;
  font-size: 1.06em;
  padding-right: 0.4pt;
}}

sub, sup {{
  font-size: 72%;
  line-height: 0;
  position: relative;
  vertical-align: baseline;
}}
sub i, sup i {{
  font-size: 1em;
  padding-right: 0.25pt;
}}
sup {{ top: -0.4em; }}
sub {{ bottom: -0.22em; }}

.math-sym {{
  font-family: "STIX Two Math", "STIX Two Text", "Georgia", serif;
  font-style: normal;
  font-weight: 400;
  font-size: 1.04em;
}}

.nw {{
  white-space: nowrap;
}}

.page-break {{
  page-break-before: always;
  break-before: page;
  height: 0;
}}

.no-break {{
  break-inside: avoid;
  page-break-inside: avoid;
}}

.page-marker {{
  font-size: 0.5pt;
  color: transparent;
  position: absolute;
  opacity: 0;
  pointer-events: none;
  user-select: none;
}}

/* Cover Header */
.cover-header {{
  display: flex;
  justify-content: space-between;
  align-items: stretch;
  gap: 10pt;
  background: linear-gradient(135deg, #0F172A 0%, #1E293B 65%, #0F766E 100%);
  color: #FFFFFF;
  padding: 11pt 14pt;
  border-radius: 7pt;
  margin-bottom: 8pt;
  position: relative;
}}
.cover-kicker {{
  font-family: "Menlo", monospace;
  font-size: 7pt;
  letter-spacing: 0.8pt;
  color: #5EEAD4;
  font-weight: 700;
  margin-bottom: 2pt;
}}
.cover-title {{
  margin: 0 0 4pt 0;
  font-size: 16pt;
  font-weight: 800;
  letter-spacing: 0.3pt;
  line-height: 1.2;
}}
.cover-sub {{
  font-size: 8pt;
  color: #E2E8F0;
  line-height: 1.45;
}}
.cover-badge-box {{
  background: rgba(255,255,255,0.12);
  border: 1pt solid rgba(255,255,255,0.28);
  border-radius: 6pt;
  padding: 6pt 10pt;
  text-align: center;
  min-width: 92pt;
  display: flex;
  flex-direction: column;
  justify-content: center;
}}
.cb-big {{
  font-size: 13pt;
  font-weight: 800;
  color: #FDE68A;
  margin-bottom: 2pt;
}}
.cb-small {{
  font-size: 7.2pt;
  line-height: 1.4;
  color: #F8FAFC;
}}

.section-bar {{
  color: #FFFFFF;
  font-size: 9pt;
  font-weight: 700;
  padding: 4.5pt 9pt;
  border-radius: 4.5pt;
  margin-bottom: 5pt;
  position: relative;
}}

/* Radar Table */
.radar-table {{
  width: 100%;
  border-collapse: collapse;
  font-size: 7.8pt;
  margin-bottom: 7pt;
}}
.radar-table th {{
  background: #F1F5F9;
  color: #0F172A;
  font-weight: 700;
  padding: 4pt 5pt;
  border: 0.6pt solid #CBD5E1;
  text-align: left;
}}
.radar-table td {{
  padding: 3.7pt 5pt;
  border: 0.6pt solid #CBD5E1;
  vertical-align: middle;
  line-height: 1.32;
}}
.radar-table tbody tr:nth-child(even) {{
  background: #F8FAFC;
}}
.pg-col {{
  text-align: center !important;
  font-family: "Menlo", monospace;
  font-weight: 700;
  color: #1D4ED8;
  white-space: nowrap;
}}
.pg-col a {{
  display: inline-block;
  padding: 1pt 5pt;
  border-radius: 3pt;
  background: #EFF6FF;
  border: 0.6pt solid #BFDBFE;
  color: #1D4ED8;
}}
.tiny {{
  font-size: 7.2pt;
  color: #64748B;
}}

/* Colored Module Pills */
.pill, .pill-s {{
  display: inline-block;
  color: #FFFFFF;
  font-weight: 700;
  border-radius: 3.5pt;
  white-space: nowrap;
  text-align: center;
}}
.pill {{ font-size: 7.2pt; padding: 1.5pt 5pt; min-width: 44pt; }}
.pill-s {{ font-size: 6.8pt; padding: 1pt 4pt; }}
.p-m1 {{ background: #0F766E; }}
.p-m2 {{ background: #1D4ED8; }}
.p-m3 {{ background: #6D28D9; }}
.p-m4 {{ background: #B91C1C; }}
.p-m5 {{ background: #B45309; }}
.p-m6 {{ background: #15803D; }}

/* Golden Rules Strip */
.rules-strip {{
  background: #FFFBEB;
  border: 1pt solid #F59E0B;
  border-radius: 6pt;
  padding: 6pt 9pt;
}}
.rs-title {{
  font-size: 8.6pt;
  font-weight: 800;
  color: #92400E;
  margin-bottom: 4pt;
}}
.rs-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3.5pt 12pt;
  font-size: 7.6pt;
  line-height: 1.38;
  color: #334155;
}}

/* Quick Reference Page 2 */
.ref-card {{
  border: 0.8pt solid #CBD5E1;
  border-radius: 6pt;
  padding: 6pt 8pt;
  margin-bottom: 6pt;
  background: #FFFFFF;
  break-inside: avoid;
}}
.ref-title {{
  font-size: 8.4pt;
  font-weight: 700;
  color: #0F172A;
  margin-bottom: 4pt;
}}
.alpha-table, .inv-table {{
  width: 100%;
  border-collapse: collapse;
  text-align: center;
  font-family: "Menlo", monospace;
}}
.alpha-table th {{
  background: #0F766E;
  color: #FFFFFF;
  font-size: 8.4pt;
  padding: 2.5pt 0;
  border: 0.6pt solid #0F766E;
}}
.alpha-table td {{
  font-size: 8.2pt;
  font-weight: 700;
  padding: 2.5pt 0;
  border: 0.6pt solid #CBD5E1;
  background: #F0FDFA;
  color: #0F172A;
}}
.freq-bar {{
  margin-top: 4pt;
  font-size: 7.6pt;
  color: #334155;
  display: flex;
  flex-wrap: wrap;
  gap: 4pt;
  align-items: center;
}}
.freq-bar span {{
  background: #F1F5F9;
  padding: 1pt 4pt;
  border-radius: 3pt;
}}
.freq-bar .f-hi {{
  background: #FEE2E2;
  color: #B91C1C;
  font-weight: 700;
  border: 0.6pt solid #FCA5A5;
}}
.inv-table th {{
  background: #1D4ED8;
  color: #FFFFFF;
  font-size: 8.2pt;
  padding: 2.8pt 2pt;
  border: 0.6pt solid #1D4ED8;
}}
.inv-table td {{
  background: #EFF6FF;
  color: #1E3A8A;
  font-size: 8.5pt;
  padding: 3pt 2pt;
  border: 0.6pt solid #BFDBFE;
}}
.inv-table .lbl-col {{
  font-family: "PingFang SC", sans-serif;
  width: 78pt;
  background: #1E293B !important;
  color: #FFFFFF !important;
  font-size: 7.5pt;
}}
.tiny-note {{
  margin-top: 3.5pt;
  font-size: 7.4pt;
  color: #475569;
}}

.two-col-tight {{
  display: flex;
  gap: 7pt;
  align-items: stretch;
}}
.prime-grid {{
  display: grid;
  grid-template-columns: repeat(10, 1fr);
  gap: 2.2pt 2.5pt;
  font-family: "Menlo", monospace;
  font-size: 7.2pt;
  font-weight: 700;
  color: #1E293B;
  text-align: center;
}}
.prime-grid span {{
  background: #F8FAFC;
  border: 0.5pt solid #E2E8F0;
  border-radius: 2.5pt;
  padding: 1pt 0;
}}
.sq-grid {{
  display: flex;
  flex-wrap: wrap;
  gap: 2.5pt 3.5pt;
}}
.sq-chip {{
  font-family: "Menlo", monospace;
  font-size: 7pt;
  background: #F8FAFC;
  border: 0.5pt solid #CBD5E1;
  border-radius: 3pt;
  padding: 1pt 3.5pt;
  color: #334155;
}}
.sq-chip b {{ color: #6D28D9; }}

/* Casio Master Card */
.calc-master {{
  border: 1.2pt solid #1E293B;
  border-radius: 7pt;
  overflow: hidden;
  background: #FFFFFF;
  break-inside: avoid;
}}
.cm-header {{
  background: #1E293B;
  color: #FDE68A;
  font-size: 8.8pt;
  font-weight: 800;
  padding: 5pt 9pt;
}}
.cm-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 5pt;
  padding: 6pt;
  background: #F8FAFC;
}}
.cm-item {{
  background: #FFFFFF;
  border: 0.7pt solid #CBD5E1;
  border-radius: 5pt;
  padding: 5pt 7pt;
  font-size: 7.6pt;
  line-height: 1.4;
}}
.cm-item p {{ margin: 2pt 0; }}
.cm-h {{
  font-size: 8.1pt;
  font-weight: 800;
  color: #0F172A;
  border-bottom: 0.6pt dashed #CBD5E1;
  padding-bottom: 2pt;
  margin-bottom: 3pt;
}}
.cm-warn {{ color: #B91C1C; background: #FEF2F2; padding: 1.5pt 4pt; border-radius: 3pt; font-size: 7pt; }}
.cm-note {{ color: #475569; background: #F1F5F9; padding: 1.5pt 4pt; border-radius: 3pt; font-size: 7pt; }}

/* Compact Symbol & Notation Table on P2 */
.sym-grid {{
  display: grid;
  grid-template-columns: 1.25fr 1fr;
  gap: 3pt 9pt;
  font-size: 7.15pt;
  line-height: 1.36;
  color: #334155;
}}
.sym-col p {{
  margin: 1.2pt 0;
}}
.mini-egcd {{
  border-collapse: collapse;
  font-family: "Menlo", monospace;
  font-size: 7.2pt;
  margin: 2.5pt 0 3pt 0;
}}
.mini-egcd th {{
  background: #EDE9FE;
  color: #5B21B6;
  padding: 1.4pt 6pt;
  border: 0.5pt solid #C4B5FD;
  text-align: center;
}}
.mini-egcd td {{
  padding: 1.4pt 6pt;
  border: 0.5pt solid #CBD5E1;
  text-align: center;
}}
.mini-egcd .hi-cell {{
  background: #FEF2F2;
  color: #B91C1C;
  font-weight: 700;
}}

/* Inline Quick-Reference Badges */
.qref {{
  display: inline-block;
  font-family: "PingFang SC", "Menlo", sans-serif;
  font-size: 6.7pt;
  font-weight: 700;
  line-height: 1.25;
  padding: 0.4pt 3.8pt;
  margin: 0 1.2pt;
  border-radius: 3pt;
  white-space: nowrap;
  vertical-align: 0.4pt;
  text-decoration: none;
}}
.qref-tbl {{
  background: #EEF2FF;
  border: 0.7pt solid #6366F1;
  color: #312E81;
}}
.qref-calc {{
  background: #FFF7ED;
  border: 0.7pt solid #EA580C;
  color: #9A3412;
}}
.qref-sec {{
  background: #F0FDF4;
  border: 0.7pt solid #16A34A;
  color: #166534;
}}
.pref {{
  display: inline-block;
  font-family: "PingFang SC", "Menlo", sans-serif;
  font-size: 6.6pt;
  font-weight: 700;
  line-height: 1.25;
  padding: 0.4pt 4pt;
  margin-left: 3pt;
  border-radius: 3pt;
  background: #F1F5F9;
  border: 0.65pt solid #64748B;
  color: #0F172A;
  white-space: nowrap;
  vertical-align: 0.5pt;
}}
.mref {{
  margin-left: auto;
  display: inline-block;
  font-family: "PingFang SC", "Menlo", sans-serif;
  font-size: 6.9pt;
  font-weight: 700;
  line-height: 1.25;
  padding: 1pt 5.5pt;
  border-radius: 9pt;
  border: 0.8pt solid;
  background: #FFFFFF;
  white-space: nowrap;
}}
.sbadge {{
  display: inline-block;
  font-family: "PingFang SC", "Menlo", sans-serif;
  font-size: 6.8pt;
  font-weight: 800;
  line-height: 1.2;
  padding: 0.4pt 3.8pt;
  margin-right: 2.5pt;
  border-radius: 3pt;
  border: 0.7pt solid;
  white-space: nowrap;
  vertical-align: 0.4pt;
}}
.pf-r1 {{ color: #0F766E; font-weight: 700; }}
.pf-r2 {{ color: #1D4ED8; font-weight: 700; }}
.pf-r3 {{ color: #B91C1C; font-weight: 700; }}
.m-idx-link {{
  display: inline-block;
  font-size: 7pt;
  font-weight: 700;
  color: #1E293B;
  padding: 0.4pt 3.5pt;
  border-radius: 3pt;
  background: #F1F5F9;
  border: 0.5pt solid #CBD5E1;
  white-space: nowrap;
}}

/* Keycaps */
.kseq {{ white-space: nowrap; }}
kbd {{
  display: inline-block;
  font-family: "Menlo", "PingFang SC", sans-serif;
  font-size: 7pt;
  font-weight: 700;
  color: #0F172A;
  background: #F8FAFC;
  border: 0.7pt solid #64748B;
  border-bottom-width: 1.6pt;
  border-radius: 2.5pt;
  padding: 0.2pt 3.2pt;
  line-height: 1.25;
  margin: 0 0.5pt;
}}
.kplus, .karr {{
  font-size: 7.2pt;
  font-weight: 700;
  color: #64748B;
  margin: 0 1pt;
}}

/* Module Banner */
.mod-banner {{
  display: flex;
  align-items: center;
  gap: 9pt;
  padding: 6.5pt 10pt;
  border-radius: 6pt;
  margin-bottom: 5.5pt;
  position: relative;
  break-after: avoid;
}}
.mod-num {{
  color: #FFFFFF;
  font-family: "Menlo", monospace;
  font-size: 15pt;
  font-weight: 800;
  padding: 3.5pt 8pt;
  border-radius: 5pt;
  line-height: 1;
}}
.mod-title {{
  font-size: 13pt;
  font-weight: 800;
  line-height: 1.18;
}}
.mod-en {{
  font-size: 8.2pt;
  font-weight: 600;
  opacity: 0.75;
  margin-left: 4pt;
}}
.mod-scope {{
  font-size: 7.4pt;
  color: #334155;
  margin-top: 1.5pt;
}}

/* Problem Type Header */
.type-head {{
  display: flex;
  align-items: center;
  gap: 6pt;
  padding-bottom: 2.5pt;
  margin: 5.5pt 0 4.5pt 0;
  position: relative;
  break-after: avoid;
}}
.type-badge {{
  color: #FFFFFF;
  font-size: 7.6pt;
  font-weight: 800;
  padding: 2pt 6pt;
  border-radius: 3.5pt;
  white-space: nowrap;
}}
.type-title {{
  margin: 0;
  font-size: 10.6pt;
  font-weight: 800;
  color: #0F172A;
  flex: 1;
}}
.type-tags {{
  display: flex;
  gap: 3.5pt;
}}
.tag {{
  font-size: 7pt;
  font-weight: 700;
  padding: 0.8pt 4.5pt;
  border: 0.7pt solid;
  border-radius: 8pt;
  white-space: nowrap;
}}
.tag-link {{
  background: #F8FAFC;
}}

/* Info Cards (Recognize + Prereq) */
.two-col-cards {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6pt;
  margin-bottom: 6pt;
}}
.mini-card {{
  border: 0.8pt solid #CBD5E1;
  border-radius: 5.5pt;
  padding: 5.5pt 7.5pt;
  background: #FFFFFF;
  break-inside: avoid;
}}
.card-rec {{ background: #F8FAFC; border-color: #94A3B8; }}
.card-pre {{ background: #FFFBEB; border-color: #FCD34D; }}
.mini-title {{
  font-size: 8.2pt;
  font-weight: 800;
  color: #0F172A;
  margin-bottom: 3pt;
}}
.mini-body {{
  font-size: 7.8pt;
  line-height: 1.4;
  color: #334155;
}}
.mini-body ul {{
  margin: 0;
  padding-left: 13pt;
}}
.mini-body li {{ margin-bottom: 2pt; }}

/* 3-col concept strip */
.three-col-strip {{
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 6pt;
  margin-bottom: 7pt;
  break-inside: avoid;
}}
.concept-card {{
  background: #FFFFFF;
  border: 0.7pt solid #CBD5E1;
  border-radius: 5pt;
  padding: 5.5pt 7pt;
}}
.cc-title {{
  font-size: 8.2pt;
  font-weight: 800;
  color: #0F172A;
  margin-bottom: 2.5pt;
}}
.cc-body {{
  font-size: 7.6pt;
  line-height: 1.4;
  color: #334155;
}}

/* SVG Diagram container */
.diagram {{
  display: block;
  width: 100%;
  height: auto;
  margin: 4pt 0 5.5pt 0;
  break-inside: avoid;
}}
.prereq-hero {{
  margin-bottom: 4pt;
}}

/* Method Box */
.method-box {{
  border: 1pt solid;
  border-radius: 6pt;
  overflow: hidden;
  margin-bottom: 6pt;
  background: #FFFFFF;
  break-inside: avoid;
}}
.method-head {{
  color: #FFFFFF;
  font-size: 8.5pt;
  font-weight: 700;
  padding: 3.5pt 8pt;
}}
.method-body {{
  padding: 6pt 8.5pt;
  font-size: 8pt;
  line-height: 1.44;
}}
.steps-2col {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10pt;
}}
.steps-3col {{
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 8pt;
}}
.sub-h {{
  font-size: 8.3pt;
  font-weight: 800;
  margin-bottom: 3pt;
}}
.step-list {{
  margin: 0;
  padding-left: 14pt;
}}
.step-list li {{
  margin-bottom: 2.5pt;
}}
.bullet-tight {{
  margin: 0;
  padding-left: 14pt;
}}
.bullet-tight li {{ margin-bottom: 2.5pt; }}

.kchip-row {{
  display: flex;
  flex-wrap: wrap;
  gap: 3.5pt;
  margin-top: 3pt;
}}
.kchip-row span {{
  background: #FEF2F2;
  border: 0.6pt solid #FCA5A5;
  border-radius: 3.5pt;
  padding: 1pt 4.5pt;
  font-size: 7.4pt;
  color: #7F1D1D;
}}

/* Callouts */
.callout {{
  display: flex;
  gap: 7pt;
  align-items: flex-start;
  padding: 4.5pt 7.5pt;
  border-radius: 5pt;
  margin-bottom: 5.5pt;
  font-size: 7.8pt;
  line-height: 1.42;
  break-inside: avoid;
}}
.callout-calc {{
  background: #EFF6FF;
  border: 0.8pt solid #93C5FD;
  border-left: 3.5pt solid #1D4ED8;
}}
.callout-warn {{
  background: #FEF2F2;
  border: 0.8pt solid #FCA5A5;
  border-left: 3.5pt solid #DC2626;
}}
.co-tag {{
  font-weight: 800;
  white-space: nowrap;
  font-size: 7.6pt;
  padding-top: 0.5pt;
}}
.callout-calc .co-tag {{ color: #1D4ED8; }}
.callout-warn .co-tag {{ color: #B91C1C; }}

/* Original Problem Box */
.orig-box {{
  border: 1pt solid #94A3B8;
  border-radius: 6pt;
  overflow: hidden;
  margin: 4.5pt 0 5.5pt 0;
  background: #FFFFFF;
}}
.orig-head {{
  background: #F1F5F9;
  border-bottom: 0.8pt solid #CBD5E1;
  padding: 3.2pt 8pt;
  display: flex;
  align-items: center;
  gap: 6pt;
  position: relative;
  break-after: avoid;
}}
.orig-badge {{
  background: #0F172A;
  color: #FDE68A;
  font-size: 7.3pt;
  font-weight: 800;
  padding: 1pt 5pt;
  border-radius: 3pt;
  white-space: nowrap;
}}
.orig-title {{
  font-size: 8.4pt;
  font-weight: 800;
  color: #0F172A;
}}
.orig-q {{
  padding: 3.8pt 8pt;
  background: #F8FAFC;
  border-bottom: 0.6pt dashed #CBD5E1;
  font-size: 7.9pt;
}}
.orig-map {{
  padding: 2.6pt 8pt;
  background: #FFFBEB;
  border-bottom: 0.6pt dashed #FCD34D;
  font-size: 7.45pt;
  color: #78350F;
  line-height: 1.32;
}}
.orig-map strong {{
  color: #92400E;
}}
.orig-sol {{
  padding: 4.2pt 8pt;
  font-size: 7.8pt;
  line-height: 1.4;
}}
.orig-sol p {{ margin: 2pt 0; }}
.eq-note {{
  font-family: "PingFang SC", sans-serif;
  font-size: 7pt;
  color: #64748B;
  margin-left: 8pt;
}}
.orig-ans {{
  padding: 3.8pt 8pt;
  background: #ECFDF5;
  border-top: 0.8pt solid #86EFAC;
  font-size: 8pt;
  color: #065F46;
}}
.sol-div {{
  border: none;
  border-top: 0.7pt dashed #CBD5E1;
  margin: 5pt 0;
}}
.eq-block {{
  font-family: "Menlo", "STIX Two Text", monospace;
  font-size: 7.8pt;
  background: #F8FAFC;
  border-left: 2.5pt solid #94A3B8;
  padding: 4pt 8pt;
  margin: 3.5pt 0;
  line-height: 1.5;
}}

/* Playfair & Compact Tables */
.pf-mat {{
  border-collapse: collapse;
  font-family: "Menlo", monospace;
  font-size: 8pt;
  font-weight: 700;
  text-align: center;
}}
.pf-mat td {{
  width: 24pt;
  height: 16pt;
  border: 0.7pt solid #475569;
  background: #FFFFFF;
}}
.pf-mat td.pf-kw {{
  background: #CCFBF1;
  color: #0F766E;
}}
.pf-inline td {{
  width: 22pt;
  height: 14.5pt;
}}
.pf-mat th.pf-coord {{
  width: 18pt;
  height: 13pt;
  font-size: 6.8pt;
  font-weight: 700;
  color: #64748B;
  background: #F1F5F9;
  border: 0.6pt solid #CBD5E1;
  white-space: nowrap;
}}
.pf-mat th.pf-corner {{
  width: 25pt;
  padding: 0 2pt;
}}
.pf-prob-row {{
  display: flex;
  gap: 10pt;
  align-items: center;
}}
.pf-prob-text {{
  flex: 1;
  line-height: 1.48;
}}
.worked-strip {{
  margin: 3.5pt 0 1pt 0;
  padding: 4pt 7pt;
  border-radius: 4.5pt;
  background: #F8FAFC;
  border: 0.7pt solid #CBD5E1;
  border-left: 3pt solid #64748B;
  font-size: 7.5pt;
  line-height: 1.42;
}}
.compact-table, .summary-table, .idx-table {{
  width: 100%;
  border-collapse: collapse;
  font-size: 7.3pt;
  margin: 3pt 0;
}}
.compact-table th, .summary-table th, .idx-table th {{
  background: #E2E8F0;
  color: #0F172A;
  font-weight: 700;
  padding: 2.4pt 3.5pt;
  border: 0.6pt solid #CBD5E1;
}}
.compact-table td, .summary-table td {{
  padding: 2.1pt 3.5pt;
  border: 0.6pt solid #CBD5E1;
  vertical-align: middle;
}}
.idx-table td {{
  padding: 1.55pt 3.5pt;
  border: 0.6pt solid #CBD5E1;
  vertical-align: middle;
  line-height: 1.25;
}}
.inv-pairs {{
  font-family: "Menlo", monospace;
  font-size: 7.3pt;
  line-height: 1.4;
}}
.inv-pairs b {{ color: #B91C1C; }}
.compact-table .c, .idx-table .c {{ text-align: center; }}
.mono {{ font-family: "Menlo", monospace; }}
.ans-cell {{
  background: #F0FDFA;
  color: #0F766E;
  font-weight: 800;
}}
.split-sep {{
  width: 5pt;
  background: #CBD5E1 !important;
  padding: 0 !important;
  border: none !important;
}}
.mini-op-tbl {{
  border-collapse: collapse;
  font-family: "Menlo", monospace;
  font-size: 7.6pt;
  text-align: center;
}}
.mini-op-tbl th {{
  background: #EFF6FF;
  color: #1D4ED8;
  padding: 2pt 8pt;
  border: 0.6pt solid #93C5FD;
}}
.mini-op-tbl td {{
  padding: 2pt 8pt;
  border: 0.6pt solid #CBD5E1;
}}
.summary-table th {{
  background: #15803D;
  color: #FFFFFF;
}}
.summary-table tbody tr:nth-child(even), .idx-table tbody tr:nth-child(even) {{
  background: #F8FAFC;
}}

/* Math Helpers: Fraction, 2x2 Matrix, System of Equations */
.frac {{
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  vertical-align: middle;
  margin: 0 2pt;
  font-size: 86%;
  line-height: 1.05;
}}
.frac .num {{
  border-bottom: 0.7pt solid #1E293B;
  padding: 0 2pt 1pt 2pt;
}}
.frac .den {{
  padding: 1pt 2pt 0 2pt;
}}

.mat2 {{
  display: inline-flex;
  align-items: stretch;
  vertical-align: middle;
  margin: 0 2.5pt;
  font-family: "STIX Two Text", "Georgia", serif;
  font-size: 8.6pt;
}}
.mat2 .mb-l {{
  width: 4pt;
  border-left: 1.2pt solid #1E293B;
  border-top: 1pt solid #1E293B;
  border-bottom: 1pt solid #1E293B;
  border-radius: 4.5pt 0 0 4.5pt;
}}
.mat2 .mb-r {{
  width: 4pt;
  border-right: 1.2pt solid #1E293B;
  border-top: 1pt solid #1E293B;
  border-bottom: 1pt solid #1E293B;
  border-radius: 0 4.5pt 4.5pt 0;
}}
.mat2 .mgrid {{
  display: grid;
  grid-template-columns: auto auto;
  gap: 1pt 7pt;
  padding: 1pt 3pt;
  text-align: right;
  line-height: 1.22;
}}

.eqsys {{
  display: inline-flex;
  align-items: center;
  vertical-align: middle;
  margin: 2pt 3pt;
}}
.eqsys .brace {{
  font-family: "STIX Two Text", "Georgia", serif;
  font-size: 21pt;
  line-height: 0.9;
  font-weight: 300;
  color: #1E293B;
  margin-right: 2pt;
}}
.eqsys .sys-rows {{
  display: flex;
  flex-direction: column;
  line-height: 1.35;
  text-align: left;
}}
'''


def _normalize_pdf_fonts(html: str) -> str:
    """Snap micro-variation pt sizes and 600/800 weights to a clean scale so Chromium
    doesn't emit excessive Type 3 PingFang SC subset tables when printing to PDF."""
    scale = (6.8, 7.2, 7.6, 8.0, 8.6, 9.5, 10.6, 13.0, 16.0)

    def _snap(match):
        val = float(match.group(1))
        if val < 2.0 or val > 18.0:
            return match.group(0)
        best = min(scale, key=lambda s: abs(s - val))
        return f"font-size: {best}pt"

    html = re.sub(r"font-size:\s*([0-9.]+)pt", _snap, html)
    html = re.sub(r"font-weight:\s*[68]00", "font-weight: 700", html)
    return html


def render_html(page_map: dict, include_markers: bool) -> str:
    body = "\n".join([
        build_module_00(),
        build_module_01(),
        build_module_02(),
        build_module_03(),
        build_module_04(),
        build_module_05(),
        build_module_06(),
    ])
    if not include_markers:
        body = re.sub(r'<span class="page-marker">@@ANCHOR:[^@]+@@</span>', '', body)

    def repl(match):
        key = match.group(1)
        return str(page_map.get(key, "?"))

    body = re.sub(r'\{\{P:([^}]+)\}\}', repl, body)

    raw = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <title>信息安全期末考试 · 开卷计算速查手册</title>
  <style>{build_css()}</style>
</head>
<body>
{body}
</body>
</html>'''
    return _normalize_pdf_fonts(raw)


ANCHOR_PATTERNS = {
    "sec-tools": r"常用数据表与符号对照",
    "sec-calc": r"Casio fx-991CN X 中文版 · 考场全流程实操指南",
    "sec-crt": r"中国剩余定理（CRT）",
    "sec-euler-ext": r"拓展计算：欧拉定理降幂",
    "sec-modexp": r"反复平方法（快速模幂）三步流程",
    "sec-affine-ext": r"拓展：仿射/凯撒直接加解密",
    "t1-1": r"题型\s*1\.1",
    "t1-2": r"题型\s*1\.2",
    "t1-3": r"题型\s*1\.3",
    "t1-4": r"题型\s*1\.4",
    "t2-1": r"题型\s*2\.1",
    "t2-2": r"题型\s*2\.2",
    "t2-3": r"题型\s*2\.3",
    "t2-4": r"题型\s*2\.4",
    "t3-1": r"题型\s*3\.1",
    "t3-2": r"题型\s*3\.2",
    "t3-3": r"题型\s*3\.3",
    "t4-1": r"题型\s*4\.1",
    "t5-1": r"题型\s*5\.1",
    "t6-1": r"题型\s*6\.1",
    "t6-2": r"总览\s*6\.2",
    "p-2-3": r"作业原题\s*2\.3",
    "p-2-9": r"作业原题\s*2\.9",
    "p-2-12": r"作业原题\s*2\.12\(a\)",
    "p-2-16": r"作业原题\s*2\.16\(a\)",
    "p-2-20": r"作业原题\s*2\.20",
    "p-2-27": r"作业原题\s*2\.27\(c\)",
    "p-3-1": r"作业原题\s*3\.1\b",
    "p-3-3": r"作业原题\s*3\.3",
    "p-3-10": r"作业原题\s*3\.10",
    "p-3-11": r"作业原题\s*3\.11\(a\)",
    "p-3-18": r"作业原题\s*3\.18\(a\)",
    "p-3-19": r"作业原题\s*3\.19",
    "p-5-2": r"作业原题\s*5\.2",
    "p-9-2": r"作业原题\s*9\.2",
    "p-9-3": r"作业原题\s*9\.3",
    "p-10-1": r"作业原题\s*10\.1\b",
    "p-10-6": r"作业原题\s*10\.6",
    "p-10-14": r"作业原题\s*10\.14",
}


def extract_page_map(pdf_path: Path) -> dict:
    txt = subprocess.check_output(
        ["/opt/homebrew/bin/pdftotext", str(pdf_path), "-"],
        text=True,
    )
    pages = txt.split("\x0c")
    page_map = {}
    for key, pat in ANCHOR_PATTERNS.items():
        for p_idx, page_txt in enumerate(pages, start=1):
            if p_idx == 1:
                continue  # skip cover radar table
            if re.search(pat, page_txt):
                page_map[key] = p_idx
                break
        assert key in page_map, f"Missing anchor {key} ({pat}) in PDF!"
    return page_map


def validate_html(html: str, synced: bool) -> None:
    """Verify internal anchor links and resolved page placeholders."""
    ids = set(re.findall(r'\bid="([^"]+)"', html))
    hrefs = re.findall(r'\bhref="#([^"]+)"', html)
    missing = sorted({h for h in hrefs if h not in ids})
    assert not missing, f"Broken internal links in HTML: {missing}"
    if synced:
        unresolved = re.findall(r'\{\{P:[^}]+\}\}', html)
        assert not unresolved, f"Unresolved page placeholders: {unresolved}"
        unknown_pages = re.findall(r'P\?', html)
        assert not unknown_pages, f"Found unresolved 'P?' markers: {len(unknown_pages)}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pass1", action="store_true", help="Write pass 1 HTML with invisible anchor markers")
    parser.add_argument("--sync-from", type=Path, help="Read page numbers from Pass 1 PDF and write clean final HTML")
    args = parser.parse_args()

    verify_all()
    if args.sync_from:
        page_map = extract_page_map(args.sync_from)
        print(f"Extracted {len(page_map)} exact anchor page numbers:")
        for k, v in sorted(page_map.items(), key=lambda x: (x[1], x[0])):
            print(f"  {k:14s} -> P{v}")
        html = render_html(page_map, include_markers=False)
        validate_html(html, synced=True)
        out_html = OUT_DIR / "manual.html"
        out_html.write_text(html, encoding="utf-8")
        print(f"Wrote clean synced HTML: {out_html} ({len(html):,} chars)")
    else:
        html = render_html({}, include_markers=True)
        validate_html(html, synced=False)
        out_html = OUT_DIR / "manual_pass1.html"
        out_html.write_text(html, encoding="utf-8")
        print(f"Wrote Pass 1 HTML: {out_html} ({len(html):,} chars)")


if __name__ == "__main__":
    main()
