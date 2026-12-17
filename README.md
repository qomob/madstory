# MadStory — 把一句话想法变成电影级分镜提示词

**中文** | [English](README_EN.md)

[![Version: 3.8.0](https://img.shields.io/badge/Version-3.8.0-green.svg)](https://clawhub.ai/qomob/mad-story)
[![Author: QOMOB.AI](https://img.shields.io/badge/Author-QOMOB.AI-blue)](https://qomob.ai)

![MadStory Cover](assets/social-preview.png)

**只要说一句你想拍的画面，MadStory 会像专业导演一样一步步帮你补齐构图、运镜、光影和声音，直接输出能粘进即梦 Seedance / Seedream 的完整分镜提示词。** 专为影视视频与图片创作打造，原生适配 Seedance 2.5（默认）/ 2.0 与 Seedream 4.x–5.0 Pro（也提供 Runway / Kling / Sora 的兼容起点提示词）。

- **想做广告或带货视频**：自动按商品展示、口播探店或品牌短片逻辑拆镜头，提醒保护商品标签与人脸一致。
- **想拍多镜头故事或 AI 短剧**：从角色设定、跨镜头连贯到台词音效一次梳理清楚，减少“画风乱跳”。
- **想改已有视频或出分镜图**：支持视频局部消除/换景/BGM 分离、Maya/Blender 白模预演，以及直接出图提示词。

---

## 30 秒上手

### 第一步：装到你的 AI 助手里

- **方式 A（非开发者最省事）**：点击仓库右上角 `Code → Download ZIP` 解压为 `mad-story/`，放入你所用 AI 客户端的 Skills 目录；或直接从 [ClawHub (qomob/mad-story)](https://clawhub.ai/qomob/mad-story) 获取。
- **方式 B（开发者命令行）**：

```bash
git clone https://github.com/qomob/madstory.git ~/.agents/skills/mad-story
```

> 支持的常见宿主包括 Trae IDE、OpenClaw、Dify、Coze、Claude Desktop / MCP 等（不同客户端加载路径请以各自说明为准）。官方网站：[madstory.ai](https://madstory.ai/)。

### 第二步：直接复制这句话试试

打开装好 MadStory 的 AI 对话框，直接发一句自然的话：

> **你输入**：`帮我做一个雨夜赛博武士 30 秒电影感短片分镜，用 Seedance 2.5`

**MadStory 会这样带你走完**：
1. 先确认你要拍的类型（如“电影感品牌短片”）和目标时长（30 秒），并提醒不要把过多剧情硬塞进单镜头。
2. 依次带你选定主角动作、三段式节奏、景别构图，并在确定**角色走位与表演情绪**后暂停一次让你确认，再定运镜与光影声音。
3. 最后直接给你一段**复制到 Seedance 就能跑的成品提示词**：

> **可直接复制使用的正向提示词（Seedance 2.5 四段式）**
>
> 【素材描述】@图片1 锁定主角面部特征。【一句话概述】雨夜赛博武士穿行霓虹街道，侧面跟拍，电影感红蓝对比色调。【具体情节描述】0-10s 武士从巷口缓步走出，霓虹光斑在积水倒影中闪烁；10-20s 侧跟拍，武士拔刀转身，雨丝被刀锋切开；20-30s 收刀入鞘，镜头拉远揭示赛博城市全景。【全局补充】机位保持侧面平移跟拍；环境为雨夜霓虹街道，湿润反光质感；整体低频电子音效+雨声；电影感红蓝对比色调。禁止生成字幕、禁止生成 BGM、禁止物体融化。

<details>
<summary>查看完整结构化输出示例（含视频 JSON 字段与 Seedream 图片模式）</summary>

#### 视频模式（Seedance 2.5）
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

#### 图片模式（Seedream 4.5）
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

## 按你想拍什么来选（11 种创作模式）

不用记专业名词，按自己的目标直接跟 AI 说就行：

| 我想做什么 | 可以这样跟 MadStory 说 | 对应模式与适用范围 |
|---|---|---|
| 只有一句灵感，想让 AI 帮我全权规划 | “用 Agent 模式帮我从零出片” | **Agent 模式**（自动拆解并规划） |
| 拍脑洞概念片、多种视觉风格对比 | “先帮我发散几个电影感创意方向” | **电影创意探索**（多方案优选） |
| 拍商品主图动效、详情页展示 | “帮我做一个护肤品玻璃瓶电商展示视频” | **电商产品**（保护商标与产品不变形） |
| 拍口播、种草、信息流真人口播广告 | “做一个口红测评的 UGC 种草短视频” | **UGC 原生广告**（注重人脸与手势自然） |
| 拍品牌故事片或产品发布预告片 | “帮我拍一条 30 秒品牌发布短片” | **电影感品牌短片** |
| 拍多镜头完整故事或 1–3 分钟长片 | “帮我设计一个 60 秒多镜头叙事分镜” | **多镜头叙事**（2.5 支持超长 180s / 延长 60s） |
| 拍空间巡游、从室内穿到室外的连续镜头 | “用一个一镜到底镜头带看整个咖啡馆” | **一镜到底**（2–10 张参考图空间衔接） |
| 照着爆款参考视频翻拍或换主角 | “参考这段视频的运镜节奏，把主角换成……” | **爆款复刻**（支持绿幕与 BGM 分离） |
| 写 AI 短剧、漫剧或小说改编分集 | “把这段小说拆成 3 集竖屏 AI 短剧分镜” | **短剧创作**（含人设卡、跨集一致与多语种） |
| 修改已经生成好的视频某一部分 | “把这段视频背景里的路人擦掉 / 换天气” | **智能编辑** ⭐（仅 Seedance 2.5） |
| 把 Maya/Blender 白模动画渲染成电影画面 | “帮我把这个白模走位视频渲染成实拍质感” | **白模预演** ⭐（仅 Seedance 2.5） |
| 生成高质感海报、带文字或透明底图片 | “用 Seedream 5.0 Pro 生成带中文标题的海报” | **图片模式**（Seedream 4.0–5.0 Pro） |

> ⭐ 标注为 Seedance 2.5 专属能力；如果为了省积分降级到 2.0，MadStory 会自动提示哪些能力不可用。详细规则见 [modes_detail.md](references/modes_detail.md)。

---

## 用前小贴士（诚实说明模型边界）

AI 视频模型并非万能，MadStory 会在输出里主动提醒风险（标注 `[模型可执行]` 与 `[导演参考]`），建议记住这 4 条实用经验：

1. **预算敏感可切 2.0，复杂场景优先 2.5**：Seedance 2.5 支持 30 秒单段、复杂动作、多人同框和 10+ 语种口型；降级到 2.0 建议单镜头控制在 10 秒以内，避免复杂打斗或多人同框。
2. **动态强度别上来就拉满**：`Motion Strength` 建议从 `2–3` 起步，确认人物和物体不变形后再微调（≥6 容易出现画面融化）。
3. **跨平台使用需微调参数**：Runway / Kling / Sora 可直接借用 MadStory 给出的画面与运镜描述，但具体权重值和负面词语法需按各平台要求自行调整。
4. **越用越准的小技巧**：生成出来的视频如果出现人脸漂移或标签模糊，直接把问题回告给 MadStory（它会记入 `DEFECT_LOG`），下一次会自动在提示词里为你加上针对性防护。

---

## 开发者与完整资料

<details>
<summary>展开查看：8 阶段导演工作流、仓库目录结构与本地校验命令</summary>

### 8 阶段推导工作流（Phase 0–7 + 3.5）

1. **Phase 0（意图澄清）** → 确认创作模式、参考素材策略与时长是否够用。
2. **Phase 1–3（创意、节奏与构图）** → 锁定主体动作、时间轴/剪辑方式（L-Cut / J-Cut / Match Cut）与画幅景别。
3. **Phase 3.5（表演与调度，确认节点）** → 设定走位（Blocking）、视线匹配、反应镜头与潜台词，经你确认后再定镜头。
4. **Phase 4–6（运镜、光影与声音）** → 确定主运镜、动态强度、布光风格与声音层次（Diegetic / Non-Diegetic）。
5. **Phase 7（最终合成）** → 输出 4 段式提示词、`ENGINE_VERSION`、`NEGATIVE_PROMPT`、`TIMESTAMP_CONTROL`、`KNOWN_RISKS` 与 `DEFECT_LOG` 模板。

详见 [SKILL.md](SKILL.md)、[phases_detail.md](references/phases_detail.md)、[seedance_25_rules.md](references/seedance_25_rules.md)、[seedream_4x_rules.md](references/seedream_4x_rules.md) 与 [pre_flight_checklist.md](references/pre_flight_checklist.md)。

### 仓库目录结构

```text
mad-story/
├── SKILL.md                          # 技能主定义 v3.8.0
├── README.md / README_EN.md          # 中英文文档
├── CHANGELOG.md                      # 版本变更记录
├── CONTRIBUTING.md                   # 贡献指南
├── SECURITY.md / PRIVACY.md          # 安全与隐私说明
├── CODE_OF_CONDUCT.md                # 社区行为准则
├── .github/                          # CI 工作流与 Issue/PR 模板
├── references/                       # 规则库、模式、阶段、术语、预检清单与示例
├── assets/
│   ├── social-preview.png            # 仓库封面海报（1280×640，右下角含 QOMOB Logo）
│   ├── cheat_sheet.json              # 参数速查单一数据源
│   ├── storyboard_template.html      # 分镜预览 HTML 模板
│   └── brand/qomob-logo.png          # QOMOB.AI 官方原始标识
└── tests/test_skill_integrity.py     # 技能完整性与链接回归测试
```

### 本地完整性测试

```bash
python3 -m unittest discover -s tests -v
```

</details>

- **更多文档**：[更新日志](CHANGELOG.md) · [隐私说明](PRIVACY.md)（纯静态本地指令包，不收集或上传用户数据）· [安全政策](SECURITY.md) · [参与贡献](CONTRIBUTING.md) · [行为准则](CODE_OF_CONDUCT.md)
- **许可说明**：[SKILL.md](SKILL.md) 声明 `license: MIT`（详见 [MIT License](https://opensource.org/licenses/MIT)），仓库根目录独立的 `LICENSE` 文件待仓库所有者确认后补齐；品牌标识版权归属相应权利方，不随开源协议自动授予商标使用权。

---

<p align="center">
  <img src="assets/brand/qomob-logo.png" alt="Developed by QOMOB.AI" width="160">
</p>

<p align="center"><strong>MadStory v3.8.0</strong> · Developed by <a href="https://qomob.ai">QOMOB.AI</a> · <a href="https://madstory.ai/">madstory.ai</a></p>
