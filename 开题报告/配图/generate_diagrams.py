# -*- coding: utf-8 -*-
"""
生成开题报告高清矢量级工程框图（HTML5 + SVG + Edge Headless 2.5x, 300 DPI）：
1. 图2-1_总体研究技术路线图.png（对齐 v2.3 冻结版：师兄 6 阶段主线 + 双核心研究重点 + 反馈闭环）
2. 图2-2_无图自主跟随系统软硬件闭环数据流图.png（对齐 v2.3 冻结版：零删点双通道 Nav2 + 唯一 TF 源 + 三层失联保护）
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


def box(x, y, w, h, label, sublabel="", fill="#ffffff", stroke="#111111", sw=1.25, rx=4,
        text_color="#111111", sub_color="#475569", font_size=12.5, sub_size=10.2, font_weight=600):
    cx = x + w / 2
    out = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" ry="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    ]
    if sublabel:
        cy1 = y + h * 0.36
        cy2 = y + h * 0.72
        out.append(
            f'<text x="{cx:.1f}" y="{cy1:.1f}" text-anchor="middle" dominant-baseline="central" '
            f'font-size="{font_size}" font-weight="{font_weight}" fill="{text_color}">{label}</text>'
        )
        out.append(
            f'<text x="{cx:.1f}" y="{cy2:.1f}" text-anchor="middle" dominant-baseline="central" '
            f'font-size="{sub_size}" font-weight="400" fill="{sub_color}">{sublabel}</text>'
        )
    else:
        cy = y + h / 2 + 0.5
        out.append(
            f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle" dominant-baseline="central" '
            f'font-size="{font_size}" font-weight="{font_weight}" fill="{text_color}">{label}</text>'
        )
    return "\n".join(out)


def line_arrow(x1, y1, x2, y2, color="#1a1a1a", sw=1.25, marker="arr", dash=""):
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    m_attr = f' marker-end="url(#{marker})"' if marker else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"{dash_attr}{m_attr}/>'


def path_arrow(d, color="#1a1a1a", sw=1.25, marker="arr", dash=""):
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    m_attr = f' marker-end="url(#{marker})"' if marker else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"{dash_attr}{m_attr}/>'


def label_pill(x, y, text, bg="#ffffff", color="#333333", font_size=10.5, pad_x=5, pad_y=2, border=None, font_weight=500):
    w = sum(11.0 if ord(c) > 127 else 6.2 for c in text) + pad_x * 2
    h = font_size + pad_y * 2 + 2
    b_attr = f' stroke="{border}" stroke-width="0.8"' if border else ""
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.5" fill="{bg}"{b_attr}/>\n'
        f'<text x="{x}" y="{y+0.5}" text-anchor="middle" dominant-baseline="central" '
        f'font-size="{font_size}" font-weight="{font_weight}" fill="{color}">{text}</text>'
    )


# ==============================================================================
# 图 2-1：课题总体研究技术路线图（6 阶段主线 + 双核心研究重点 + 反馈闭环）
# ==============================================================================
def build_fig2_1():
    W, H = 910, 742
    defs = "\n".join([
        arrow_marker("arr_blue", "#2B4C7E", 7),
        arrow_marker("arr_teal", "#2C6E6E", 7),
        arrow_marker("arr_amber", "#B45309", 7),
        arrow_marker("arr_slate", "#475569", 7),
    ])
    els = []

    stages = [
        {
            "tag": "阶段 1 · 总体方案设计",
            "tag_w": 176,
            "bg": "#F7F9FC", "border": "#B8C9DF", "fill": "#EFF4FA",
            "stroke": "#2B4C7E", "text": "#1A365D", "arr": "arr_blue", "focus": False,
            "items": [
                ("任务需求与指标界定", "无信标 · 无图 · 约束三列表"),
                ("整车构型与硬件选型", "成熟四轮差速 · 算力与传感核验"),
                ("前置安全验收门禁", "串口协议核对 · 架空轮失联停机"),
            ],
        },
        {
            "tag": "阶段 2 · 机械结构设计",
            "tag_w": 176,
            "bg": "#F4FAFA", "border": "#B2D3D3", "fill": "#EBF5F5",
            "stroke": "#2C6E6E", "text": "#1D4E4E", "arr": "arr_teal", "focus": False,
            "items": [
                ("动力扭矩与尺寸链校核", "轮速牵引核算 · 实物包络反算"),
                ("上层结构建模与有限元", "承载板/雷达座/相机架静力校核"),
                ("实测 URDF/Xacro 建模", "实测轮距轴距质量 · 仿真导入"),
            ],
        },
        {
            "tag": "阶段 3 · 传感器布置优化【研究重点一】",
            "tag_w": 272,
            "bg": "#FFFBF2", "border": "#E5B45C", "fill": "#FEF4DC",
            "stroke": "#B45309", "text": "#78350F", "arr": "arr_amber", "focus": True,
            "items": [
                ("视场与盲区几何建模", "光心高度 · 俯仰角 · 支架遮挡角"),
                ("可装角度仿真与实车对照", "对比盲区 · 深度质量 · 检出中断"),
                ("外参标定与唯一静态 TF", "墙面/靶标标定 · 禁用重复发布"),
            ],
        },
        {
            "tag": "阶段 4 · 动态目标跟随算法改进【研究重点二】",
            "tag_w": 302,
            "bg": "#FFFBF2", "border": "#E5B45C", "fill": "#FEF4DC",
            "stroke": "#B45309", "text": "#78350F", "arr": "arr_amber", "focus": True,
            "items": [
                ("多源感知基线冻结", "轻量检测跟踪 · 双目雷达门控"),
                ("历史轨迹参考生成", "弧长回退 vs 水平直距 · 迟滞更新"),
                ("多态丢失恢复策略", "短时预测→减速→慢旋→安全停"),
            ],
        },
        {
            "tag": "阶段 5 · 自主跟随控制（成熟集成）",
            "tag_w": 244,
            "bg": "#F4FAFA", "border": "#B2D3D3", "fill": "#EBF5F5",
            "stroke": "#2C6E6E", "text": "#1D4E4E", "arr": "arr_teal", "focus": False,
            "items": [
                ("唯一 EKF 局部里程计", "融合编码器与 IMU · 禁用全局图"),
                ("滚动代价图与控制器", "原始 /scan 禁删点 · DWB / RPP"),
                ("独立安全监控与看门狗", "CollisionMonitor · 三层断联停车"),
            ],
        },
        {
            "tag": "阶段 6 · 仿真与实车分级验证",
            "tag_w": 212,
            "bg": "#F7F9FC", "border": "#B8C9DF", "fill": "#EFF4FA",
            "stroke": "#2B4C7E", "text": "#1A365D", "arr": "arr_blue", "focus": False,
            "items": [
                ("实验 B 与实验 A 对照", "冻结感知基线 → 优选布置构型"),
                ("实验 C 轨迹规则对照", "直道/变速/90°弯道 · 双口径评测"),
                ("实验 D 整车闭环验收", "独立真值统计 · 指标核验成文"),
            ],
        },
    ]

    container_x, container_w = 24, 756
    stage_h = 84
    gap = 34
    y0 = 26

    bw, bh = 216, 46
    b_xs = [46, 294, 542]

    stage_mids = []
    for idx, st in enumerate(stages):
        sy = y0 + idx * (stage_h + gap)
        stage_mids.append(sy + stage_h / 2)
        dash = "" if st["focus"] else "5,3"
        sw_outer = 1.55 if st["focus"] else 1.15
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        els.append(
            f'<rect x="{container_x}" y="{sy}" width="{container_w}" height="{stage_h}" rx="7" '
            f'fill="{st["bg"]}" stroke="{st["border"]}" stroke-width="{sw_outer}"{dash_attr}/>'
        )
        # Stage pill header centered on top edge
        pill_x = container_x + 18
        els.append(
            box(pill_x, sy - 11, st["tag_w"], 22, st["tag"],
                fill=st["stroke"], stroke=st["stroke"], sw=1, rx=11,
                text_color="#ffffff", font_size=11.2, font_weight=600)
        )
        # 3 sub-boxes
        by = sy + 24
        for j, (t1, t2) in enumerate(st["items"]):
            els.append(
                box(b_xs[j], by, bw, bh, t1, sublabel=t2,
                    fill=st["fill"], stroke=st["stroke"], sw=1.25, rx=4.5,
                    text_color=st["text"], sub_color="#475569",
                    font_size=12, sub_size=9.8, font_weight=600)
            )
            if j < 2:
                els.append(line_arrow(b_xs[j] + bw, by + bh / 2, b_xs[j + 1], by + bh / 2, st["stroke"], 1.3, st["arr"]))

        # Vertical arrow to next stage
        if idx < len(stages) - 1:
            nx = container_x + container_w / 2
            els.append(line_arrow(nx, sy + stage_h, nx, sy + stage_h + gap, "#475569", 1.4, "arr_slate"))

    # Right-side feedback loops (clean, zero overlap)
    # 1. Stage 3 -> Stage 2 (尺寸链反馈修正支架)
    y_s3 = stage_mids[2]
    y_s2 = stage_mids[1]
    rx1 = 816
    els.append(path_arrow(
        f"M {container_x + container_w} {y_s3} L {rx1} {y_s3} L {rx1} {y_s2} L {container_x + container_w} {y_s2}",
        "#B45309", 1.35, "arr_amber", "5,3"
    ))
    els.append(label_pill(rx1, (y_s2 + y_s3) / 2, "尺寸链反馈", bg="#FFFBF2", color="#92400E", font_size=10, border="#E5B45C"))

    # 2. Stage 6 -> Stage 4 (实测误差反馈标定)
    y_s6 = stage_mids[5]
    y_s4 = stage_mids[3]
    rx2 = 858
    els.append(path_arrow(
        f"M {container_x + container_w} {y_s6} L {rx2} {y_s6} L {rx2} {y_s4} L {container_x + container_w} {y_s4}",
        "#2B4C7E", 1.35, "arr_blue", "5,3"
    ))
    els.append(label_pill(rx2, (y_s4 + y_s6) / 2, "实测误差反馈", bg="#F7F9FC", color="#1A365D", font_size=10, border="#B8C9DF"))

    # Bottom subtle legend
    ly = y0 + 6 * stage_h + 5 * gap + 18
    els.append('<rect x="24" y="' + str(ly - 8) + '" width="14" height="14" rx="3" fill="#FEF4DC" stroke="#B45309" stroke-width="1.3"/>')
    els.append(f'<text x="46" y="{ly}" dominant-baseline="central" font-size="10.8" fill="#475569">琥珀高亮实框标示本课题两大核心研究重点（结构—感知耦合优化、历史轨迹参考下的跟随控制）；其余阶段采用成熟工程集成。</text>')

    return svg_wrap(W, H, defs, "\n".join(els))


# ==============================================================================
# 图 2-2：无图自主跟随系统软硬件闭环数据流图（零删点双通道 Nav2 + 三层失联保护）
# ==============================================================================
def build_fig2_2():
    W, H = 1212, 464
    defs = "\n".join([
        arrow_marker("arr_blue", "#1E3A5F", 7),
        arrow_marker("arr_teal", "#2C6E6E", 7),
        arrow_marker("arr_amber", "#B45309", 7),
        arrow_marker("arr_red", "#B91C1C", 7),
        arrow_marker("arr_fb", "#475569", 7),
    ])
    els = []

    FY, FH = 28, 350  # y = 28..378

    # ---------- Column 1: 传感与外参输入层 (x=16..210) ----------
    els.append(f'<rect x="16" y="{FY}" width="194" height="{FH}" rx="6" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="5,3"/>')
    els.append(box(32, 17, 130, 22, "传感与外参输入层", fill="#334155", stroke="#334155", sw=1, rx=11, text_color="#ffffff", font_size=11, font_weight=600))

    sx, sw_box = 30, 166
    els.append(box(sx, 58, sw_box, 46, "仰角 RGB-D 相机", "对齐 RGB / Depth / CameraInfo", fill="#FFFFFF", stroke="#334155", sw=1.25, rx=4.5, font_size=12, sub_size=9.4))
    els.append(box(sx, 152, sw_box, 46, "2D 激光雷达", "原始未删点 /scan", fill="#FFFFFF", stroke="#B91C1C", sw=1.3, rx=4.5, text_color="#7F1D1D", sub_color="#991B1B", font_size=12, sub_size=9.6))
    els.append(box(sx, 250, sw_box, 46, "编码器与板载 IMU", "/odom + /imu/data_raw", fill="#FFFFFF", stroke="#334155", sw=1.25, rx=4.5, font_size=12, sub_size=9.4))
    els.append(box(sx, 316, sw_box, 42, "唯一静态 TF 源", "robot_state_publisher (URDF)", fill="#EFF6FF", stroke="#2B4C7E", sw=1.2, rx=4.5, text_color="#1E3A5F", sub_color="#334155", font_size=11.5, sub_size=9.2))

    # ---------- Column 2: 上位机 ROS 2 逻辑链路 (x=274..920) ----------
    els.append(f'<rect x="274" y="{FY}" width="646" height="{FH}" rx="6" fill="#F4F8FC" stroke="#2B4C7E" stroke-width="1.25" stroke-dasharray="5,3"/>')
    els.append(box(290, 17, 252, 22, "上位机 ROS 2 逻辑链路（边缘计算平台）", fill="#1E3A5F", stroke="#1E3A5F", sw=1, rx=11, text_color="#ffffff", font_size=11, font_weight=600))

    # Row 1: Perception baseline -> History trajectory manager (Focus 2)
    els.append(box(294, 58, 186, 46, "目标状态估计基线", "轻量检测跟踪 · 门控融合", fill="#FFFFFF", stroke="#2B4C7E", sw=1.3, rx=4.5, text_color="#1A365D", font_size=12, sub_size=9.6))
    els.append(box(526, 58, 182, 46, "历史轨迹参考【重点二】", "弧长/直距截断 · 迟滞与死区回差", fill="#FEF4DC", stroke="#B45309", sw=1.5, rx=4.5, text_color="#78350F", sub_color="#92400E", font_size=11.6, sub_size=9.1))

    # Row 2: Nav2 local controller + Independent collision monitor
    els.append(box(526, 152, 182, 46, "Nav2 局部跟随控制", "原始扫描代价图 · DWB / RPP", fill="#EBF5F5", stroke="#2C6E6E", sw=1.35, rx=4.5, text_color="#1D4E4E", font_size=11.8, sub_size=9.3))
    els.append('<rect x="782" y="142" width="124" height="68" rx="5" fill="#FFF5F5" stroke="#B91C1C" stroke-width="1.5"/>')
    els.append('<text x="844" y="160" text-anchor="middle" dominant-baseline="central" font-size="11.8" font-weight="700" fill="#991B1B">独立硬安全层</text>')
    els.append('<text x="844" y="178" text-anchor="middle" dominant-baseline="central" font-size="9.5" font-weight="500" fill="#7F1D1D">CollisionMonitor</text>')
    els.append('<text x="844" y="195" text-anchor="middle" dominant-baseline="central" font-size="9.5" font-weight="500" fill="#7F1D1D">+ 独立定时看门狗</text>')

    # Row 3: Unique EKF + TF2 Bus
    els.append(box(294, 250, 186, 46, "唯一 EKF 局部里程计", "odom_combined → base", fill="#EBF5F5", stroke="#2C6E6E", sw=1.3, rx=4.5, text_color="#1D4E4E", font_size=12, sub_size=9.6))
    els.append(box(526, 250, 380, 46, "唯一 TF2 坐标树广播（无全局 map）", "统一向感知/轨迹/导航/安全层提供时间对齐坐标变换", fill="#EFF6FF", stroke="#2B4C7E", sw=1.2, rx=4.5, text_color="#1E3A5F", sub_color="#334155", font_size=11.6, sub_size=9.4))

    # Security rule banner inside upper host
    els.append('<rect x="294" y="316" width="612" height="42" rx="4.5" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.05" stroke-dasharray="4,2"/>')
    els.append('<text x="600" y="337" text-anchor="middle" dominant-baseline="central" font-size="10.4" font-weight="500" fill="#334155">安全红线：原始 /scan 严禁删点 · 搜索状态不可旁路硬安全层 · 唯一静态与里程计 TF 发布源</text>')

    # ---------- Column 3: 底盘执行与物理兜底层 (x=982..1166) ----------
    els.append(f'<rect x="982" y="{FY}" width="184" height="{FH}" rx="6" fill="#F8FAFC" stroke="#475569" stroke-width="1.2" stroke-dasharray="5,3"/>')
    els.append(box(996, 17, 152, 22, "底盘执行与物理兜底层", fill="#475569", stroke="#475569", sw=1, rx=11, text_color="#ffffff", font_size=11, font_weight=600))

    bx = 996
    bw_r = 156
    els.append(box(bx, 150, bw_r, 52, "底盘主控板（C30D）", "成熟底层驱动 · 串口超时清零", fill="#FFFFFF", stroke="#475569", sw=1.3, rx=4.5, text_color="#1E293B", font_size=11.6, sub_size=9.3))
    els.append(box(bx, 250, bw_r, 46, "四轮差速驱动电机", "差速运动执行", fill="#F1F5F9", stroke="#334155", sw=1.35, rx=4.5, font_size=12, sub_size=9.6))
    els.append(box(bx, 316, bw_r, 42, "硬件 / 无线急停开关", "动力干路物理断电兜底", fill="#FFF5F5", stroke="#B91C1C", sw=1.25, rx=4.5, text_color="#991B1B", sub_color="#7F1D1D", font_size=11.4, sub_size=9.2))

    # ==================== ZERO-CROSSING ORTHOGONAL ARROWS ====================
    # 1. Camera -> Target Estimator -> History Path Manager (y=81)
    els.append(line_arrow(sx + sw_box, 81, 294, 81, "#1E3A5F", 1.35, "arr_blue"))
    els.append(label_pill(245, 81, "RGB-D", bg="#FFFFFF", color="#1E3A5F", font_size=10))
    els.append(line_arrow(480, 81, 526, 81, "#B45309", 1.35, "arr_amber"))
    els.append(label_pill(503, 66, "target", bg="#F4F8FC", color="#92400E", font_size=9.4))

    # 2. History Path Manager -> Nav2 Controller (vertical at x=617)
    els.append(line_arrow(617, 104, 617, 152, "#B45309", 1.4, "arr_amber"))
    els.append(label_pill(617, 128, "FollowPath Action", bg="#F4F8FC", color="#92400E", font_size=9.8, border="#E5B45C"))

    # 3. 2D LiDAR raw /scan (y=175) -> branches cleanly with ZERO crossing:
    els.append(line_arrow(sx + sw_box, 175, 526, 175, "#B91C1C", 1.4, "arr_red"))
    els.append(label_pill(245, 175, "原始/scan", bg="#FFFFFF", color="#991B1B", font_size=9.8, border="#FECACA"))
    els.append(path_arrow("M 387 175 L 387 104", "#1E3A5F", 1.25, "arr_blue"))
    els.append('<circle cx="387" cy="175" r="2.7" fill="#B91C1C"/>')
    els.append(label_pill(387, 134, "扇区测距", bg="#F4F8FC", color="#1E3A5F", font_size=9.6))

    els.append(path_arrow("M 498 175 L 498 228 L 844 228 L 844 210", "#B91C1C", 1.45, "arr_red"))
    els.append('<circle cx="498" cy="175" r="2.7" fill="#B91C1C"/>')
    els.append(label_pill(674, 228, "原始 /scan 直通安全层（严禁删点）", bg="#FFF5F5", color="#991B1B", font_size=9.8, border="#FCA5A5", font_weight=600))

    # 4. Nav2 Controller -> Hard Safety Layer (y=175, wide 74px channel!)
    els.append(line_arrow(708, 175, 782, 175, "#2C6E6E", 1.4, "arr_teal"))
    els.append(label_pill(744, 159, "cmd_vel_nav", bg="#F4F8FC", color="#1D4E4E", font_size=9.0))

    # 5. Hard Safety Layer -> Chassis Board (y=176)
    els.append(line_arrow(906, 176, bx, 176, "#B91C1C", 1.45, "arr_red"))
    els.append(label_pill(950, 176, "/cmd_vel", bg="#FFFFFF", color="#991B1B", font_size=10, border="#FECACA", font_weight=600))

    # 6. Enc/IMU -> EKF -> TF2 Broadcast (y=273)
    els.append(line_arrow(sx + sw_box, 273, 294, 273, "#2C6E6E", 1.35, "arr_teal"))
    els.append(label_pill(245, 273, "轮速/IMU", bg="#FFFFFF", color="#1D4E4E", font_size=9.8))
    els.append(line_arrow(480, 273, 526, 273, "#2C6E6E", 1.35, "arr_teal"))

    # 7. Unique Static TF -> TF2 Broadcast
    els.append(path_arrow("M 196 337 L 245 337 L 245 307 L 600 307 L 600 296", "#2B4C7E", 1.25, "arr_blue", "4,2"))
    els.append(label_pill(420, 307, "唯一静态外参 TF", bg="#F4F8FC", color="#1E3A5F", font_size=9.4))

    # 8. Chassis Board -> Motors (x=1074) & E-Stop -> Motors
    els.append(line_arrow(1074, 202, 1074, 250, "#334155", 1.4, "arr_fb"))
    els.append(label_pill(1074, 226, "PWM", bg="#F8FAFC", color="#334155", font_size=9.8))
    els.append(line_arrow(1074, 316, 1074, 296, "#B91C1C", 1.3, "arr_red", "3,2"))

    # 9. Bottom mechanical feedback loop (Motors -> Enc/IMU at y=420)
    els.append(path_arrow("M 1152 273 L 1188 273 L 1188 420 L 6 420 L 6 273 L 30 273", "#475569", 1.3, "arr_fb", "5,3"))
    els.append(label_pill(598, 420, "底盘物理运动反馈（四轮编码器实测轮速与板载 IMU 惯性测量）", bg="#FFFFFF", color="#475569", font_size=10.5, border="#CBD5E1"))

    return svg_wrap(W, H, defs, "\n".join(els))


def autocrop_with_margin(png_path, margin=52):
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


def render_svg_to_png(svg_code, png_path, win_w=1600, win_h=1400):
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
            f"--window-size={win_w},{win_h}",
            f"--screenshot={png_path}",
            url,
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return autocrop_with_margin(png_path, margin=52)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    jobs = [
        ("图2-1_总体研究技术路线图.png", build_fig2_1, 1400, 1400),
        ("图2-2_无图自主跟随系统软硬件闭环数据流图.png", build_fig2_2, 1600, 1000),
    ]
    for fname, fn, ww, wh in jobs:
        out_path = os.path.join(OUT_DIR, fname)
        w, h = render_svg_to_png(fn(), out_path, ww, wh)
        print(f"Rendered {fname}: {w}x{h} px (300 DPI)")


if __name__ == "__main__":
    main()
