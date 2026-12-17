# MadStory: Cinema-Grade Storyboard Design Engine v3.8.0

[中文](README.md) | **English**

[![Version: 3.8.0](https://img.shields.io/badge/Version-3.8.0-green.svg)](https://clawhub.ai/qomob/mad-story)
[![Author: QOMOB.AI](https://img.shields.io/badge/Author-QOMOB.AI-blue)](https://qomob.ai)

**MadStory** is a cinema-grade storyboard design Agent Skill for multimodal video and image generation. Through progressive rule loading and an 8-phase director workflow (Phase 0–7 including Phase 3.5 performance blocking), it turns a rough creative idea into structured prompts covering composition, camera movement, lighting, acting direction, sound design, and negative constraints.

- **Native video engines**: Seedance 2.5 (default baseline) / Seedance 2.0 (cost-sensitive fallback)
- **Native image engines**: Seedream 4.0 / 4.5 / 5.0 Lite / 5.0 Pro
- **Compatible reference targets**: Runway / Kling / Sora (engine-specific parameters must be adapted by the user)
- **Website**: [madstory.ai](https://madstory.ai/) · **ClawHub**: [qomob/mad-story](https://clawhub.ai/qomob/mad-story)

---

## Core Design Principles

| Dimension | Typical Prompt Templates | MadStory v3.8.0 |
|-----------|--------------------------|-----------------|
| **Workflow** | Single-shot template filling | Director pipeline: blocking & eyeline + editing theory + sound taxonomy |
| **Honest boundaries** | Claims universal capability | Separates `[模型可执行]` (model-executable) vs `[导演参考]` (director guidance) |
| **Dual-version rules** | Unversioned assumptions | Calibrated for Seedance 2.5 (default) vs 2.0 (fallback) across 11 creative modes |
| **Feedback loop** | Static one-off output | `DEFECT_LOG` accumulates generation defects per mode to harden future prompts |
| **Progressive loading** | Dumps everything into context | Layer 0 ([SKILL.md](SKILL.md)) always loaded; Layer 1/2 loaded on demand |

> Full version history is recorded in [CHANGELOG.md](CHANGELOG.md).

---

## 11 Creative Modes

| # | Mode | Use Case | Input | Key Constraints |
|---|------|----------|-------|-----------------|
| 0 | **Creative Exploration** | Concept & style experiments | Text-to-Video | Generate-and-Filter + Tournament scoring |
| 1 | **E-Commerce Product** | Product showcase & motion | Image-to-Video | Preserve product geometry and label legibility |
| 2 | **UGC Native Ads** | Feed ads & creator-style clips | Reference-to-Video | Facial consistency and natural hand gestures |
| 3 | **Cinematic Brand Film** | Brand stories & launch teasers | Text / Image | Motivated camera intent and coherent lighting |
| 4 | **Multi-Shot Narrative** | Full story arcs & extended clips | Reference-to-Video | Cross-shot consistency; 2.5 supports up to 180s / +60s extend / seamless cuts |
| 5 | **One-Shot (Continuous)** | Spatial walkthroughs | Image sequence (2–10) | Spatial continuity; 2.5 supports up to 30s single take |
| 6 | **Viral Replicate** | Reference remake & remix | Reference + Image | Style transfer, subject swap, green screen / BGM separation |
| 7 | **Agent Mode** | Zero-experience one-line brief | Text-to-Video | Automatic intent decomposition and mode routing |
| 8 | **Short Drama** | AI micro-dramas & novel adaptation | Reference + Script | Stage A–H pipeline + multi-character & multilingual support |
| 9 | **Smart Edit** ⭐ | Local removal/replacement/angle/BGM split | Existing Video | Targeted edits with explicit preservation locks |
| 10 | **White-Model Previs** ⭐ | Maya/Blender clay-render previz | White-model Video + Image | Camera/space/blocking fidelity with coarse/fine control |

> ⭐ Requires Seedance 2.5; unavailable when falling back to Seedance 2.0. Details in [modes_detail.md](references/modes_detail.md).

---

## Storyboard Derivation Pipeline (Phase 0–7 + 3.5)

| Phase | Scope | Output |
|-------|-------|--------|
| **Phase 0** | Mode selection & intent check | Confirmed mode + input strategy + duration sufficiency check |
| **Phase 1** | Core creative lock | Subject + Action |
| **Phase 2** | Timeline & pacing | Timeline + keyframes + editing cuts (L-Cut / J-Cut / Match Cut) |
| **Phase 3** | Visual composition | Framing, aspect ratio, focal depth |
| **Phase 3.5** | Performance & blocking | Blocking, eyeline match, reaction shots, subtext (with executability tags) |
| **Phase 4** | Camera movement | Camera motion + Motion Strength (paused for confirmation after Phase 3.5) |
| **Phase 5** | Lighting & texture | Lighting setup + visual style preset |
| **Phase 6** | Sound design | Diegetic / Non-Diegetic / Trans-diegetic sound & BGM |
| **Phase 7** | Final synthesis | 4-part prompt + `ENGINE_VERSION` + `NEGATIVE_PROMPT` + `TIMESTAMP_CONTROL` + `KNOWN_RISKS` + `DEFECT_LOG` |

> See [phases_detail.md](references/phases_detail.md) and [pre_flight_checklist.md](references/pre_flight_checklist.md).

---

## Installation & Quick Start

### 1. Install the Skill

Clone this repository into your Agent Skills directory (for example `~/.agents/skills/mad-story`):

```bash
git clone https://github.com/qomob/madstory.git ~/.agents/skills/mad-story
```

Also listed on [ClawHub (qomob/mad-story)](https://clawhub.ai/qomob/mad-story). `SKILL.md` lists Trae IDE, OpenClaw, Dify, Coze, and Claude Desktop / MCP as target hosts (verify exact host installation paths and behavior independently).

### 2. Local Integrity Verification

Run the zero-dependency Python 3 standard-library test suite to verify `SKILL.md` frontmatter, referenced files, JSON/HTML assets, and relative Markdown links:

```bash
python3 -m unittest discover -s tests -v
```

---

## Known Model Limitations & Feedback Loop

| Limitation | Seedance 2.0 | Seedance 2.5 | Mitigation |
|------------|--------------|--------------|------------|
| **Duration decay** | Degrades after 8–12s | Holds consistency through 30s | Prefer ≤10s on 2.0; 30s viable on 2.5 |
| **Complex motion** | Multi-step actions deform | Improved physical interaction | Use slower pacing and cutaways on 2.0 |
| **Cross-shot consistency** | Inconsistent across runs | Significantly improved cuts | Generate multiple takes on 2.0 |
| **Motion Strength** | Values ≥6 risk warping | Still sensitive at extremes | Start at 2–3 and scale up cautiously |
| **Negative prompts** | `no xxx` is unreliable | Better response to explicit bans | Combine with `DEFECT_LOG` risk tracking |
| **Multi-person / Languages** | Face drift & mispronunciation | 10+ native languages & multi-ref | Use 2.5 for multi-character or multilingual scenes |

---

## Repository Layout

```text
mad-story/
├── SKILL.md                          # Skill definition v3.8.0 (Layer 0)
├── README.md / README_EN.md          # Bilingual documentation
├── CHANGELOG.md                      # Release changelog
├── CONTRIBUTING.md                   # Contribution workflow
├── SECURITY.md                       # Security reporting policy
├── PRIVACY.md                        # Privacy & data handling scope
├── CODE_OF_CONDUCT.md                # Community conduct guidelines
├── .github/
│   ├── workflows/ci.yml              # GitHub Actions integrity checks
│   ├── ISSUE_TEMPLATE/               # Bug & feature templates
│   └── pull_request_template.md      # PR review checklist
├── references/                       # Rules, modes, phases, terminology, examples
├── assets/
│   ├── cheat_sheet.json              # Parameter lookup data source
│   ├── storyboard_template.html      # HTML storyboard preview template
│   └── brand/                        # QOMOB.AI & SkillBuddy original brand logos
└── tests/
    └── test_skill_integrity.py       # Skill structure, JSON, and link tests
```

---

## Privacy, Security, Governance & License

- **Privacy**: This skill consists of static Markdown prompts, JSON data, and an HTML preview template. It runs no background service and collects no telemetry; prompts and media are processed exclusively by your chosen AI host and video/image platform. See [PRIVACY.md](PRIVACY.md).
- **Security & Governance**: See [SECURITY.md](SECURITY.md), [CONTRIBUTING.md](CONTRIBUTING.md), and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- **License status**: [SKILL.md](SKILL.md) specifies `license: MIT` ([MIT License](https://opensource.org/licenses/MIT)). A standalone root `LICENSE` file is deferred pending repository owner confirmation. Brand logos remain the property of their respective owners and are not licensed for third-party reuse under MIT.

---

<p align="center">
  <img src="assets/brand/qomob-logo.png" alt="Developed by QOMOB.AI" width="160">
  <img src="assets/brand/skillbuddy-logo.png" alt="Built with SkillBuddy" width="100">
</p>

<p align="center"><strong>MadStory v3.8.0</strong> · Developed by <a href="https://qomob.ai">QOMOB.AI</a> · Built with <a href="https://skillbuddy.dev">SkillBuddy</a> · <a href="https://madstory.ai/">madstory.ai</a></p>

<!-- skillbuddy-community:start -->

## Join the SkillBuddy community

Connect with AI Skill developers, open-source maintainers and Agent users to discuss Skill development, engineering validation and GitHub releases.

<p align="center">
  <img src="https://skillbuddy.dev/assets/community-qr.png" alt="SkillBuddy community QR code" width="220">
</p>

<p align="center">Scan to join the SkillBuddy community · <a href="https://skillbuddy.dev">Official website</a></p>

<!-- skillbuddy-community:end -->
