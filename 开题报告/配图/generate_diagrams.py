# -*- coding: utf-8 -*-
"""
生成开题报告高清矢量级工程框图（HTML5 + SVG + Edge Headless 2.5x, 300 DPI）：
1. 图2-1_总体研究技术路线图.png
2. 图2-2_无图自主跟随系统软硬件闭环数据流图.png
（保持项目初期开题报告的合理抽象粒度：清晰界定平台架构与核心研究链路，不提前写死未验证微算法、子板型号与具体测试场地）
"""
import os
import subprocess
import tempfile
from PIL import Image, ImageChops

OUT_DIR = r"d:\毕业设计\开题报告\配图"
EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

COMMON_HEAD = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    background: #ffffff;
    font-family: "Microsoft YaHei", "PingFang SC", "SimHei", "Segoe UI", sans-serif;
    -webkit-font-smoothing: antialiased;
  }
  .canvas-wrap {
    display: inline-block;
    background: #ffffff;
    padding: 16px;
  }
  svg {
    display: block;
    shape-rendering: geometricPrecision;
    text-rendering: geometricPrecision;
  }
  text {
    font-family: "Microsoft YaHei", "PingFang SC", "SimHei", "Segoe UI", sans-serif;
  }
</style>
</head>
<body>
<div class="canvas-wrap">
"""

COMMON_TAIL = """
</div>
</body>
</html>
"""


def svg_wrap(width, height, defs, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n<defs>\n{defs}\n</defs>\n'
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>\n{body}\n</svg>'
    )


def arrow_marker(mid, color="#1a1a1a", size=7):
    return (
        f'<marker id="{mid}" markerWidth="{size+2}" markerHeight="{size}" '
        f'refX="{size}" refY="{size/2:.2f}" orient="auto" markerUnits="userSpaceOnUse">'
        f'<polygon points="0 0.6, {size} {size/2:.2f}, 0 {size-0.6:.2f}" fill="{color}"/>'
        f'</marker>'
    )


def box(x, y, w, h, label, fill="#ffffff", stroke="#111111", sw=1.25, rx=4,
        text_color="#111111", font_size=12.5, font_weight=500):
    cx = x + w / 2
    cy = y + h / 2 + 0.5
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" ry="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>\n'
        f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle" dominant-baseline="central" '
        f'font-size="{font_size}" font-weight="{font_weight}" fill="{text_color}">{label}</text>'
    )


def line_arrow(x1, y1, x2, y2, color="#1a1a1a", sw=1.25, marker="arr", dash=""):
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    m_attr = f' marker-end="url(#{marker})"' if marker else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"{dash_attr}{m_attr}/>'


def path_arrow(d, color="#1a1a1a", sw=1.25, marker="arr", dash=""):
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    m_attr = f' marker-end="url(#{marker})"' if marker else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"{dash_attr}{m_attr}/>'


def label_pill(x, y, text, bg="#ffffff", color="#333333", font_size=11, pad_x=5, pad_y=2, border=None):
    w = sum(11.4 if ord(c) > 127 else 6.6 for c in text) + pad_x * 2
    h = font_size + pad_y * 2 + 2
    b_attr = f' stroke="{border}" stroke-width="0.8"' if border else ""
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" fill="{bg}"{b_attr}/>\n'
        f'<text x="{x}" y="{y+0.5}" text-anchor="middle" dominant-baseline="central" '
        f'font-size="{font_size}" font-weight="500" fill="{color}">{text}</text>'
    )


# ==============================================================================
# 图 2-1：总体研究技术路线图（开题合理抽象粒度，现代科研微彩风格）
# ==============================================================================
def build_fig2_1():
    W, H = 780, 624
    defs = "\n".join([
        arrow_marker("arr_blue", "#2B4C7E", 7),
        arrow_marker("arr_teal", "#2C6E6E", 7),
        arrow_marker("arr_slate", "#4A5568", 7),
    ])
    els = []

    # Stage 1
    els.append('<rect x="120" y="18" width="540" height="72" rx="6" fill="#F7F9FC" stroke="#B8C9DF" stroke-width="1.1" stroke-dasharray="5,3"/>')
    els.append(box(325, 8, 130, 20, "1. 总体方案规划", fill="#2B4C7E", stroke="#2B4C7E", sw=1, rx=10, text_color="#ffffff", font_size=11, font_weight=600))
    els.append(box(148, 40, 214, 34, "伴随需求与指标界定", fill="#F0F5FA", stroke="#2B4C7E", sw=1.3, rx=4, text_color="#1A365D"))
    els.append(box(418, 40, 214, 34, "平台构型与软硬件选型", fill="#F0F5FA", stroke="#2B4C7E", sw=1.3, rx=4, text_color="#1A365D"))
    els.append(line_arrow(362, 57, 418, 57, "#2B4C7E", 1.3, "arr_blue"))

    els.append(line_arrow(390, 90, 390, 108, "#4A5568", 1.3, "arr_slate"))

    # Stage 2
    els.append('<rect x="120" y="118" width="540" height="72" rx="6" fill="#F5FAFA" stroke="#B2D3D3" stroke-width="1.1" stroke-dasharray="5,3"/>')
    els.append(box(320, 108, 140, 20, "2. 机电与仿真建模", fill="#2C6E6E", stroke="#2C6E6E", sw=1, rx=10, text_color="#ffffff", font_size=11, font_weight=600))
    els.append(box(148, 140, 214, 34, "四轮差速共轴传感布局", fill="#EEF6F6", stroke="#2C6E6E", sw=1.3, rx=4, text_color="#1D4E4E"))
    els.append(box(418, 140, 214, 34, "三维工程图与URDF建模", fill="#EEF6F6", stroke="#2C6E6E", sw=1.3, rx=4, text_color="#1D4E4E"))
    els.append(line_arrow(362, 157, 418, 157, "#2C6E6E", 1.3, "arr_teal"))

    # Stage 3: 3 parallel pillars
    p_xs = [20, 274, 528]
    pw = 232
    py, ph = 228, 252

    els.append(path_arrow(f"M 390 190 L 390 204 L {p_xs[0]+pw/2} 204 L {p_xs[0]+pw/2} {py-10}", "#4A5568", 1.3, "arr_slate"))
    els.append(line_arrow(390, 204, 390, py - 10, "#4A5568", 1.3, "arr_slate"))
    els.append(path_arrow(f"M 390 204 L {p_xs[2]+pw/2} 204 L {p_xs[2]+pw/2} {py-10}", "#4A5568", 1.3, "arr_slate"))

    pillars = [
        {
            "title": "3A. 多源感知与定位", "pw_pill": 148,
            "bg": "#F7F9FC", "border": "#B8C9DF", "fill": "#F0F5FA",
            "stroke": "#2B4C7E", "text": "#1A365D", "arr": "arr_blue",
            "items": [
                "低视角目标检测微调",
                "边缘端BPU量化部署",
                "轻量化抗遮挡目标跟踪",
                "双目-雷达互补定位滤波",
            ],
        },
        {
            "title": "3B. 无图建图与引导", "pw_pill": 148,
            "bg": "#F5FAFA", "border": "#B2D3D3", "fill": "#EEF6F6",
            "stroke": "#2C6E6E", "text": "#1D4E4E", "arr": "arr_teal",
            "items": [
                "轮速与IMU融合里程计",
                "目标点云剥离局部建图",
                "局部膨胀代价地图构建",
                "odom动态历史足迹引导",
            ],
        },
        {
            "title": "3C. 跟随控制与执行", "pw_pill": 148,
            "bg": "#F7F8FA", "border": "#C5CCD6", "fill": "#F2F4F7",
            "stroke": "#475569", "text": "#1E293B", "arr": "arr_slate",
            "items": [
                "障碍密度自适应DWA",
                "遮挡与拐角多状态恢复",
                "IMU与编码器双闭环控制",
                "四轮差速底盘运动执行",
            ],
        },
    ]

    bw, bh = 196, 34
    box_ys = [260, 314, 368, 422]
    for idx, p in enumerate(pillars):
        px = p_xs[idx]
        bx = px + (pw - bw) / 2
        els.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="6" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="1.1" stroke-dasharray="5,3"/>')
        pill_x = px + (pw - p["pw_pill"]) / 2
        els.append(box(pill_x, py - 10, p["pw_pill"], 20, p["title"], fill=p["stroke"], stroke=p["stroke"], sw=1, rx=10, text_color="#ffffff", font_size=11, font_weight=600))
        for j, lbl in enumerate(p["items"]):
            by = box_ys[j]
            els.append(box(bx, by, bw, bh, lbl, fill=p["fill"], stroke=p["stroke"], sw=1.3, rx=4, text_color=p["text"], font_size=12))
            if j < 3:
                els.append(line_arrow(bx + bw / 2, by + bh, bx + bw / 2, box_ys[j + 1], p["stroke"], 1.3, p["arr"]))

    # Cross-pillar handoffs
    ax_r = p_xs[0] + (pw + bw) / 2
    bx_l = p_xs[1] + (pw - bw) / 2
    mid_ab = (ax_r + bx_l) / 2
    els.append(path_arrow(
        f"M {ax_r} {box_ys[3]+bh/2} L {mid_ab} {box_ys[3]+bh/2} L {mid_ab} {box_ys[1]+bh/2} L {bx_l} {box_ys[1]+bh/2}",
        "#2B4C7E", 1.25, "arr_blue", "4,2"
    ))

    bx_r = p_xs[1] + (pw + bw) / 2
    cx_l = p_xs[2] + (pw - bw) / 2
    mid_bc = (bx_r + cx_l) / 2
    els.append(path_arrow(
        f"M {bx_r} {box_ys[3]+bh/2} L {mid_bc} {box_ys[3]+bh/2} L {mid_bc} {box_ys[0]+bh/2} L {cx_l} {box_ys[0]+bh/2}",
        "#2C6E6E", 1.25, "arr_teal", "4,2"
    ))

    # Stage 4
    p4_y, p4_h = 516, 78
    els.append(f'<rect x="20" y="{p4_y}" width="740" height="{p4_h}" rx="6" fill="#F7F9FC" stroke="#B8C9DF" stroke-width="1.1" stroke-dasharray="5,3"/>')
    els.append(box(325, p4_y - 10, 130, 20, "4. 仿真与实车验证", fill="#2B4C7E", stroke="#2B4C7E", sw=1, rx=10, text_color="#ffffff", font_size=11, font_weight=600))

    p4_xs = [48, 292, 536]
    p4_bw = 196
    p4_by = p4_y + 24
    for i, lbl in enumerate(["Gazebo多工况仿真验证", "复杂室内外实车测试", "指标评估与论文撰写"]):
        els.append(box(p4_xs[i], p4_by, p4_bw, bh, lbl, fill="#F0F5FA", stroke="#2B4C7E", sw=1.3, rx=4, text_color="#1A365D", font_size=12))
        if i < 2:
            els.append(line_arrow(p4_xs[i] + p4_bw, p4_by + bh / 2, p4_xs[i + 1], p4_by + bh / 2, "#2B4C7E", 1.3, "arr_blue"))

    els.append(line_arrow(p_xs[0] + pw / 2, py + ph, p_xs[0] + pw / 2, p4_y, "#4A5568", 1.3, "arr_slate"))
    els.append(line_arrow(p_xs[1] + pw / 2, py + ph, p_xs[1] + pw / 2, p4_y - 10, "#4A5568", 1.3, "arr_slate"))
    els.append(line_arrow(p_xs[2] + pw / 2, py + ph, p_xs[2] + pw / 2, p4_y, "#4A5568", 1.3, "arr_slate"))

    return svg_wrap(W, H, defs, "\n".join(els))


# ==============================================================================
# 图 2-2：无图自主跟随系统软硬件闭环数据流图（开题合理抽象粒度、零交叉）
# ==============================================================================
def build_fig2_2():
    W, H = 1094, 412
    defs = "\n".join([
        arrow_marker("arr", "#1E3A5F", 7),
        arrow_marker("arr_teal", "#2C6E6E", 7),
        arrow_marker("arr_fb", "#475569", 7),
    ])
    els = []

    FY, FH = 24, 308  # y=24..332

    # 1. 多源传感层 (x=18..198, w=180)
    els.append(f'<rect x="18" y="{FY}" width="180" height="{FH}" rx="6" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="5,3"/>')
    els.append(box(34, 14, 92, 20, "多源传感层", fill="#334155", stroke="#334155", sw=1, rx=10, text_color="#ffffff", font_size=11, font_weight=600))

    sx, s_bw, s_bh = 34, 148, 36
    sy_cam, sy_lid, sy_imu = 72, 162, 252
    els.append(box(sx, sy_cam, s_bw, s_bh, "仰角双目深度相机", fill="#FFFFFF", stroke="#334155", sw=1.25, rx=4, font_size=12))
    els.append(box(sx, sy_lid, s_bw, s_bh, "二维激光雷达", fill="#FFFFFF", stroke="#334155", sw=1.25, rx=4, font_size=12))
    els.append(box(sx, sy_imu, s_bw, s_bh, "轮式编码器与板载IMU", fill="#FFFFFF", stroke="#334155", sw=1.25, rx=4, font_size=11.5))

    # 2. RDK X5 (BPU | CPU) (x=270..846, w=576)
    els.append(f'<rect x="270" y="{FY}" width="576" height="{FH}" rx="6" fill="#F4F8FC" stroke="#2B4C7E" stroke-width="1.2" stroke-dasharray="5,3"/>')
    els.append(box(286, 14, 156, 20, "RDK X5 (BPU | CPU)", fill="#1E3A5F", stroke="#1E3A5F", sw=1, rx=10, text_color="#ffffff", font_size=11, font_weight=600))

    # BPU frame
    els.append('<rect x="284" y="44" width="156" height="76" rx="4" fill="#EAF2FB" stroke="#7AA2D4" stroke-width="1.05"/>')
    els.append('<text x="362" y="59" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1E3A5F">BPU 视觉推理加速</text>')
    els.append(box(294, 72, 136, 36, "轻量目标检测", fill="#FFFFFF", stroke="#1E3A5F", sw=1.25, rx=4, font_size=12, font_weight=600))

    # CPU frame
    els.append('<rect x="456" y="44" width="376" height="270" rx="4" fill="#F1F8F7" stroke="#85B8B8" stroke-width="1.05"/>')
    els.append('<text x="644" y="59" text-anchor="middle" font-size="10.5" font-weight="600" fill="#1D4E4E">多核 CPU · ROS 2 融合建图与规划控制</text>')

    cx_l, c_bw = 470, 160
    els.append(box(cx_l, sy_cam, c_bw, s_bh, "目标跟踪与融合定位", fill="#FFFFFF", stroke="#2C6E6E", sw=1.25, rx=4, font_size=12))
    els.append(box(cx_l, sy_lid, c_bw, s_bh, "目标剥离局部代价图", fill="#FFFFFF", stroke="#2C6E6E", sw=1.25, rx=4, font_size=12))
    els.append(box(cx_l, sy_imu, c_bw, s_bh, "EKF定位与足迹队列", fill="#FFFFFF", stroke="#2C6E6E", sw=1.25, rx=4, font_size=12))

    dwa_x, dwa_y, dwa_w, dwa_h = 680, 205, 138, 40  # mid y = 225
    els.append(box(dwa_x, dwa_y, dwa_w, dwa_h, "自适应DWA与状态机", fill="#FFFFFF", stroke="#2C6E6E", sw=1.35, rx=4, text_color="#1D4E4E", font_size=12, font_weight=600))

    # 3. STM32 底层执行层 (x=912..1076, w=164)
    els.append(f'<rect x="912" y="{FY}" width="164" height="{FH}" rx="6" fill="#F8FAFC" stroke="#475569" stroke-width="1.2" stroke-dasharray="5,3"/>')
    els.append(box(926, 14, 126, 20, "STM32 底层执行层", fill="#475569", stroke="#475569", sw=1, rx=10, text_color="#ffffff", font_size=11, font_weight=600))
    els.append('<text x="994" y="191" text-anchor="middle" font-size="10.5" font-weight="600" fill="#475569">底盘运动双闭环</text>')
    els.append(box(924, 207, 140, 36, "IMU-编码器双闭环", fill="#FFFFFF", stroke="#475569", sw=1.25, rx=4, font_size=12))  # mid y = 225
    els.append(box(924, 281, 140, 36, "四轮差速驱动电机", fill="#F1F5F9", stroke="#334155", sw=1.3, rx=4, font_size=12, font_weight=600))

    # ---- Zero-Crossing Orthogonal Arrows ----
    # 1. Camera -> BPU -> CPU[0] (y=90)
    els.append(line_arrow(sx + s_bw, 90, 294, 90, "#1E3A5F", 1.3))
    els.append(label_pill(234, 90, "RGB-D", bg="#FFFFFF", color="#1E3A5F"))
    els.append(line_arrow(430, 90, cx_l, 90, "#1E3A5F", 1.3))

    # 2. Lidar -> CPU[1] (y=180) + upward branch below BPU into CPU[0] bottom (x=510, y=108)
    els.append(line_arrow(sx + s_bw, 180, cx_l, 180, "#1E3A5F", 1.3))
    els.append(path_arrow("M 294 180 L 294 138 L 510 138 L 510 108", "#1E3A5F", 1.2))
    els.append('<circle cx="294" cy="180" r="2.6" fill="#1E3A5F"/>')
    els.append(label_pill(234, 180, "2D点云", bg="#FFFFFF", color="#1E3A5F"))

    # 3. Enc/IMU -> CPU[2] (y=270) + upward branch into CPU[1] bottom-left (x=510, y=198)
    els.append(line_arrow(sx + s_bw, 270, cx_l, 270, "#1E3A5F", 1.3))
    els.append(path_arrow("M 362 270 L 362 224 L 510 224 L 510 198", "#1E3A5F", 1.2))
    els.append('<circle cx="362" cy="270" r="2.6" fill="#1E3A5F"/>')
    els.append(label_pill(234, 270, "轮速/IMU", bg="#FFFFFF", color="#1E3A5F"))

    # 4. CPU vertical sequential links (x=572)
    els.append(line_arrow(572, 108, 572, 162, "#2C6E6E", 1.3, "arr_teal"))
    els.append(line_arrow(572, 198, 572, 252, "#2C6E6E", 1.3, "arr_teal"))

    # 5. CPU[1] & CPU[2] -> DWA/FSM
    els.append(path_arrow("M 630 180 L 656 180 L 656 215 L 680 215", "#2C6E6E", 1.3, "arr_teal"))
    els.append(label_pill(656, 164, "局部代价", bg="#F1F8F7", color="#1D4E4E"))

    els.append(path_arrow("M 630 270 L 656 270 L 656 235 L 680 235", "#2C6E6E", 1.3, "arr_teal"))
    els.append(label_pill(656, 286, "历史足迹", bg="#F1F8F7", color="#1D4E4E"))

    # 6. DWA/FSM -> STM32 (y=225)
    els.append(line_arrow(dwa_x + dwa_w, 225, 924, 225, "#1E3A5F", 1.35))
    els.append(label_pill(879, 225, "(v*, ω*)", bg="#FFFFFF", color="#1E3A5F", border="#CBD5E1"))

    # 7. STM32 -> Motors (y=243..281)
    els.append(line_arrow(994, 243, 994, 281, "#1E3A5F", 1.35))
    els.append(label_pill(994, 262, "PWM", bg="#F8FAFC", color="#1E3A5F"))

    # 8. Bottom mechanical feedback loop straight into 轮式编码器与板载IMU bottom (x=108, y=288)
    els.append(path_arrow("M 994 317 L 994 366 L 108 366 L 108 288", "#475569", 1.25, "arr_fb", "5,3"))
    els.append(label_pill(550, 366, "底盘运动闭环反馈（编码器轮速与板载IMU角速度测量）", bg="#FFFFFF", color="#475569", border="#CBD5E1"))

    return svg_wrap(W, H, defs, "\n".join(els))


def autocrop_with_margin(png_path, margin=56):
    im = Image.open(png_path).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg)
    bbox = diff.getbbox()
    cropped = im.crop(bbox) if bbox else im
    nw = cropped.width + margin * 2
    nh = cropped.height + margin * 2
    out = Image.new("RGB", (nw, nh), (255, 255, 255))
    out.paste(cropped, (margin, margin))
    out.save(png_path, dpi=(300, 300))
    return out.size


def render_svg_to_png(svg_code, png_path):
    with tempfile.TemporaryDirectory() as tmpdir:
        html_path = os.path.join(tmpdir, "diagram.html")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(COMMON_HEAD + svg_code + COMMON_TAIL)
        url = "file:///" + html_path.replace("\\", "/")
        cmd = [
            EDGE_EXE,
            "--headless",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=2.5",
            "--window-size=1500,1200",
            f"--screenshot={png_path}",
            url,
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return autocrop_with_margin(png_path, margin=56)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    jobs = [
        ("图2-1_总体研究技术路线图.png", build_fig2_1),
        ("图2-2_无图自主跟随系统软硬件闭环数据流图.png", build_fig2_2),
    ]
    for fname, fn in jobs:
        out_path = os.path.join(OUT_DIR, fname)
        w, h = render_svg_to_png(fn(), out_path)
        print(f"Rendered {fname}: {w}x{h} px (300 DPI)")


if __name__ == "__main__":
    main()
