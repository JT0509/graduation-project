# 开题报告文献精简与 Zotero 导入指南（37 篇终版）

> **定稿依据**：结合前期评审意见的 4 条修改要求及行内硬性要求（`文献数量不够，＞35 篇`），在保留老师指定全部 15 篇文献的前提下，对原后补 9 篇与网页端 Gemini DeepSearch 25(+2) 篇进行了全量 CrossRef API / 期刊官网实测核验与去伪存真，最终构建 **37 篇零重复、零幻觉、结构均衡的开题文献库**（中文 14 篇 + 英文 23 篇；按作者机构严格划分为**国外研究现状 11 篇 + 国内研究现状 26 篇**）。
>
> **配套一键导入文件**：新增 16 篇 [补充文献_机械构型与传感布置_16篇.bib](file:///d:/毕业设计/开题报告/文献导出/补充文献_机械构型与传感布置_16篇.bib)（另已在同目录同步精简 `补充文献_军工与核心算法.bib` 为保留 6 篇，并生成全量备份 [开题报告_37篇终版汇总.bib](file:///d:/毕业设计/开题报告/文献导出/开题报告_37篇终版汇总.bib)）

---

## 一、文献总量控盘与网页端 DeepSearch 排雷记录

### 1.1 37 篇总量配比公式（稳超 35 篇底线，拒绝 44–49 篇臃肿凑数）

| 来源批次 | 原有篇数 | 本轮动作 | 最终保留 | 说明 |
| :--- | :---: | :--- | :---: | :--- |
| **老师指定底线**（[导出的条目.bib](file:///d:/毕业设计/开题报告/文献导出/导出的条目.bib)） | 15 篇 | **全部锁定不动** | **15 篇** | 涵盖检测/MOT/Re-ID（6）、多源融合（3）、规划与避障（5）、ROS 2（1） |
| **一轮后补**（[补充文献_军工与核心算法.bib](file:///d:/毕业设计/开题报告/文献导出/补充文献_军工与核心算法.bib)） | 9 篇 | **保留 6 篇，移出 3 篇** | **6 篇** | 移出 `Zhou 2019 (OSNet)`、`Ye 2024 (RA-L)`、`胡佳鸣 2019`，避免视觉算法头重脚轻及同团队/履带车冗余 |
| **DeepSearch 25(+2) 篇核验筛选** | 27 篇 | **精选 12 篇，淘汰 15 篇** | **12 篇** | 砍掉 7 篇过量/跑题军事仿真、1 篇陆空两栖、2 篇错误农业备选、3 篇篡改标题/路侧监控传感文、2 篇重复/低质文 |
| **本轮新增精准补缺（100% 实测核验）** | — | **新增 4 篇硬核补缺** | **4 篇** | 补强前期评审重点要求的**车载相机+雷达布置与俯仰角优化（2 篇国外顶刊/顶会 + 1 篇机械工程学报）**及**移动机器人车身有限元优化（1 篇中文核心）** |
| **总计** | — | — | **37 篇** | **中文 14 篇 / 英文 23 篇；纯国外机构 11 篇 / 国内团队 26 篇** |

### 1.2 已拦截并修复的 DeepSearch 题录雷区（切勿直接复制原 Word 清单）

1. **致命 DOI 错配（原 `#17`）**：DeepSearch 给出的 `10.1109/CVPR52688.2022.00116` 实为 *TransFusion*（Bai 等），**已修正为真实 DOI `10.1109/CVPR52688.2022.00258`**（Hu 等 Multi-LiDAR Placement, CVPR 2022）。
2. **致命张冠李戴（原 `备选 B2`）**：`10.7671/j.issn.1001-411X.202208008` 实为《3D LiDAR 感知的植物行信息提取方法与试验》，与底盘设计无关，**已淘汰**。
3. **标题被篡改/偏题（原 `#18/#19/#20/#15`）**：`#18` 实为《智能时代的汽车控制》、`#19` 为压电稳像云台、`#20` 为路侧固定鱼眼交通监控、`#15` 为陆空两栖变形机器人，**已全部淘汰并替换为 4 篇 100% 切题核验文献**。
4. **军事用途灌水/过旧（原 `#2/#3/#4/#5/#7/#9/#10`）**：含 2006 年旧演习论文、整书书号错用、一次性反装甲迟滞仿真、医疗伤员后送、作战训练软件等，**已全部淘汰**，由北理工《兵工学报》2023 权威综述（`#1` 关海杰）+ 2 篇国防顶刊 `Defence Technology` 精准支撑第 1 节共性背景。
5. **字段规范化升级**：`#8` Fan 2026 已补全被截断的完整标题；`#21` Ye 2023 已从 arXiv 预印本升级为 **ICRA 2023 正式 DOI `10.1109/ICRA48891.2023.10160738`**，并修正 IEEE CrossRef 原始作者拼写笔误（`Cherr` → `Chen`）；`#6` Li 2024 已修正第五作者姓氏切分（`Zhou, Feng`）。

---

## 二、Zotero 导入三步操作指南

### 第 1 步：一键导入新增 16 篇（强烈推荐，零错乱）

1. 打开 Zotero 客户端，点击左上角 **`文件 (File)` → `导入 (Import)`**。
2. 选择 **`文件 (BibTeX, RIS, Zotero RDF...)`**，定位并选中：
   `d:\毕业设计\开题报告\文献导出\补充文献_机械构型与传感布置_16篇.bib`
3. 勾选 **`将导入的文件和条目放入新分类`**（导入完成后可直接把这 16 条拖入你的「开题报告」主分类中，再删除临时分类）。
4. **优点**：中英文作者姓名格式、卷期页码、会议名称、正式 DOI 及每篇对应的综述板块备注已全部校验规整，直接匹配 `China National Standard GB/T 7714-2015 (numeric, 中文)` 引用样式，彻底规避 Zotero 魔棒拉取中文 DOI 时字段缺失或乱码的问题。

> **备用：11 篇英文新增文献纯净 DOI 列表**（仅在需要单独用 Zotero 魔棒核对/拉取元数据或抓取 OA PDF 时使用）：
> ```text
> 10.1016/j.dt.2023.05.013
> 10.1016/j.dt.2026.04.016
> 10.1017/S0263574723000577
> 10.1016/j.jestch.2023.101457
> 10.1016/j.mechmachtheory.2018.12.001
> 10.1109/TITS.2019.2915087
> 10.1109/CVPR52688.2022.00258
> 10.1109/MCE.2020.3002489
> 10.1109/ICRA57147.2024.10610896
> 10.1109/ICRA48891.2023.10160738
> 10.1002/rob.70363
> ```

### 第 2 步：清理「开题报告」分类中的 3 篇旧后补条目

为确保开题分类内不多不少正好 **37 篇**，请在 Zotero 的开题报告子分类中右键**「从分类中移除条目」**（保留在我的文库备查即可，不必彻底删废纸篓）以下 3 篇：

1. ❌ `Zhou et al. (2019)` — *Omni-Scale Feature Learning for Person Re-Identification*（OSNet，老师 15 篇内视觉/Re-ID 已占 6 篇）
2. ❌ `Ye et al. (2024)` — *Person Re-Identification for Robot Person Following With Online Continual Learning*（由同团队更切题的 ICRA 2023 局部遮挡跟随替换）
3. ❌ `胡佳鸣 等 (2019)` — 《基于模型预测控制的无人驾驶履带车辆轨迹跟踪方法研究》（履带车且偏旧，由 2024 年轮式滑移转向无人车文献替换）

### 第 3 步：按需补挂全文 PDF（5 篇中文知网精确 DOI + 英文 OA 预印本直链）

若需要阅读原文或挂 PDF 附件到 Zotero 对应条目下（右键条目 → 添加附件 → 添加文件副本），可直接按下方 DOI 精准检索下载：

| 序号 | 语言 | 精确题名 / 简称 | 知网 / 官网 / OA 精准检索 DOI 或链接 |
| :---: | :---: | :--- | :--- |
| 1 | 中文 | 搭载任务载荷军用地面无人系统发展综述（关海杰, 2023, 兵工学报） | CNKI DOI：`10.12382/bgxb.2023.0263` |
| 2 | 中文 | 新型巡检机器人移动底盘设计及越障性能分析（聂建军, 2024, 吉大学报） | CNKI DOI：`10.13229/j.cnki.jdxbgxb.20221184` |
| 3 | 中文 | 全地形移动机器人车身结构分析与优化（郑明军, 2021, 工程设计学报） | CNKI DOI：`10.3785/j.issn.1006-754X.2021.00.028` |
| 4 | 中文 | 智能汽车环境感知方法综述（彭湃, 2023, 机械工程学报） | CNKI DOI：`10.3901/JME.2023.20.281` |
| 5 | 中文 | 滑移转向无人车轨迹跟踪控制策略研究（娄岱松, 2024, 兵器装备工程学报） | CNKI DOI：`10.11809/bqzbgcxb2024.01.006` |
| 6 | 英文 OA | Hu et al. (2022, CVPR) Multi-LiDAR Placement | 开放获取预印本：<https://arxiv.org/abs/2105.00373> |
| 7 | 英文 OA | Ye et al. (2023, ICRA) Robot Person Following Under Partial Occlusion | 开放获取预印本：<https://arxiv.org/abs/2302.02121> |
| 8 | 英文 OA | Beycimen et al. (2023, JESTCH) UGV Traversability Survey | 期刊 OA 全文：<https://doi.org/10.1016/j.jestch.2023.101457> |
| 9 | 英文 OA | Li et al. (2024, Defence Tech) Collaborative Positioning Survey | 期刊 OA 全文：<https://doi.org/10.1016/j.dt.2023.05.013> |
| 10 | 英文 OA | Fan et al. (2026, Defence Tech) GPS-Independent UGV Control | 期刊 OA 全文：<https://doi.org/10.1016/j.dt.2026.04.016> |

---

## 三、本次新增 16 篇文献导读与综述落脚点

| 编号 | 板块 | 文献题录（GB/T 7714 核验标准） | 机构归属（国内外） | 核心支撑论点与写作锚点 |
| :---: | :--- | :--- | :--- | :--- |
| **N1** | 一、共性背景 | 关海杰, 王博洋, 王旭睿, 等. 搭载任务载荷军用地面无人系统发展综述[J]. 兵工学报, 2023, 44(11): 3333-3344. | **国内**（北理工） | 1 篇覆盖侦察、保障、伴随支援等四大军用地面无人平台任务需求，支撑第 1 节去平台化背景 |
| **N2** | 一、共性背景 | Li Z, Jiang C, Gu X, et al. Collaborative positioning for swarms: A brief survey of vision, LiDAR and wireless sensors based methods[J]. Defence Technology, 2024, 33: 475-493. | **国内英文**（南理工/国内国防团队） | 对比视觉、激光雷达与无线信标定位范式，论证卫星拒止与无线电静默下纯车载被动感知的必要性 |
| **N3** | 一、共性背景 | Fan J, Zhang X, Chen Y, et al. Toward GPS-independent ground vehicle control: visual navigation and traversability-aware planning in unstructured environments[J/OL]. Defence Technology, 2026[2026-12-14]. DOI:10.1016/j.dt.2026.04.016. | **国内英文**（北理工） | 2026 国防顶刊在线优先出版，直击无 GPS 非结构化环境视觉导航与环境适应性共性需求 |
| **N4** | 二、构型结构 | He M, Yue X, Zheng Y, et al. State of the art and future trends in obstacle-surmounting unmanned ground vehicle configuration and dynamics[J]. Robotica, 2023, 41(9): 2625-2647. | **国内英文**（湖南师大/浙工大） | 系统对比轮式、履带、足式与复合构型机动性/载荷/控制复杂度，支撑总体构型选型论证 |
| **N5** | 二、构型结构 | Beycimen S, Ignatyev D, Zolotas A. A comprehensive survey of unmanned ground vehicle terrain traversability for unstructured environments and sensor technology insights[J]. Engineering Science and Technology, an International Journal, 2023, 47: 101457. | **国外**（英国克兰菲尔德大学） | 综述非结构化地形通过性评估、平台构型与内外传感器配置，兼顾总体构型与环境适应性 |
| **N6** | 二、构型结构 | Guo T, Guo J, Huang B, et al. Power consumption of tracked and wheeled small mobile robots on deformable terrains - model and experimental validation[J]. Mechanism and Machine Theory, 2019, 133: 347-364. | **国外**（美国密歇根大学） | 机械顶刊 MMT，量化小型轮式与履带平台地面力学及转向能耗差异，为四轮差速构型提供机械力学依据 |
| **N7** | 二、构型结构 | 聂建军, 侯军凯, 解晓琳, 等. 新型巡检机器人移动底盘设计及越障性能分析[J]. 吉林大学学报(工学版), 2024, 54(2): 356-364. | **国内**（EI） | 面向移动机器人底盘开展总体结构设计、转向运动学建模及越障稳定性仿真与样机验证 |
| **N8** | 二、构型结构 | 郑明军, 赵晨磊, 吴文江, 等. 全地形移动机器人车身结构分析与优化[J]. 工程设计学报, 2021, 28(2): 195-202. | **国内**（核心，**新补**） | 结合多体动力学与有限元（弯曲/扭转静动态）及正交优化开展移动机器人车体轻量化与刚度优化 |
| **N9** | 三、传感布置 | Kim T H, Park T H. Placement optimization of multiple lidar sensors for autonomous vehicles[J]. IEEE Transactions on Intelligent Transportation Systems, 2020, 21(5): 2139-2145. | **国外**（韩国忠北国立大学） | 建立计及车身遮挡盲区的占据栅格覆盖模型，采用遗传算法优化激光雷达空间安装位姿 |
| **N10** | 三、传感布置 | Hu H, Liu Z, Chitlangia S, et al. Investigating the impact of multi-LiDAR placement on object detection for autonomous driving[C]//2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR). New Orleans: IEEE, 2022: 2550-2559. | **国外**（美国 CMU） | 定量论证激光雷达空间安装位置直接影响下游目标检测精度，强力支撑“结构布置—感知耦合”论点（页码依 CVF Open Access 正式 PDF 及作者仓库记 2550-2559） |
| **N11** | 三、传感布置 | Dey J, Taylor W, Pasricha S. VESPA: A framework for optimizing heterogeneous sensor placement and orientation for autonomous vehicles[J]. IEEE Consumer Electronics Magazine, 2021, 10(2): 16-26. | **国外**（美国科罗拉多州立大学，**新补**） | 面向异构传感器（相机+雷达）联合优化三维安装坐标与朝向/俯仰角，平衡视场覆盖、遮挡与成本 |
| **N12** | 三、传感布置 | Li Y, Hu H, Liu Z, et al. Influence of camera-LiDAR configuration on 3D object detection for autonomous driving[C]//2024 IEEE International Conference on Robotics and Automation (ICRA). IEEE, 2024: 9018-9025. | **国外**（美国 CMU/密歇根大学，**新补**） | ICRA 2024 最新顶会，直接揭示**相机与激光雷达联合几何配置**对多模态检测性能的影响机制 |
| **N13** | 三、传感布置 | 彭湃, 耿可可, 王子威, 等. 智能汽车环境感知方法综述[J]. 机械工程学报, 2023, 59(20): 281-303. | **国内**（东南大学，《机械工程学报》EI，**新补**） | 机械顶刊权威综述，系统梳理多传感器软硬件架构配置、空间布局及其与检测/跟踪/建图的耦合关系 |
| **N14** | 四、跟随集成 | Ye H, Zhao J, Pan Y, et al. Robot person following under partial occlusion[C]//2023 IEEE International Conference on Robotics and Automation (ICRA). IEEE, 2023: 7591-7597. | **国内英文**（南方科技大学） | 直击低矮移动机器人相机有限视场引起的半身局部遮挡痛点，提出局部关节点位置估计跟随并实车验证 |
| **N15** | 四、跟随集成 | Ge J, Miao X, Su J, et al. OP-Follower: Onboard vision-based obstacle-aware predictive person following for quadruped robots via IBVS-NMPC control[J/OL]. Journal of Field Robotics, 2026[2026-12-14]. DOI:10.1002/rob.70363. | **国内英文**（东南大学与香港理工大学） | 2026 JFR 在线发表，相邻领域（四足机器人）机载纯视觉障碍感知预测跟随集成参考（非四轮差速同类对照） |
| **N16** | 四、跟随集成 | 娄岱松, 朱纪洪, 杨嘉睿, 等. 滑移转向无人车轨迹跟踪控制策略研究[J]. 兵器装备工程学报, 2024, 45(1): 42-48. | **国内**（军工核心） | 面向轮式滑移转向无人车，利用前馈横摆角速度补偿与 LQR 优化抑制侧滑带来的航向跟踪误差 |

---

## 四、全部 37 篇终版文献总览矩阵（严格区分国内外与技术板块）

> **写法铁律**：在「2.1 国外研究现状」中**仅引用纯国外机构（11 篇）**；在「2.2 国内研究现状」中引用**国内高校/科研团队的英文顶刊（12 篇）+ 中文核心/硕论（14 篇）**，彻底杜绝把国内团队英文文章误写进国外现状的硬伤。

| 对应综述与技术路线板块 | 2.1 国外研究现状（纯国外机构，共 11 篇） | 2.2 国内研究现状（国内团队，共 26 篇：英文 12 + 中文 14） | 合计 |
| :--- | :--- | :--- | :---: |
| **1. 共性背景与军用无信标伴随** | `Islam 2019 (IJRR 分类综述)`、`Monnier 2013 (SPIE 美军 MULE-F)` | `关海杰 2023 (兵工学报)`、`Li Z 2024 (Defence Tech)`、`Fan J 2026 (Defence Tech)`、`陈雨 2023 (南理工学报)` | **6 篇** |
| **2. 总体构型与机械底盘结构** | `Beycimen 2023 (英 JESTCH)`、`Guo 2019 (美 MMT)` | `He M 2023 (Robotica)`、`聂建军 2024 (吉大学报 EI)`、`郑明军 2021 (工程设计学报)` | **5 篇** |
| **3. 传感器布置优化与感知耦合** | `Kim 2020 (韩 IEEE T-ITS)`、`Hu 2022 (美 CVPR)`、`Dey 2021 (美 IEEE MCE)`、`Li Y 2024 (美 ICRA)` | `彭湃 2023 (机械工程学报 EI)` | **5 篇** |
| **4. 动态目标检测、跟踪与抗遮挡跟随** | `Aharon 2022 (以色列 BoT-SORT)` | `Luo 2021 (AI 综述)`、`Zhang 2021 (FairMOT)`、`Du 2023 (StrongSORT)`、`万琴 2023 (自动化学报)`、`Li Y 2024 (OAT)`、`Li Y 2026 (UD-Gaussian)`、`Ye H 2023 (ICRA 局部遮挡)` | **8 篇** |
| **5. 多源融合感知与局部环境建模** | —（融合架构由 `Islam 2019` / `Beycimen 2023` / `Li Y 2024` 覆及） | `熊光明 2024 (兵工学报)`、`林骏杰 2025 (江南大学硕论)`、`吴田同 2023 (清华硕论)`、`Mu 2024 (IEEE T-ITS)` | **4 篇** |
| **6. 自主跟随控制、避障规划与系统集成** | `Han 2024 (韩 KAIST 航点跟随)`、`Macenski 2022 (美 ROS 2)` | `许建民 2025 (系统仿真学报)`、`宋雷 2024/2025 (厦理工硕论)`、`赵天宇 2025 (燕山大学硕论)`、`Zhang D 2025 (MPC-DS)`、`田顺钰 2024 (HCP-TD3)`、`Ge J 2026 (JFR 系统集成)`、`娄岱松 2024 (兵器装备工程学报)` | **9 篇** |
| **总计** | **11 篇** | **26 篇** | **37 篇** |
