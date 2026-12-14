# GPT Image 人物导演（`gpt-image-portrait-suite`）

[English](README.md) | 简体中文

**面向 GPT Image 与 Agent Skills 生态的人物视觉导演插件——涵盖写实肖像摄影、原创二次元/游戏角色设计、参考图驱动编辑与成片质量诊断。**

本项目不是一份静态提示词合集，而是一套经过长期实战打磨的视觉导演工作流：从画面用途、人物身份、机位透视、肢体承重、服装结构与光源动机出发作创作判断；通过渐进式知识按需加载，只在当前画面需要时调取对应专题与案例；出图后结合实片检查面部、关节、布料与编辑漂移，进行有针对性的修正。

---

## 精选作品展示

以下展示图均为作者生成并随本仓库公开发布的实测作品（授权台账见 [`ASSETS_LICENSE.md`](ASSETS_LICENSE.md)），分别对应本项目的六类核心导演能力。

| 电影级写实环境人像 · 清晨站台 | 高定时装棚拍肖像 · 酒红礼服 |
| :---: | :---: |
| ![清晨站台](skills/gpt-image-portrait-director/assets/cases/cinema-platform.jpg) | ![酒红礼服](skills/gpt-image-portrait-director/assets/cases/editorial-burgundy.jpg) |
| 原生 16:9 纵深调度，蓝调晨光与手提油灯暖光的冷暖平衡。（[案例记录](skills/gpt-image-portrait-director/references/cases/cinema-platform.md)） | 单手扶椅的真实承重支点、定向暖边光与可控的缎面高光。（[案例记录](skills/gpt-image-portrait-director/references/cases/editorial-burgundy.md)） |

| 原创游戏角色立绘 · 暗红哥特女王 | 参考图换角编辑 · 雨夜霓虹中的翡翠女王 |
| :---: | :---: |
| ![暗红哥特女王](skills/gpt-image-portrait-director/assets/cases/crimson-gothic-queen.webp) | ![雨夜霓虹中的翡翠女王](skills/gpt-image-portrait-director/assets/cases/neon-rain-supercar-queen.png) |
| 低机位全身剪影辨识度、巨型道具重心平衡、层叠布料与母题呼应。（[案例记录](skills/gpt-image-portrait-director/references/cases/crimson-gothic-queen.md)） | 锁定底图倚车坐姿、剪刀门框景与湿车漆反光，精准替换为原创角色。（[案例记录](skills/gpt-image-portrait-director/references/cases/neon-rain-supercar-queen.md)） |

| 先锋主题艺术指导 · `BIO//ERROR` | 极端透视与材质张力 · 黑曜石风暴 |
| :---: | :---: |
| ![BIO//ERROR](skills/gpt-image-portrait-director/assets/references/bio-error-editorial.webp) | ![黑曜石风暴](skills/gpt-image-portrait-director/assets/references/obsidian-storm.webp) |
| 主题驱动混合媒介主视觉、镀铬双螺旋前后穿插与科学档案排版。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/bio-error-editorial.md)） | 贴地广角仰拍透视缩短，克制人物状态与高速裂变镜面晶体衣摆形成反差。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/obsidian-storm.md)） |

### 更多创意视觉与混合媒介参考

| 借来的天空 | 时间的剖面 |
| :---: | :---: |
| ![借来的天空](skills/gpt-image-portrait-director/assets/references/borrowed-sky.webp) | ![时间的剖面](skills/gpt-image-portrait-director/assets/references/cross-section-of-time.webp) |
| 巨型矩形天幕、纯黑负空间、极小尺度人物与浅水倒影。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/borrowed-sky.md)） | 透明玻璃圆片对角线序列、玫瑰生命周期与指尖虹彩焦散。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/cross-section-of-time.md)） |

| 第十三格漫画 | 白昼梦标本 |
| :---: | :---: |
| ![第十三格漫画](skills/gpt-image-portrait-director/assets/references/thirteenth-comic-panel.webp) | ![白昼梦标本](skills/gpt-image-portrait-director/assets/references/daydream-specimen.webp) |
| 黑白日常分镜撕裂、骑行跨界冲向阳光海岸与彩色轮迹逆渗。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/thirteenth-comic-panel.md)） | 垂直俯拍手账拼贴，纸纤维、铅笔山脉与群青厚涂海水过渡。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/daydream-specimen.md)） |

| 万花筒之外 | 棱镜空间 · `PRISM / 01` |
| :---: | :---: |
| ![万花筒之外](skills/gpt-image-portrait-director/assets/references/beyond-the-kaleidoscope.webp) | ![PRISM / 01](skills/gpt-image-portrait-director/assets/references/prism-01-spatial-collage.jpg) |
| 多尺度肖像切片、巨幅金色虹膜、玻璃切面与纯黑锐角遮挡。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/beyond-the-kaleidoscope.md)） | 极广角伸手透视、指尖虹彩四芒棱镜与黑白棋盘/克莱因蓝异质空间拼贴。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/prism-01-spatial-collage.md)） |

### 氛围厚涂与诗意电影插画系列

| 云从她的肩头经过 | 白色画室 · 风把春天吹进房间 |
| :---: | :---: |
| ![云从她的肩头经过](skills/gpt-image-portrait-director/assets/references/clouds-over-her-shoulder.webp) | ![风把春天吹进房间](skills/gpt-image-portrait-director/assets/references/painterly-atmosphere-three-studies-spring-studio.webp) |
| 16:9 海岸草坡与巨型积云、蓝天大留白、刮刀厚涂云影与随风扬起的夏日剪影。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/clouds-over-her-shoulder.md)） | 高明度象牙白与灰青色温差、牵起白纱的同向风势、水粉干刷与窗外花枝。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/painterly-atmosphere-three-studies.md#白色画室)） |

| 盛夏的风穿过旧车站 | 春天从雪山脚下醒来 |
| :---: | :---: |
| ![盛夏的风穿过旧车站](skills/gpt-image-portrait-director/assets/references/summer-wind-old-station.webp) | ![春天从雪山脚下醒来](skills/gpt-image-portrait-director/assets/references/spring-at-the-foot-of-snow-mountains.webp) |
| 同一片树影穿过人物、长椅与木地板，窗框与铁轨斜线把视线引向明亮远山。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/summer-wind-old-station.md)） | 淡紫呼应雪山阴影、长裙与野花，冰川溪流蜿蜒贯通前景花丛与远景雪峰。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/spring-at-the-foot-of-snow-mountains.md)） |

| 蓝色海风 · 黄昏防波堤 | 雨夜电车 · 最后一班电车 |
| :---: | :---: |
| ![蓝色海风](skills/gpt-image-portrait-director/assets/references/painterly-atmosphere-three-studies-blue-sea.webp) | ![雨夜电车](skills/gpt-image-portrait-director/assets/references/painterly-atmosphere-three-studies-last-tram.webp) |
| 大面积群青厚涂海面与朱红外套飘带横切，配合极窄暮霞留出情绪张力。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/painterly-atmosphere-three-studies.md#蓝色海风)） | 低照度墨绿与炭灰空车厢纵深、雨窗散景灯斑与边缘消融的静谧氛围。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/painterly-atmosphere-three-studies.md#雨夜电车)） |

### 主题奇观与自然幻想插画系列

| 深海遗失的星空 | 午夜盛开的异色梦境 |
| :---: | :---: |
| ![深海遗失的星空](skills/gpt-image-portrait-director/assets/references/deep-sea-lost-starlight.webp) | ![午夜盛开的异色梦境](skills/gpt-image-portrait-director/assets/references/midnight-blooming-neon-orchid.webp) |
| 水母同时作为环境光源、透明薄膜材质与服装结构，深靛蓝暗底衬托局部生物荧光。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/deep-sea-lost-starlight.md)） | 午夜紫与深墨绿承托荧光洋红与翠绿撞色，独立角色脸模配合兰花飞蛾的螺旋包围构图。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/midnight-blooming-neon-orchid.md)） |

| 她在墨色中豢养太阳 | 她听见了光的颜色 |
| :---: | :---: |
| ![她在墨色中豢养太阳](skills/gpt-image-portrait-director/assets/references/ink-goldfish-abstract-fluid.webp) | ![她听见了光的颜色](skills/gpt-image-portrait-director/assets/references/iridescent-dragonfly-optical-space.webp) |
| 流体水墨与金色游鱼直接构成抽象环境图形，暖白大留白、S 形动线与克制金黑配色。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/ink-goldfish-abstract-fluid.md)） | 巨大透明蜻蜓翼膜前景重写空间透视，深孔雀绿托底，翼膜衣裙水幕共享虹彩光学规律。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/iridescent-dragonfly-optical-space.md)） |

| 雨停在她的眼睛里 | 她偷走了黄昏的颜色 |
| :---: | :---: |
| ![雨停在她的眼睛里](skills/gpt-image-portrait-director/assets/references/natural-fantasy-triptych-rain-in-her-eyes.webp) | ![她偷走了黄昏的颜色](skills/gpt-image-portrait-director/assets/references/natural-fantasy-triptych-dusk-thief.webp) |
| 自然幻想组绘画质感基准：清冷东方脸型、雨后伞面与山茶自然框景及克制的厚涂笔触。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/natural-fantasy-triptych.md)） | 雀斑俏皮角色与弯月暮霞共构，飘动裙摆直接融入晚霞色彩与笔触层次。（[详情与原词](skills/gpt-image-portrait-director/references/reference-cards/natural-fantasy-triptych.md)） |

---

## 与普通提示词集合的核心区别

- **视觉导演级创作判断**：从画面用途、视觉焦点、镜头几何、重心支点与合理光源出发，而非堆砌空洞的画质形容词。
- **摄影、姿态、光影与服装结构专题**：拆分为[摄影导演](skills/gpt-image-portrait-director/references/direction.md)、[姿势设计](skills/gpt-image-portrait-director/references/pose-design.md)、[服装结构](skills/gpt-image-portrait-director/references/outfit-design.md)、[脸部审美基线](skills/gpt-image-portrait-director/references/face-baselines.md)与[六种成片路线](skills/gpt-image-portrait-director/references/styles.md)，按需调用。
- **原创二次元与游戏角色设计**：围绕职业与世界观建立剪影识别点、道具与动作动机、内外层衣装受力连接及多角色区分度（[角色设计](skills/gpt-image-portrait-director/references/game-character-design.md)）。
- **视觉资产索引与艺术表现机制索引双入口**：内置可检索的[视觉资产索引](skills/gpt-image-portrait-director/references/visual-reference.md)（39 张授权明晰的随包原图：37 张作者原创生成图 + 2 张 Shisei CC0 姿势线稿，以及 26 余份独立文字视觉分析卡），并配套按画面问题直达手法的[艺术表现机制索引](skills/gpt-image-portrait-director/references/visual-mechanisms.md)，方便跨题材借用光影、构图与媒介关系而不被单一模板锚定。
- **多图职责分工、跨题迁移与证据型拆图**：逐图明确底图锁定位、换角/换装职责、局部修改边界与跨宿主读图降级策略；支持按手法跨题材/跨媒介迁移，并从可指认的视觉依据切入拆图（[参考图与编辑](skills/gpt-image-portrait-director/references/reference-edit.md)）。
- **基于实片的成片诊断与防串稿修正**：对照实际成片核查面部漂移、手部与关节解剖、服装接缝、光影一致性、动作/情绪多义歧义与编辑溢出，优先执行单变量定点修复并避免把试稿串成下一次底图（[成片诊断](skills/gpt-image-portrait-director/references/portrait-quality.md)）。
- **公开基线与个人偏好解耦**：公开版默认采用中立通用的 [`preferences.md`](skills/gpt-image-portrait-director/references/preferences.md)，并提供 [`preferences.example.md`](skills/gpt-image-portrait-director/references/preferences.example.md) 方便沉淀个人长期审美偏好。

---

## 渐进式知识加载结构

日常对话仅加载精简的 `SKILL.md`，具体专题、案例和文字卡全部按本轮任务需要读取，避免无谓消耗上下文：

```text
gpt-image-portrait-suite/
├── plugin.json                              # Agent Plugins 1.0 主清单（ChatGPT / Codex）
├── .codex-plugin/plugin.json                # Codex 兼容清单
├── .claude-plugin/{plugin,marketplace}.json # Claude Code 插件与市场清单
├── .agents/plugins/marketplace.json         # Agent Plugins 市场清单
└── skills/gpt-image-portrait-director/
    ├── SKILL.md                             # 核心导演机制与按需资料路由
    ├── references/
    │   ├── direction.md                     # 摄影构图、机位、布光与空间层次
    │   ├── game-character-design.md         # 原创二次元/游戏角色设计
    │   ├── reference-edit.md                # 参考图职责、换角、换装、局部改图与拆图
    │   ├── portrait-quality.md              # 成片质量诊断与漂移修复
    │   ├── styles.md / flat-color.md        # 六路线指南 + 平涂与赛璐珞专题
    │   ├── pose-design.md / outfit-design.md / face-baselines.md / bold-direction.md
    │   ├── preferences.md                   # 公开版中立偏好起点（可直接编辑自定义）
    │   ├── preferences.example.md           # 个性化偏好配置示例
    │   ├── visual-reference.md              # 统一视觉资产索引
    │   ├── visual-mechanisms.md             # 按画面问题直达手法的艺术表现机制索引
    │   ├── sources.md                       # 上游归因、许可与专业资料入口
    │   ├── cases/                           # 实测生成与编辑案例详情
    │   └── reference-cards/                 # 原创艺术指导大片卡与独立文字视觉分析卡
    └── assets/
        ├── cases/                           # 9 张作者原创实测案例图
        ├── references/                      # 28 张原创艺术指导、厚涂与幻想图 + 2 张 CC0 姿势线稿
        └── licenses/                        # 上游 MIT 与 CC0 许可正文
```

---

## 安装方式

按你使用的宿主选择对应方式：

### 1. ChatGPT 插件（推荐，支持端到端原生生图与编辑）

- **上传 `.zip` 插件包**：前往 [GitHub Releases](https://github.com/ttttsdaf/gpt-image-portrait-suite/releases) 下载 `gpt-image-portrait-suite-v1.3.0.zip`，在 ChatGPT 插件管理中通过 **Upload plugin** 上传安装。
- **从 GitHub 导入市场**（Team / Enterprise 后台）：在 **Admin → Plugins → Import marketplace** 中绑定 `https://github.com/ttttsdaf/gpt-image-portrait-suite`。

### 2. OpenAI Codex（CLI / Desktop / IDE）

```bash
codex plugin marketplace add ttttsdaf/gpt-image-portrait-suite
```

也可从 Releases 下载 `gpt-image-portrait-suite-v1.3.0.tar.gz`，或直接将 `skills/gpt-image-portrait-director` 复制到 `.agents/skills/`。

### 3. Claude Code

```text
/plugin marketplace add ttttsdaf/gpt-image-portrait-suite
/plugin install gpt-image-portrait-suite@gpt-image-portrait-suite
```

### 4. 通用 Agent Skills CLI（Codex / Claude Code / Cursor / Antigravity 等）

```bash
npx skills add ttttsdaf/gpt-image-portrait-suite --skill gpt-image-portrait-director
```

---

## 使用示例

- **写实人像创作**：*“帮我导演一张 16:9 电影感写实人像：清晨细雨的复古火车站台，人物手提黄铜油灯，蓝灰冷调晨光与暖色提灯形成反差，直接生成。”*
- **原创二次元游戏角色**：*“设计一个原创成年幻想角色——深海测绘官，用职业道具建立剪影识别点，区分哑光厚料与半透明外层材质，出 3:4 半厚涂立绘。”*
- **参考图换角**：*“把附带的图片作为底图，锁定倚车坐姿、剪刀门构图和雨夜霓虹反光，只替换成一个原创银发机能风女角色。”*
- **局部修图防漂移**：*“图 1 为底图，仅把右肩翻领上的银色圆形徽章改为同尺寸的珐琅蓝三角徽章并贴合布料折线，人物、衣褶和背景全部锁定。”*
- **成片质量诊断**：*“帮我诊断这张成片在手部解剖、光线方向和服装接缝上的问题，并给出只修关键缺陷的定点改图提示词。”*

---

## 宿主兼容性边界

能读取 `SKILL.md` **不等于**宿主具备本地看图或原生生图能力，三层能力区分如下：

| 能力层 | ChatGPT Plugin | Codex | Claude Code | 其他 Agent Skills 宿主 |
|---|:---:|:---:|:---:|:---:|
| Skill 加载与渐进式文档读取 | 支持 | 支持 | 支持 | 支持 |
| 访问包内参考图（`assets/`） | Work / 托管容器可直接读取；纯网页聊天需手动上传附图 | 支持（`view_image` / `-i`） | 支持（多模态 `Read`） | 视宿主文件/视觉工具而定 |
| 原生 GPT Image 生图与编辑 | 支持 | 支持（`image_gen`） | 不支持原生生图（输出提示词、拆图与诊断，可外接生图 MCP/CLI） | 视宿主是否内置生图工具而定 |

完整兼容性说明与实测范围见 [`COMPATIBILITY.md`](COMPATIBILITY.md)。

---

## 个性化审美配置

如需定制自己的默认画幅、常用媒介、光线倾向、优先参考案例或常驻避坑项，只需编辑 [`skills/gpt-image-portrait-director/references/preferences.md`](skills/gpt-image-portrait-director/references/preferences.md)（写法见 [`preferences.example.md`](skills/gpt-image-portrait-director/references/preferences.example.md)），无需改动核心技能文档。

---

## 许可协议与资产治理

- **Skill、文档与维护脚本**：采用 [MIT License](LICENSE)（`Copyright (c) 2026 ttttsdaf`）。
- **图片资产与上游归因**：逐项记录于 [`ASSETS_LICENSE.md`](ASSETS_LICENSE.md)。原私有迭代版（`v2.0.28`–`v2.0.47`）中无法确认再分发授权或无原提示词的外部参考图已在公开发布前排除，仅保留其独立文字视觉分析卡以延续创作知识价值。
