# MadStory — Turn a One-Line Idea into Cinema-Grade Storyboard Prompts

[中文](README.md) | **English**

[![Version: 3.8.0](https://img.shields.io/badge/Version-3.8.0-green.svg)](https://clawhub.ai/qomob/mad-story)
[![Author: QOMOB.AI](https://img.shields.io/badge/Author-QOMOB.AI-blue)](https://qomob.ai)

![MadStory Cover](assets/social-preview.png)

**Describe what you want to film in plain language, and MadStory guides you step by step through framing, camera motion, lighting, acting, and sound to output ready-to-paste prompts for Seedance and Seedream.** Natively calibrated for Seedance 2.5 (default) / 2.0 and Seedream 4.x–5.0 Pro, with compatible starting prompts you can adapt for Runway, Kling, or Sora.

- **Product & ad videos**: Plans e-commerce showcases, UGC creator ads, and brand films while guarding product label readability and facial consistency.
- **Multi-shot stories & AI short dramas**: Organizes character locks, cross-shot continuity, pacing, and audio cues so scenes stay coherent.
- **Targeted video edits, white-model previs & image prompts**: Supports Seedance 2.5 smart editing/BGM separation/3D clay renders as well as Seedream image prompts.

---

## Quick Start in 30 Seconds

### 1. Install the Skill

- **Option A (No terminal needed)**: Click `Code → Download ZIP`, extract as `mad-story/`, and place it in your AI assistant's Skills folder—or install via [ClawHub (qomob/mad-story)](https://clawhub.ai/qomob/mad-story).
- **Option B (Git CLI)**:

```bash
git clone https://github.com/qomob/madstory.git ~/.agents/skills/mad-story
```

> Listed target hosts in `SKILL.md` include Trae IDE, OpenClaw, Dify, Coze, and Claude Desktop / MCP (verify exact loading paths in your client). Website: [madstory.ai](https://madstory.ai/).

### 2. Try This Prompt Right Away

Once MadStory is loaded in your AI assistant, send a plain request like:

> **You type**: `Create a 30-second cinematic cyberpunk samurai storyboard in the rain using Seedance 2.5`

**What MadStory does next**:
1. Confirms the mode (e.g., Cinematic Brand Film) and checks whether 30s fits your story beats.
2. Walks you through subject action, timeline pacing, and framing—and pauses once after **blocking & performance cues** so you approve before locking camera motion and sound.
3. Outputs a **ready-to-paste Seedance 2.5 prompt** (example below in Chinese as used natively in Seedance 2.5, or adapted to your target prompt language):

> **Ready-to-paste prompt example (Seedance 2.5 4-part structure)**
>
> 【素材描述】@图片1 锁定主角面部特征。【一句话概述】雨夜赛博武士穿行霓虹街道，侧面跟拍，电影感红蓝对比色调。【具体情节描述】0-10s 武士从巷口缓步走出，霓虹光斑在积水倒影中闪烁；10-20s 侧跟拍，武士拔刀转身，雨丝被刀锋切开；20-30s 收刀入鞘，镜头拉远揭示赛博城市全景。【全局补充】机位保持侧面平移跟拍；环境为雨夜霓虹街道，湿润反光质感；整体低频电子音效+雨声；电影感红蓝对比色调。禁止生成字幕、禁止生成 BGM、禁止物体融化。

<details>
<summary>View full structured JSON output examples (Seedance 2.5 video + Seedream 4.5 image)</summary>

#### Video Mode (Seedance 2.5)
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

#### Image Mode (Seedream 4.5)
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

## Choose by What You Want to Make (11 Modes)

| What You Want to Make | How to Ask MadStory | Mode & Scope |
|---|---|---|
| Turn one vague sentence into a full plan | "Use Agent mode to plan this from scratch" | **Agent Mode** (automatic routing) |
| Brainstorm concepts and visual styles | "Explore 3 cinematic visual directions first" | **Creative Exploration** |
| Animate a product photo without warping labels | "Make an e-commerce product motion video" | **E-Commerce Product** |
| Create UGC talking-head or creator feed ads | "Create a UGC creator ad script and shot prompt" | **UGC Native Ads** |
| Direct a 30s brand film or launch teaser | "Design a 30s cinematic brand launch film" | **Cinematic Brand Film** |
| Build a multi-shot story or long narrative | "Plan a 60s multi-shot narrative sequence" | **Multi-Shot Narrative** (2.5 supports up to 180s) |
| Film a continuous spatial walkthrough | "Design a one-shot walkthrough using 5 photos" | **One-Shot** (2–10 reference images) |
| Remake a viral reference with a new subject | "Replicate this camera rhythm with a new character" | **Viral Replicate** (green screen / BGM split) |
| Adapt a novel or script into a multi-episode drama | "Break this story into a 3-episode short drama" | **Short Drama** (character locks & multilingual) |
| Remove/replace objects or change lighting in existing video | "Remove the bystander and shift lighting to dusk" | **Smart Edit** ⭐ (Seedance 2.5 only) |
| Render a Maya/Blender clay animation with real lighting | "Turn this white-model previs video into cinematic footage" | **White-Model Previs** ⭐ (Seedance 2.5 only) |
| Generate posters, text layouts, or PNGs with alpha | "Create a Seedream 5.0 Pro poster prompt" | **Image Mode** (Seedream 4.0–5.0 Pro) |

> ⭐ Requires Seedance 2.5; unavailable when falling back to Seedance 2.0. Details in [modes_detail.md](references/modes_detail.md).

---

## Practical Tips & Honest Model Limits

1. **Use 2.5 for complex scenes, 2.0 only for simple short clips**: Seedance 2.5 handles 30s takes, multi-person references, and 10+ native languages; when falling back to 2.0, keep shots ≤10s and avoid complex multi-step actions or crowded frames.
2. **Start Motion Strength low (2–3)**: Values ≥6 increase deformation risk; scale up only after checking stability.
3. **Other video platforms require manual tuning**: Prompts work as a starting point for Runway, Kling, or Sora, but strength scales and negative syntax differ per platform.
4. **Report defects to improve the next take**: If a generated clip has face drift or blurry labels, tell MadStory—it logs the issue under `DEFECT_LOG` and strengthens future negative constraints.

---

## Developer & Governance Reference

<details>
<summary>Expand: 8-phase workflow, repository layout, and integrity test command</summary>

### 8-Phase Director Pipeline (Phase 0–7 + 3.5)

- **Phase 0**: Mode selection, input strategy, and duration sufficiency check.
- **Phase 1–3**: Subject/action lock, timeline pacing + editing cuts (L-Cut / J-Cut / Match Cut), and composition.
- **Phase 3.5**: Performance blocking, eyeline match, reaction shots, and subtext (pauses for user confirmation).
- **Phase 4–6**: Camera movement + Motion Strength, lighting presets, and Diegetic/Non-Diegetic sound design.
- **Phase 7**: Final 4-part prompt synthesis, `NEGATIVE_PROMPT`, `TIMESTAMP_CONTROL`, `KNOWN_RISKS`, and `DEFECT_LOG` template.

See [SKILL.md](SKILL.md), [phases_detail.md](references/phases_detail.md), [seedance_25_rules.md](references/seedance_25_rules.md), [seedream_4x_rules.md](references/seedream_4x_rules.md), and [pre_flight_checklist.md](references/pre_flight_checklist.md).

### Repository Layout

```text
mad-story/
├── SKILL.md                          # Skill definition v3.8.0
├── README.md / README_EN.md          # Bilingual documentation
├── CHANGELOG.md                      # Version history
├── CONTRIBUTING.md                   # Contribution guide
├── SECURITY.md / PRIVACY.md          # Security & privacy scope
├── CODE_OF_CONDUCT.md                # Community guidelines
├── .github/                          # CI workflow and Issue/PR templates
├── references/                       # Rules, modes, phases, terminology, examples
├── assets/
│   ├── social-preview.png            # Cover poster (1280x640, QOMOB logo at bottom-right)
│   ├── cheat_sheet.json              # Parameter lookup data source
│   ├── storyboard_template.html      # HTML storyboard preview template
│   └── brand/qomob-logo.png          # Original QOMOB.AI brand logo
└── tests/test_skill_integrity.py     # Integrity and link regression tests
```

### Local Integrity Verification

```bash
python3 -m unittest discover -s tests -v
```

</details>

- **Documentation**: [Changelog](CHANGELOG.md) · [Privacy](PRIVACY.md) (static prompt/asset pack; collects no telemetry) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of Conduct](CODE_OF_CONDUCT.md)
- **License status**: [SKILL.md](SKILL.md) specifies `license: MIT` ([MIT License](https://opensource.org/licenses/MIT)). A standalone root `LICENSE` file is deferred pending owner confirmation. Brand logos remain the property of their respective owners and are not licensed under MIT.

---

<p align="center">
  <img src="assets/brand/qomob-logo.png" alt="Developed by QOMOB.AI" width="160">
</p>

<p align="center"><strong>MadStory v3.8.0</strong> · Developed by <a href="https://qomob.ai">QOMOB.AI</a> · <a href="https://madstory.ai/">madstory.ai</a></p>
