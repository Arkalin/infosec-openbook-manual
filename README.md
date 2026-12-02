# 信息安全期末考试 · 开卷实战速查手册

> 基于 Python 构建的《信息安全技术》期末开卷速查手册生成源码，支持自动化数学校验与 A4 排版导出。

## 项目简介

本项目用于生成**信息安全期末开卷考试**的考场速查手册，内容参考教材《密码编码学与网络安全——原理与实践（第八版）》（William Stallings 著）及课程两次作业习题。

- **考场设定**：开卷考试，适配 **Casio fx-991CN X（中文版）** 科学计算器。
- **涵盖范围**：聚焦 6 大核心模块——**古典密码学、模逆与数论基础、RSA 算法、椭圆曲线计算、Diffie–Hellman 密钥交换、公钥密码学（含 ElGamal）**，收录考纲对应的全部 **18 道作业原题及完整解答**（不含非考试范围的 DES/AES 题目）。
- **编排特点**：
  1. **快速定位**：首页配有题型定型雷达表与全手册索引，正文采用右侧阶梯彩色边栏区分模块，便于考场快速翻找。
  2. **标准化解题流**：每个题型均按「题型识别 → 前置知识 → 矢量图解与解题模板 → Casio fx-991CN X 按键实操 → 避坑与自检 → 作业原题全解」编排。
  3. **自动化校验**：全部 18 道原题、查表数据（模 26 / 模小素数逆元、素数与平方表）以及扩展欧几里得演算过程均由脚本自动复算校验，并针对一次同余方程非互素通解、计算器精度边界、椭圆曲线负元验算与近世代数记号等易错点作了专门整理。

---

## 手册模块结构

| 模块色标 | 内容概览 | 收录原题 |
| :--- | :--- | :--- |
| **00 速查** | 考场定型雷达表、核心拿分规则、26 字母 / 模 26 逆元 / 素数 / 平方 / 2 的幂次 / 小素数模逆速查表、Casio fx-991CN X 实战按键技巧 | — |
| **01 古典** | 模 26 时钟图解、仿射密码、Playfair（构表/加密/解密）、Hill 矩阵模 26 求逆、Vigenère 加密 | 3.1、3.3、3.10、3.11(a)、3.18(a)、3.19 |
| **02 模逆** | 欧几里得顺移接力图与求 gcd、扩展欧几里得 3 列表格法、一次同余方程（含 $d>1$ 通解）、CRT、模运算证明与群/环/域判定 | 2.12(a)、2.16(a)、2.3、2.9、5.2 |
| **03 RSA** | 欧拉函数通式、费马/欧拉降幂、反复平方快速模幂、RSA 加解密、小模数分解破译、RSA 密钥流向与模幂决策图 | 2.27(c)、2.20、9.2(a)(c)、9.3 |
| **04 椭圆** | 椭圆曲线几何翻折与算术决策树、倍点与点加流程、$2G\text{–}8G$ 与二进制倍加、ECDH/ECC 加解密算例、列举全部点 | 10.14 |
| **05 DH** | Diffie–Hellman 双方交互时序图、双向核验、原根判定 3 步法、中间人攻击（MITM）时序图与数字拆解 | 10.1 |
| **06 公钥** | ElGamal 加密/解密/反推 $k$ 全景图、公钥算法核心公式对照表与全册 18 道原题总索引 | 10.6 |

---

## 源码结构

- `build_manual.py`：汇总 CSS A4 分页样式（含右侧阶梯色标与页眉页脚）、触发数学校验，并生成带完整内部索引的 HTML。
- `content_part1.py` / `content_part2.py` / `content_part3.py`：分别负责模块 `00–01`、`02–03`、`04–06` 的正文内容与原题解析。
- `svg_diagrams.py`：内置全部 14 张全宽 SVG 矢量流程图与几何示意图。
- `helpers.py`：封装 HTML 排版组件、计算器按键样式、矩阵/分数/方程组与题型卡片等辅助函数。
- `verify_math.py`：对全部 18 道原题、扩展欧几里得表格行与拓展例题执行自动化数值校验。

---

## 本地构建

> 所有构建产物（`manual_pass1.html`、`manual.html` 及 `*.pdf`）均已在 `.gitignore` 中忽略，不会纳入版本控制。

### 依赖环境（macOS）

- **Python 3**：仅依赖标准库，无需额外 `pip` 包。
- **Google Chrome**：用于 Headless 模式渲染 A4 PDF。
- **Poppler**（提供 `/opt/homebrew/bin/pdftotext`）：用于二阶段构建时解析内部交叉引用位置（可通过 `brew install poppler` 安装）。

### 构建步骤

```bash
# 0. （可选）单独运行全部数学校验
python3 verify_math.py

# 1. 第一阶段：校验数学并生成带锚点标记的初版 HTML（manual_pass1.html）
python3 build_manual.py --pass1

# 2. 用 Chrome Headless 导出初版 PDF 供解析索引
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --no-pdf-header-footer \
  --user-data-dir=/tmp/chrome-pdf-profile \
  --print-to-pdf="$(pwd)/manual_pass1.pdf" \
  "file://$(pwd)/manual_pass1.html"

# 3. 第二阶段：解析初版 PDF 并生成干净的最终 HTML（manual.html）
python3 build_manual.py --sync-from manual_pass1.pdf

# 4. 用 Chrome Headless 导出最终可打印的 A4 PDF
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --no-pdf-header-footer \
  --user-data-dir=/tmp/chrome-pdf-profile \
  --print-to-pdf="$(pwd)/manual.pdf" \
  "file://$(pwd)/manual.html"
```

若仅调整局部内容且未改变内部模块分布，可直接基于已有本地 PDF 跳过前两步，运行 `python3 build_manual.py --sync-from manual.pdf` 后重新导出。
