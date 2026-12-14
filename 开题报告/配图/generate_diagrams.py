# -*- coding: utf-8 -*-
"""
生成开题报告高清矢量级工程框图（HTML5 + SVG + Edge Headless 2.5x, 300 DPI）：
1. 图2-1_总体研究技术路线图.png（对齐 v3.2 / 修订四稿：六阶段主线 + 两项研究重点 + 反馈闭环）
2. 图2-2_无图自主跟随系统软硬件闭环数据流图.png（对齐 v3.2：统一参考点 + 唯一EKF关底盘TF + /scan直监防fail-open + 正常STOP/故障分态唯一/cmd_vel出口 + 急停滑行标注）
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
    w = sum((font_size * 1.02) if ord(c) > 127 else (font_size * 0.58) for c in text) + pad_x * 2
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
    W, H = 920, 742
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
                ("任务边界与主口径界定", "装配外廓约束 · 跟距唯一主口径"),
                ("硬件选型与接口核验", "RDK X5已定 · 底盘/传感待冻结"),
                ("前置安全与制动标定", "架空轮门禁 · 制动/急停滑行测绘"),
            ],
        },
        {
            "tag": "阶段 2 · 机械结构设计",
            "tag_w": 176,
            "bg": "#F4FAFA", "border": "#B2D3D3", "fill": "#EBF5F5",
            "stroke": "#2C6E6E", "text": "#1D4E4E", "arr": "arr_teal", "focus": False,
            "items": [
                ("装配态总装与旋转包络", "266×206×193硬约束 · 右手系核验"),
                ("自研件工程图与校核", "可加工图纸 · 强度与可复现FEA"),
                ("实测 URDF/Xacro 建模", "实测几何与质量 · Gazebo导入"),
            ],
        },
        {
            "tag": "阶段 3 · 传感器布置优化【研究重点一】",
            "tag_w": 274,
            "bg": "#FFFBF2", "border": "#E5B45C", "fill": "#FEF4DC",
            "stroke": "#B45309", "text": "#78350F", "arr": "arr_amber", "focus": True,
            "items": [
                ("视场与遮挡并集建模", "几何可见域 · 遮挡区间并集"),
                ("多构型仿真与实车对照", "预注册优选规则 · 检出中断量化"),
                ("逐构型外参与唯一 TF", "换构型重标定 · 唯一静态发布源"),
            ],
        },
        {
            "tag": "阶段 4 · 动态目标跟随算法改进【研究重点二】",
            "tag_w": 304,
            "bg": "#FFFBF2", "border": "#E5B45C", "fill": "#FEF4DC",
            "stroke": "#B45309", "text": "#78350F", "arr": "arr_amber", "focus": True,
            "items": [
                ("无信标定位基线冻结", "界面指定 · 同参考点RGB-D主定位"),
                ("历史轨迹双规则截断", "受管Action · 避障迟滞 · 弧长/直距"),
                ("目标丢失四阶段恢复", "外推→减速→慢旋→安全停机"),
            ],
        },
        {
            "tag": "阶段 5 · 自主跟随控制（成熟集成）",
            "tag_w": 246,
            "bg": "#F4FAFA", "border": "#B2D3D3", "fill": "#EBF5F5",
            "stroke": "#2C6E6E", "text": "#1D4E4E", "arr": "arr_teal", "focus": False,
            "items": [
                ("唯一 EKF 动态 TF", "底盘关TF · 编码器与IMU融合"),
                ("滚动代价图与单选控制", "原始/scan禁删 · 预试验单选冻结"),
                ("分态单一速度安全链", "碰撞监控→单调时钟仲裁→固件/急停"),
            ],
        },
        {
            "tag": "阶段 6 · 仿真与实车实验验证",
            "tag_w": 212,
            "bg": "#F7F9FC", "border": "#B8C9DF", "fill": "#EFF4FA",
            "stroke": "#2B4C7E", "text": "#1A365D", "arr": "arr_blue", "focus": False,
            "items": [
                ("实验 B 与实验 A 对照", "冻结定位基线 → 优选布置构型"),
                ("实验 C 轨迹规则对照", "C0/C1/C2 · 同参考点主辅评测"),
                ("实验 D 闭环与补充验证", "室内主测+封闭室外 · 跨试次统计"),
            ],
        },
    ]

    container_x, container_w = 24, 764
    stage_h = 84
    gap = 34
    y0 = 26

    bw, bh = 220, 46
    b_xs = [44, 296, 548]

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
        pill_x = container_x + 18
        els.append(
            box(pill_x, sy - 11, st["tag_w"], 22, st["tag"],
                fill=st["stroke"], stroke=st["stroke"], sw=1, rx=11,
                text_color="#ffffff", font_size=11.2, font_weight=600)
        )
        by = sy + 24
        for j, (t1, t2) in enumerate(st["items"]):
            els.append(
                box(b_xs[j], by, bw, bh, t1, sublabel=t2,
                    fill=st["fill"], stroke=st["stroke"], sw=1.25, rx=4.5,
                    text_color=st["text"], sub_color="#475569",
                    font_size=11.6, sub_size=9.3, font_weight=600)
            )
            if j < 2:
                els.append(line_arrow(b_xs[j] + bw, by + bh / 2, b_xs[j + 1], by + bh / 2, st["stroke"], 1.3, st["arr"]))

        if idx < len(stages) - 1:
            nx = container_x + container_w / 2
            els.append(line_arrow(nx, sy + stage_h, nx, sy + stage_h + gap, "#475569", 1.4, "arr_slate"))

    # Right-side feedback loops
    y_s3 = stage_mids[2]
    y_s2 = stage_mids[1]
    rx1 = 824
    els.append(path_arrow(
        f"M {container_x + container_w} {y_s3} L {rx1} {y_s3} L {rx1} {y_s2} L {container_x + container_w} {y_s2}",
        "#B45309", 1.35, "arr_amber", "5,3"
    ))
    els.append(label_pill(rx1, (y_s2 + y_s3) / 2, "尺寸链反馈", bg="#FFFBF2", color="#92400E", font_size=10, border="#E5B45C"))

    y_s6 = stage_mids[5]
    y_s4 = stage_mids[3]
    rx2 = 868
    els.append(path_arrow(
        f"M {container_x + container_w} {y_s6} L {rx2} {y_s6} L {rx2} {y_s4} L {container_x + container_w} {y_s4}",
        "#2B4C7E", 1.35, "arr_blue", "5,3"
    ))
    els.append(label_pill(rx2, (y_s4 + y_s6) / 2, "实测误差反馈", bg="#F7F9FC", color="#1A365D", font_size=10, border="#B8C9DF"))

    ly = y0 + 6 * stage_h + 5 * gap + 18
    els.append('<rect x="24" y="' + str(ly - 8) + '" width="14" height="14" rx="3" fill="#FEF4DC" stroke="#B45309" stroke-width="1.3"/>')
    els.append(f'<text x="46" y="{ly}" dominant-baseline="central" font-size="10.8" fill="#475569">琥珀高亮实框标示本课题两大核心研究重点（结构—感知耦合优化、历史轨迹参考跟随控制）；其余阶段采用成熟工程集成。</text>')

    return svg_wrap(W, H, defs, "\n".join(els))


# ==============================================================================
# 图 2-2：无先验全局地图自主跟随系统软硬件闭环数据流图（v3.2 分态单一速度出口架构）
# ==============================================================================
def build_fig2_2():
    W, H = 1406, 476
    defs = "\n".join([
        arrow_marker("arr_blue", "#1E3A5F", 7),
        arrow_marker("arr_teal", "#2C6E6E", 7),
        arrow_marker("arr_amber", "#B45309", 7),
        arrow_marker("arr_red", "#B91C1C", 7),
        arrow_marker("arr_fb", "#475569", 7),
    ])
    els = []

    FY, FH = 28, 364  # y = 28..392

    # ---------- Column 1: 传感与外参输入层 (x=16..208) ----------
    els.append(f'<rect x="16" y="{FY}" width="192" height="{FH}" rx="6" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="5,3"/>')
    els.append(box(30, 17, 130, 22, "传感与外参输入层", fill="#334155", stroke="#334155", sw=1, rx=11, text_color="#ffffff", font_size=11, font_weight=600))

    sx, sw_box = 28, 168
    els.append(box(sx, 58, sw_box, 46, "仰角 RGB-D 相机", "对齐 RGB / Depth / CameraInfo", fill="#FFFFFF", stroke="#334155", sw=1.25, rx=4.5, font_size=11.6, sub_size=9.0))
    els.append(box(sx, 154, sw_box, 46, "2D 激光雷达", "原始未删点 /scan", fill="#FFFFFF", stroke="#B91C1C", sw=1.3, rx=4.5, text_color="#7F1D1D", sub_color="#991B1B", font_size=11.6, sub_size=9.3))
    els.append(box(sx, 256, sw_box, 46, "编码器与板载 IMU", "/odom(关TF) + /imu/data_raw", fill="#FFFFFF", stroke="#334155", sw=1.25, rx=4.5, font_size=11.5, sub_size=8.8))
    els.append(box(sx, 326, sw_box, 42, "唯一静态 TF 源", "robot_state_publisher (URDF)", fill="#EFF6FF", stroke="#2B4C7E", sw=1.2, rx=4.5, text_color="#1E3A5F", sub_color="#334155", font_size=11.2, sub_size=8.8))

    # ---------- Column 2: 上位机 ROS 2 逻辑链路 (x=270..1132) ----------
    els.append(f'<rect x="270" y="{FY}" width="862" height="{FH}" rx="6" fill="#F4F8FC" stroke="#2B4C7E" stroke-width="1.25" stroke-dasharray="5,3"/>')
    els.append(box(288, 17, 266, 22, "上位机 ROS 2 逻辑链路（RDK X5 平台）", fill="#1E3A5F", stroke="#1E3A5F", sw=1, rx=11, text_color="#ffffff", font_size=11, font_weight=600))

    # Row 1: Target Estimator -> History Path Manager (Focus 2)
    els.append(box(288, 58, 186, 46, "目标定位基线", "无信标锁定 · 统一地面参考点", fill="#FFFFFF", stroke="#2B4C7E", sw=1.3, rx=4.5, text_color="#1A365D", font_size=11.6, sub_size=9.0))
    els.append(box(520, 58, 212, 46, "历史轨迹参考【重点二】", "受管Action · 双规则 · 四阶段恢复", fill="#FEF4DC", stroke="#B45309", sw=1.5, rx=4.5, text_color="#78350F", sub_color="#92400E", font_size=11.5, sub_size=8.9))

    # Row 2: Nav2 Controller -> Collision Monitor -> Final Command Guard (Serial Single Publisher!)
    els.append(box(520, 154, 178, 46, "Nav2 局部跟随控制", "滚动代价图 · 预试验单选控制器", fill="#EBF5F5", stroke="#2C6E6E", sw=1.35, rx=4.5, text_color="#1D4E4E", font_size=11.4, sub_size=8.9))
    els.append(box(774, 150, 128, 54, "软件碰撞监控层", "CollisionMonitor", fill="#FFF5F5", stroke="#B91C1C", sw=1.45, rx=4.5, text_color="#991B1B", sub_color="#7F1D1D", font_size=11.3, sub_size=9.3))

    # Final Command Guard (3-line dedicated red-bordered box, x=978..1118)
    els.append('<rect x="978" y="142" width="140" height="68" rx="5" fill="#FEF2F2" stroke="#991B1B" stroke-width="1.6"/>')
    els.append('<text x="1048" y="159" text-anchor="middle" dominant-baseline="central" font-size="11.3" font-weight="700" fill="#7F1D1D">最终速度仲裁层</text>')
    els.append('<text x="1048" y="177" text-anchor="middle" dominant-baseline="central" font-size="9.0" font-weight="500" fill="#991B1B">FinalCommandGuard</text>')
    els.append('<text x="1048" y="195" text-anchor="middle" dominant-baseline="central" font-size="8.7" font-weight="600" fill="#7F1D1D">单调时钟 · 唯一 /cmd_vel</text>')

    # Row 3: Unique EKF + TF2 Broadcast (y=256..302)
    els.append(box(288, 256, 186, 46, "唯一 EKF 局部里程计", "odom_combined → base_footprint", fill="#EBF5F5", stroke="#2C6E6E", sw=1.3, rx=4.5, text_color="#1D4E4E", font_size=11.5, sub_size=8.6))
    els.append(box(520, 256, 598, 46, "唯一 TF2 坐标树广播（无先验全局 map）", "统一向感知、历史轨迹、导航控制与碰撞监控层提供时间对齐坐标变换", fill="#EFF6FF", stroke="#2B4C7E", sw=1.2, rx=4.5, text_color="#1E3A5F", sub_color="#334155", font_size=11.5, sub_size=9.3))

    # Bottom security rule banner (y=326..368)
    els.append('<rect x="288" y="326" width="830" height="42" rx="4.5" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.05" stroke-dasharray="4,2"/>')
    els.append('<text x="703" y="347" text-anchor="middle" dominant-baseline="central" font-size="10.0" font-weight="500" fill="#334155">安全底线：原始 /scan 禁删点且直监防 fail-open · 正常 STOP 与故障分态处理 · 单调时钟看门狗 · 制动与急停滑行均实测标定</text>')

    # ---------- Column 3: 底盘执行与物理兜底层 (x=1186..1376) ----------
    els.append(f'<rect x="1186" y="{FY}" width="190" height="{FH}" rx="6" fill="#F8FAFC" stroke="#475569" stroke-width="1.2" stroke-dasharray="5,3"/>')
    els.append(box(1200, 17, 162, 22, "底盘执行与硬件兜底层", fill="#475569", stroke="#475569", sw=1, rx=11, text_color="#ffffff", font_size=11, font_weight=600))

    bx = 1200
    bw_r = 162
    els.append(box(bx, 150, bw_r, 54, "候选底盘主控板", "成熟底层驱动 · 固件超时保护", fill="#FFFFFF", stroke="#475569", sw=1.3, rx=4.5, text_color="#1E293B", font_size=11.5, sub_size=9.0))
    els.append(box(bx, 256, bw_r, 46, "四轮差速驱动电机", "差速运动执行", fill="#F1F5F9", stroke="#334155", sw=1.35, rx=4.5, font_size=11.6, sub_size=9.3))
    els.append(box(bx, 326, bw_r, 42, "硬件物理急停开关", "切断驱动供电 · 需实测滑行距", fill="#FFF5F5", stroke="#B91C1C", sw=1.25, rx=4.5, text_color="#991B1B", sub_color="#7F1D1D", font_size=11.2, sub_size=8.6))

    # ==================== ZERO-CROSSING ORTHOGONAL ARROWS ====================
    # 1. RGB-D -> Target Estimator -> History Path Manager (y=81)
    els.append(line_arrow(sx + sw_box, 81, 288, 81, "#1E3A5F", 1.35, "arr_blue"))
    els.append(label_pill(242, 81, "RGB-D", bg="#FFFFFF", color="#1E3A5F", font_size=9.8))
    els.append(line_arrow(474, 81, 520, 81, "#B45309", 1.35, "arr_amber"))
    els.append(label_pill(497, 65, "target", bg="#F4F8FC", color="#92400E", font_size=9.0))

    # 2. History Path Manager -> Nav2 Controller (vertical at x=609)
    els.append(line_arrow(609, 104, 609, 154, "#B45309", 1.4, "arr_amber"))
    els.append(label_pill(609, 129, "受管 FollowPath", bg="#F4F8FC", color="#92400E", font_size=9.4, border="#E5B45C"))

    # 2b. History Path Manager HOLD/Recovery zero/search velocity -> /cmd_vel_nav (mutually exclusive with Nav2)
    els.append(path_arrow("M 732 81 L 744 81 L 744 177", "#B45309", 1.25, "arr_amber", "4,2"))
    els.append('<circle cx="744" cy="177" r="2.7" fill="#2C6E6E"/>')
    els.append(label_pill(808, 114, "HOLD/恢复态经安全链", bg="#FFFBF2", color="#92400E", font_size=8.6, border="#E5B45C"))

    # 3. 2D LiDAR raw /scan (y=177) -> clean zero-crossing branches:
    els.append(line_arrow(sx + sw_box, 177, 520, 177, "#B91C1C", 1.4, "arr_red"))
    els.append(label_pill(242, 177, "原始/scan", bg="#FFFFFF", color="#991B1B", font_size=9.6, border="#FECACA"))

    # Optional consistency check branch (dashed up to Target Estimator)
    els.append(path_arrow("M 381 177 L 381 104", "#1E3A5F", 1.2, "arr_blue", "4,2"))
    els.append('<circle cx="381" cy="177" r="2.7" fill="#B91C1C"/>')
    els.append(label_pill(381, 136, "可选一致校核", bg="#F4F8FC", color="#1E3A5F", font_size=9.2))

    # Direct raw /scan branch down around Nav2 to Collision Monitor AND FinalCommandGuard (closes Humble fail-open!)
    els.append(path_arrow("M 496 177 L 496 232 L 838 232 L 838 204", "#B91C1C", 1.45, "arr_red"))
    els.append('<circle cx="496" cy="177" r="2.7" fill="#B91C1C"/>')
    els.append(label_pill(665, 232, "原始 /scan 直通碰撞监控（严禁删点）", bg="#FFF5F5", color="#991B1B", font_size=9.2, border="#FCA5A5", font_weight=600))

    els.append(path_arrow("M 838 232 L 1048 232 L 1048 210", "#B91C1C", 1.3, "arr_red", "4,2"))
    els.append('<circle cx="838" cy="232" r="2.7" fill="#B91C1C"/>')
    els.append(label_pill(946, 232, "直监 /scan 防fail-open", bg="#FFF5F5", color="#991B1B", font_size=8.6, border="#FCA5A5"))

    # 4. Serial single-publisher velocity chain + health heartbeat:
    # Nav2 -> CollisionMonitor (/cmd_vel_nav)
    els.append(line_arrow(698, 177, 774, 177, "#2C6E6E", 1.4, "arr_teal"))
    els.append(label_pill(736, 194, "cmd_vel_nav", bg="#F4F8FC", color="#1D4E4E", font_size=8.5))

    # CollisionMonitor -> FinalCommandGuard (/cmd_vel_safe + heartbeat)
    els.append(line_arrow(902, 169, 978, 169, "#B91C1C", 1.45, "arr_red"))
    els.append(label_pill(940, 154, "cmd_vel_safe", bg="#F4F8FC", color="#991B1B", font_size=8.4))
    els.append(line_arrow(902, 188, 978, 188, "#1E3A5F", 1.2, "arr_blue", "3,2"))
    els.append(label_pill(940, 203, "活跃心跳", bg="#F4F8FC", color="#1E3A5F", font_size=8.3))

    # FinalCommandGuard -> Chassis Board (/cmd_vel, sole publisher!)
    els.append(line_arrow(1118, 177, bx, 177, "#991B1B", 1.55, "arr_red"))
    els.append(label_pill(1159, 177, "/cmd_vel", bg="#FFFFFF", color="#991B1B", font_size=9.5, border="#FCA5A5", font_weight=600))

    # 5. Enc/IMU -> EKF -> TF2 Broadcast (y=279)
    els.append(line_arrow(sx + sw_box, 279, 288, 279, "#2C6E6E", 1.35, "arr_teal"))
    els.append(label_pill(242, 279, "轮速/IMU", bg="#FFFFFF", color="#1D4E4E", font_size=9.4))
    els.append(line_arrow(474, 279, 520, 279, "#2C6E6E", 1.35, "arr_teal"))

    # 6. Unique Static TF -> TF2 Broadcast
    els.append(path_arrow("M 196 347 L 240 347 L 240 314 L 612 314 L 612 302", "#2B4C7E", 1.25, "arr_blue", "4,2"))
    els.append(label_pill(426, 314, "唯一静态外参 TF", bg="#F4F8FC", color="#1E3A5F", font_size=9.1))

    # 7. Chassis Board -> Motors & E-Stop -> Motors
    els.append(line_arrow(1281, 204, 1281, 256, "#334155", 1.4, "arr_fb"))
    els.append(label_pill(1281, 230, "PWM", bg="#F8FAFC", color="#334155", font_size=9.6))
    els.append(line_arrow(1281, 326, 1281, 302, "#B91C1C", 1.3, "arr_red", "3,2"))

    # 8. Bottom mechanical feedback loop (Motors -> Enc/IMU at y=432)
    els.append(path_arrow("M 1362 279 L 1392 279 L 1392 432 L 6 432 L 6 279 L 28 279", "#475569", 1.3, "arr_fb", "5,3"))
    els.append(label_pill(700, 432, "底盘物理运动反馈（四轮编码器实测轮速与板载 IMU 惯性测量）", bg="#FFFFFF", color="#475569", font_size=10.3, border="#CBD5E1"))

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


def render_svg_to_png(svg_code, png_path, win_w=1750, win_h=1400):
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
        ("图2-2_无图自主跟随系统软硬件闭环数据流图.png", build_fig2_2, 1800, 1000),
    ]
    for fname, fn, ww, wh in jobs:
        out_path = os.path.join(OUT_DIR, fname)
        w, h = render_svg_to_png(fn(), out_path, ww, wh)
        print(f"Rendered {fname}: {w}x{h} px (300 DPI)")


if __name__ == "__main__":
    main()
