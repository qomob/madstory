# MadStory: 电影级影视分镜设计引擎 v3.8.0

**中文** | [English](README_EN.md)

[![Version: 3.8.0](https://img.shields.io/badge/Version-3.8.0-green.svg)](https://clawhub.ai/qomob/mad-story)
[![Author: QOMOB.AI](https://img.shields.io/badge/Author-QOMOB.AI-blue)](https://qomob.ai)

**MadStory** 是一款面向多模态 AI 视频与图像创作的电影级影视分镜设计 Skill。它通过分层加载规则与 8 阶段专业导演推导流程（Phase 0–7 含 Phase 3.5 表演调度），将模糊的创意构思逐步转化为包含构图、运镜、光影、表演调度、声音设计与负向约束的完整分镜提示词。

- **原生视频引擎**: Seedance 2.5（默认基准）/ Seedance 2.0（成本降级备选）
- **原生图像引擎**: Seedream 4.0 / 4.5 / 5.0 Lite / 5.0 Pro
- **兼容参考输出**: Runway / Kling / Sora（核心参数与语法需用户按目标平台自行适配）
- **官方网站**: [madstory.ai](https://madstory.ai/) · **ClawHub**: [qomob/mad-story](https://clawhub.ai/qomob/mad-story)

---

## 核心特性与设计边界

| 维度 | 常规分镜提示词 | MadStory v3.8.0 |
|------|----------------|-----------------|
| **专业工作流** | 单轮模板拼接 | 导演级 8 阶段推导：表演调度（Blocking/Eyeline）+ 剪辑理论 + 声音三分法 |
| **知识诚实** | 模糊承诺全能 | 明确标注 `[模型可执行]` 与 `[导演参考]`，区分模型能力与创作参考 |
| **双版本策略** | 单一规则假设 | 锁定 Seedance 2.5（默认）与 2.0（降级）参数边界，支持 11 种创作模式 |
| **缺陷反馈回路** | 静态一次性输出 | 内置 `DEFECT_LOG` 按模式累积生成缺陷，持续增强 `NEGATIVE_PROMPT` 与 `KNOWN_RISKS` |
| **分层按需加载** | 全量塞入上下文 | Layer 0（[SKILL.md](SKILL.md)）常驻，Layer 1/2 按触发条件按需读取 |

> v3.8.0 重点包含 Seedance 2.5 双版本策略、新增 Mode 9 智能编辑与 Mode 10 白模预演、4 段式主公式与 7 项专项公式。完整历史变更见 [CHANGELOG.md](CHANGELOG.md)。

---

## 11 种创作模式

| # | 模式 | 适用场景 | 输入方式 | 核心约束 |
|---|------|---------|---------|----------|
| 0 | **电影创意探索** | 概念开发、风格实验 | Text-to-Video | Generate-and-Filter + Tournament 评分筛选 |
| 1 | **电商产品** | 商品详情页、主图动效 | Image-to-Video | 产品几何不变形、标签可读 |
| 2 | **UGC 原生广告** | 信息流投放、口播种草 | Reference-to-Video | 人脸一致、手势自然 |
| 3 | **电影感品牌短片** | 品牌故事片、发布预告 | Text / Image | 镜头意图明确、灯光有逻辑 |
| 4 | **多镜头叙事** | 完整叙事弧线、超长叙事 | Reference-to-Video | 跨镜头一致，2.5 支持超长 180s / 延长 60s / 无缝转场 |
| 5 | **一镜到底** | 产品体验、空间巡游 | Image 序列（2–10 张） | 空间连续，2.5 支持 30s 长一镜 |
| 6 | **爆款复刻** | 灵感翻拍、竞品复刻 | Reference + Image | 风格还原、主体替换、绿幕/BGM 分离 |
| 7 | **Agent 模式** | 零基础一句出片 | Text-to-Video | 自动意图解析与路由规划 |
| 8 | **短剧创作** | AI 短剧、漫剧、小说改编 | Reference + Script | Stage A–H 主线 + Phase 子流程、多人参考与多语种 |
| 9 | **智能编辑** ⭐ | 局部消除/替换/视角修改/BGM 分离 | Video（已有） | 精准定位防误伤、明确保留不变要素 |
| 10 | **白模预演** ⭐ | Maya/Blender 白模渲染、分镜预演 | Video（白模）+ Image | 镜头/空间/走位精准，支持粗/细颗粒度 |

> ⭐ 为 Seedance 2.5 专属模式，降级使用 Seedance 2.0 时不可用。详见 [modes_detail.md](references/modes_detail.md)。

---

## 分镜推导流程（Phase 0–7 + 3.5）

| Phase | 内容 | 核心产出 |
|-------|------|----------|
| **Phase 0** | 模式选择与意图澄清 | Mode 确认 + 输入策略 + 时长充分性评估 |
| **Phase 1** | 核心创意锁定 | Subject + Action |
| **Phase 2** | 时间轴与节奏 | Timeline + 关键帧 + 剪辑策略（L-Cut / J-Cut / Match Cut 等） |
| **Phase 3** | 视觉构图 | Composition + 画幅 |
| **Phase 3.5** | 表演与调度 | 走位（Blocking）、视线匹配、反应镜头、潜台词（含可执行性标注） |
| **Phase 4** | 镜头运动 | Camera + Motion Strength（Phase 3.5 后需确认再进入） |
| **Phase 5** | 光影与质感 | Lighting + 风格预设 |
| **Phase 6** | 声音设计 | Sound + BGM（Diegetic / Non-Diegetic / Trans-diegetic） |
| **Phase 7** | 最终合成与输出 | 4 段式提示词 + `ENGINE_VERSION` + `NEGATIVE_PROMPT` + `TIMESTAMP_CONTROL` + `KNOWN_RISKS` + `DEFECT_LOG` 模板 |

> 推导细节见 [phases_detail.md](references/phases_detail.md) 与 [pre_flight_checklist.md](references/pre_flight_checklist.md)。

---

## 安装与快速开始

### 1. 获取并安装 Skill

从仓库克隆到你的 Agent Skills 目录（例如 `~/.agents/skills/mad-story`）：

```bash
git clone https://github.com/qomob/madstory.git ~/.agents/skills/mad-story
```

也可以通过 [ClawHub (qomob/mad-story)](https://clawhub.ai/qomob/mad-story) 获取。`SKILL.md` 声明的适配宿主包括 Trae IDE、OpenClaw、Dify、Coze 与 Claude Desktop / MCP（不同宿主的加载路径与效果请以实际环境核验为准）。

### 2. 触发词示例

在已加载该 Skill 的 AI 助手中直接输入任务描述即可触发，例如：
`影视分镜`、`分镜设计`、`电影分镜`、`广告分镜`、`电商视频`、`UGC广告`、`品牌短片`、`多镜头叙事`、`一镜到底`、`爆款复刻`、`短剧创作`、`Seedance`、`Seedream`、`智能编辑`、`白模预演`、`时间戳控制`。

### 3. 本地完整性校验

仓库提供零第三方依赖的 Python 3 标准库静态校验测试，用于验证 `SKILL.md` frontmatter、索引文件存在性、JSON/HTML 模板与 Markdown 相对链接：

```bash
python3 -m unittest discover -s tests -v
```

---

## AI 模型真实限制与反馈回路

> 完整对比见 [SKILL.md](SKILL.md) 与 [seedance_25_rules.md](references/seedance_25_rules.md)。

| 限制 | Seedance 2.0 表现 | Seedance 2.5 改善 | 应对建议 |
|------|------------------|------------------|----------|
| **时长衰减** | 8–12s 后质量下降，15s 末段纹理易崩坏 | 30s 保持较高一致性 | 2.5 可用 30s；2.0 优先 ≤10s |
| **复杂动作** | 多步骤动作易变形 | 解锁长尾复杂物理交互 | 2.0 用“慢”“稳定”修饰并借剪辑绕开 |
| **跨镜头一致** | 依赖抽卡 | 切镜一致性显著提升 | 2.0 仍需多次生成筛选 |
| **Motion Strength** | ≥6 易触发变形 | 仍需谨慎控制 | 从 2–3 起步，稳定后再上调 |
| **Negative 响应** | `no xxx` 约束不稳定 | “禁止……”表述响应更佳 | 结合 `DEFECT_LOG` 持续追加防护 |
| **多语种 / 多人** | 易串脸、发音不准 | 支持 10+ 语种与多人参考 | 多人/多语种场景优先使用 2.5 |

```text
Phase 7 输出提示词 → 用户生成视频 → 观察结果 → 填写 DEFECT_LOG → 下次自动增强 Negative Prompt 与 KNOWN_RISKS
```

---

## 输出示例

<details>
<summary>点击展开：视频模式（Seedance 2.5）与图片模式（Seedream 4.5）输出示例</summary>

### 视频模式（Seedance 2.5）
```json
{
  "ENGINE_VERSION": "Seedance 2.5",
  "STANDARD_PROMPT": "【素材描述】@图片1 锁定主角面部特征。【一句话概述】雨夜赛博武士穿行霓虹街道，侧面跟拍，电影感红蓝对比色调。【具体情节描述】0-10s 武士从巷口缓步走出，霓虹光斑在积水倒影中闪烁；10-20s 侧跟拍，武士拔刀转身，雨丝被刀锋切开；20-30s 收刀入鞘，镜头拉远揭示赛博城市全景。【全局补充】机位保持侧面平移跟拍；环境为雨夜霓虹街道，湿润反光质感；整体低频电子音效+雨声；电影感红蓝对比色调。禁止生成字幕、禁止生成 BGM、禁止物体融化。",
  "NEGATIVE_PROMPT": "禁止镜头抖动、禁止物体融化、禁止随机文字、禁止浑浊光影、禁止死黑",
  "TIMELINE": "0-10s 入场, 10-20s 核心动作, 20-30s 收尾",
  "TIMESTAMP_CONTROL": "[0-10s] 入场：中景+三分法构图+武士缓步走出 / 潜台词：孤独感的建立\n[10-20s] 核心：近景+跟拍+拔刀转身 / 潜台词：紧张感升级\n[20-30s] 收尾：全景+拉远+收刀入鞘揭示城市 / 潜台词：渺小与宏大对比",
  "CAMERA": "侧面平移跟拍 dolly shot，20s 后拉远",
  "MOTION_STRENGTH": 5,
  "DURATION": "30s",
  "MODE": "电影感品牌短片",
  "MULTI_MODAL_ADVICE": "@图片1(主角面部) 1-8张效果好；可选 @音频1(低频电子配乐参考)",
  "KNOWN_RISKS": "2.5 30s 一致性良好；Motion Strength=5 有中等变形风险",
  "DEFECT_LOG": "（用户返回后填写）"
}
```

### 图片模式（Seedream 4.5）
```json
{
  "IMAGE_PROMPT": "一个穿着华丽服装的女孩，撑着遮阳伞走在林荫道上，莫奈油画风格",
  "TEXT_CONTENT": "\"Seedream 4.5\"",
  "MODE": "电影创意探索",
  "PLATFORM": "Seedream 4.5"
}
```

</details>

---

## 目录结构

```text
mad-story/
├── SKILL.md                          # 技能定义 v3.8.0（Layer 0）
├── README.md / README_EN.md          # 中英文文档
├── CHANGELOG.md                      # 版本变更记录
├── CONTRIBUTING.md                   # 贡献指南
├── SECURITY.md                       # 安全报告规范
├── PRIVACY.md                        # 隐私与数据处理说明
├── CODE_OF_CONDUCT.md                # 行为准则
├── .github/
│   ├── workflows/ci.yml              # GitHub Actions 静态完整性校验
│   ├── ISSUE_TEMPLATE/               # Bug 与功能建议模板
│   └── pull_request_template.md      # PR 自查模板
├── references/
│   ├── seedance_25_rules.md          # Seedance 2.5 完整规则（默认基准）
│   ├── seedance_v2_rules.md          # Seedance 2.0 降级规则
│   ├── seedream_4x_rules.md          # Seedream 4.x–5.0 Pro 图片规范
│   ├── modes_detail.md               # 11 种模式详述 + Tournament Rubric
│   ├── phases_detail.md              # Phase 0–7 (+3.5) 推导指引
│   ├── prompt_engineering.md         # 4 段式主公式与专项公式索引
│   ├── terminology.md                # 影视分镜术语库
│   ├── pre_flight_checklist.md       # 导演级预检与 8 维度元反思清单
│   ├── short_drama_consistency.md    # 短剧全流程一致性管控（Stage A–H）
│   ├── short_drama_genres.md         # 短剧 6 大题材模板
│   └── examples/                     # 创意短片 / 多镜头 / 短剧示例
├── assets/
│   ├── cheat_sheet.json              # 参数速查单一数据源
│   ├── storyboard_template.html      # 分镜预览 HTML 模板
│   └── brand/                        # QOMOB.AI & SkillBuddy 官方原始标识
└── tests/
    └── test_skill_integrity.py       # 技能结构、JSON 与链接回归测试
```

---

## 隐私、安全与治理

- 本仓库为纯文本指令与参考资产包，不运行后台服务，也不采集或上传任何遥测数据；你在对话中输入的剧本、素材与提示词由你所选用的 AI 宿主与外部生成平台按其各自政策处理。详见 [PRIVACY.md](PRIVACY.md)。
- 漏洞与敏感问题请遵循 [SECURITY.md](SECURITY.md) 私密反馈；参与贡献与社区协作请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。
- **许可说明**：[SKILL.md](SKILL.md) 声明 `license: MIT`（详见 [MIT License](https://opensource.org/licenses/MIT)），仓库根目录独立的 `LICENSE` 文件待仓库所有者确认后补齐；品牌标识版权归属相应权利方，不随开源协议自动授予商标使用权。

---

<p align="center">
  <img src="assets/brand/qomob-logo.png" alt="Developed by QOMOB.AI" width="160">
  <img src="assets/brand/skillbuddy-logo.png" alt="Built with SkillBuddy" width="100">
</p>

<p align="center"><strong>MadStory v3.8.0</strong> · Developed by <a href="https://qomob.ai">QOMOB.AI</a> · Built with <a href="https://skillbuddy.dev">SkillBuddy</a> · <a href="https://madstory.ai/">madstory.ai</a></p>

<!-- skillbuddy-community:start -->

## 加入 SkillBuddy 社群

欢迎 AI Skill 开发者、开源项目维护者和 Agent 用户加入 SkillBuddy 社群，交流专业 Skill 开发、工程化验收、GitHub 开源发布与使用经验。

<p align="center">
  <img src="https://skillbuddy.dev/assets/community-qr.png" alt="SkillBuddy 社群二维码" width="220">
</p>

<p align="center">扫码加入 SkillBuddy 社群 · <a href="https://skillbuddy.dev">官方网站</a></p>

<!-- skillbuddy-community:end -->
