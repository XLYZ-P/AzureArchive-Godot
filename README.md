# AzureArchive · Godot 复刻

**v0.0.1a**　·　Godot 4.7 纯 GDScript　·　MIT License　·　Windows / Android 可运行

用 Godot 4 复刻 [AzureArchive](https://aadoc.foxxlight.top/)（AA，《蔚蓝档案》非官方剧情编辑器 + 播放器），
完整支持 AA 的 **项目文件格式 `.aap`** 与 **资源包 / 自定义资源格式**；附带可视化节点编辑器、剧情播放器、
AA 官方资源包转换工具与 5 篇逆向格式规范。

> 粉丝向技术复刻（非官方），与 Foxxlight（狐光体）、Yostar、Nexon 无任何关联。
> 本项目**不附带**《蔚蓝档案》任何官方图片 / 音频 / Spine 素材；AA 素材版权归各自作者。
> 第三方内容与许可见 [NOTICE.md](NOTICE.md)。

---

## 效果预览

| 目录界面 | 剧情播放器（无资源包时用占位素材） |
|---|---|
| ![目录界面](docs/screenshots/01-main.png) | ![播放器](docs/screenshots/02-player.png) |

| 选项演出 | 节点式编辑器 |
|---|---|
| ![选项](docs/screenshots/03-choice.png) | ![编辑器](docs/screenshots/04-editor.png) |

> 截图为实际渲染（1920×1080，headless + Xvfb）。未安装 AA 官方资源包时，背景 / 立绘使用
> 程序化占位素材；安装 `aa_pack` 或自定义资源后显示真实素材。

---

## 功能

### 格式兼容（核心）

| 能力 | 状态 |
|---|---|
| 读取 `.aap` 工程（Newtonsoft JSON：`$type`、字段顺序、`GUID`、连线、画布坐标、16 槽选项、6 槽角色） | ✅ 字面级兼容 |
| 写回 AA 可打开的 `.aap`（字段顺序 / `$type` / 未知字段与 null 保留 / float32 坐标） | ✅ |
| `#额外指令` 全表：`#wait` `#bgshake` `#zmc` `#st/#stm/#clearST` `#hidemenu/#showmenu` `#N;m/#N;hide/#N;al|ar|a|dl|dr|d/#N;fx` `#nextepisode` … | ✅ |
| 对话框内联标记：`[size=…]` `[RRGGBBAA]…[-]` `[ruby=…]`、嵌套与配平 | ✅ |
| 编译器自动指令推导（走位 / 隐藏 / 进出场 / 气泡 / 动作 / 自动等待 / `#nextepisode`） | ✅ 直接解释 `.aap`，无需编译 `.aas` |
| AA 编译产物 `.aas`（FlatBuffers 二进制） | ❌ 无公开 schema，不解析 |
| `transition` 61 条、`bgEffect` 26 条 ID 表、emoticon / action / appear / shapeOverride | ✅ 完整枚举 |

### 剧情播放器

- 背景切换与过渡（Fade / Fade White / Crossfade；特殊过渡近似退化）、BGM / SE / 语音、`bgmId=999` 静音
- 5 个立绘位 + 无立绘说话槽：表情（faceId）、走位、进出场、高亮 / 变暗、气泡、动作、形状（sig / black / closeup）
- 对话框打字机 + 姓名 / 昵称、内联富文本、语音同步
- 选项（含重复连线）、出口 Ending / 未完待续 / 下回预告场景衔接
- AUTO 自动播放、快进、历史记录（backlog）、`Esc` 退出；缺资源时程序化占位，不崩溃

### 节点式编辑器（GraphEdit）

- 入口 / 脚本 / 选择 / 出口四类节点，拖动、连线、右键划断、删除校验、缩放与 zoom-to-fit
- 检查器覆盖全部 `ScriptData` 字段：脚本列表、6 栏位属性、环境（背景 / 过渡 / BGM / 弹出图 / 音效 / 语音 / 地点）、额外指令
- 选择节点选项文本 = 出边数（支持重复连线）；出口 Ending / 下回预告；入口标题序号
- 新建 / 打开 / 保存 / 另存（保持 AA 字段顺序）、编译预览、撤销重做、自动保存开关

### 资源系统

- **AA 数据目录布局**：`projects/ saves/ overrides/ assets/ packs/ settings/`
- **自定义资源 `manifest.json`**：角色（Spine / PNG / 别名 / 无立绘）、语音、弹出图、音效、背景、BGM
- **覆盖优先级**：`aa_pack` < 全局 `overrides/` < 工程 / 存档同名本地文件夹
- **`aa_pack` 开放资源包**（`catalog.json` + 素材目录；zip / 文件夹），支持安装、启用、卸载
- **AA 官方资源包转换**：`tools/extract_aa_pack.py`（Python + UnityPy）把 Unity Addressables 资源包
  转成 `aa_pack`；支持 Texture / Audio / TextAsset / Spine / manifest 与 Addressables catalog 缓存布局
- 缺资源一律返回占位（`meta.aa_placeholder=true`），播放不中断

### 构建产物

| 平台 | 产物 | 说明 |
|---|---|---|
| Windows | `AzureArchiveGodot.exe`（约 118 MB） | 单文件自包含，双击运行 |
| Android | `AzureArchive-Godot.apk`（约 39 MB，arm64-v8a） | 应用名「AzureArchive Godot」，minSdk 24 / targetSdk 36，自签 |
| Linux arm64 | `AzureArchiveGodot-linux-arm64` + `.pck` | 验证打包链路用 |

---

## 快速开始

### 方式 A：直接运行发布版（推荐）

前往 **GitHub Releases** 下载：

- Windows：`AzureArchiveGodot.exe` — 双击即玩，无需安装
- Android：`AzureArchive-Godot.apk` — 允许未知来源后安装

首次启动会创建数据目录（见下）。点「**载入内置示例工程**（内置为合成演示工程）」可立刻体验播放器与编辑器；
想用真实 AA 剧本，运行 `python3 scripts/fetch_fixtures.py` 后导入 `.aap`。

### 方式 B：从源码运行

1. 安装 **Godot 4.7**（标准版即可，无需 .NET / mono）
2. 用 Godot 打开 `project.godot`，按 `F5`
3. 没有 `.aap` 工程？点「载入内置示例工程」，或把工程（连同同名自定义资源文件夹）放进 `projects/`

### 数据目录

首次启动自动创建，默认位于 Godot 的 `user://aa_data`。可在「数据目录设置」中改为 AA 的真实数据目录，
**直接复用已有工程与自定义资源**：

| 平台 | AA 数据目录 |
|---|---|
| Windows | `%APPDATA%\..\LocalLow\foxxlight\AzureArchive\data` |
| Android | `/storage/emulated/0/Android/data/com.foxxlight.AzureArchive/files/data` |
| iOS | 文件 App 内 `AzureArchive/data` |

> AA 0.8.8+ 若改过存储路径，真实位置在 `settings/user_settings.json` 的 `workspacePath`。

### 安装资源

- **有 AA 官方资源包**：用 `tools/extract_aa_pack.py` 转换后，在「资源包管理 → 导入资源包」安装
  ```bash
  python3 tools/extract_aa_pack.py --input WIN_xxx.zip --output my_pack --zip
  ```
- **有自己的素材**：直接按 AA 的格式放进 `overrides/` 或工程同名文件夹（零转换）
- **什么都没有**：播放器用占位素材正常演出，编辑器与格式功能全部可用

---

## 构建

本机（Android proot aarch64）Godot 自带导出器会崩，因此构建走「引擎内置 `PCKPacker` + 官方模板手工装配」：

```bash
bash scripts/build_all.sh        # Windows exe + Android APK + Linux 验证版
```

| 产物 | 生成方式 |
|---|---|
| `build/game.pck` | `scripts/pack_project.gd`（PCKPacker） |
| Windows 单文件 exe | 官方 `windows_release_x86_64.exe` + PCK + 自包含页脚 |
| Android APK | 官方 `android_release.apk` 原地改包名/应用名/图标 + 注入 `assets/assets.sparsepck` + apksigner 自签 |

细节、依赖与已知坑（`resources.arsc` 4 字节对齐等）见 **[docs/BUILD.md](docs/BUILD.md)**。

---

## 测试

```bash
bash scripts/test.sh        # headless 全量测试
```

当前：**11 个用例全绿 / 1471 断言 / 0 失败**（真实 `.aap` 样本因版权不入库，`scripts/test.sh` 首次运行会自动用
`scripts/fetch_fixtures.py` 拉取并按 sha256 校验），覆盖真实 `.aap` round-trip（字段顺序 + 未知字段 + null + 精度）、
`.aap` 编译、指令与内联标记、资源覆盖优先级、播放器全片播放、编辑器新建→连线→保存→重载、目录界面用户路径集成。

---

## 目录结构

```
addons/aa_core/        # .aap 模型 / 读写 / 指令解析 / 编译 / 枚举 / xxHash32
addons/aa_resources/   # 数据目录 / manifest / 覆盖优先级 / aa_pack / 资源解析
addons/aa_player/      # 剧情播放器运行时（舞台 / 对话框 / 选项 / 音频 / 历史）
addons/aa_editor/      # 节点式剧情编辑器（GraphEdit + 检查器）
scenes/                # main（目录界面）/ player / editor 场景
assets/                # 内置 UI 素材与中文字体
docs/DESIGN.md         # 架构契约（模块 API / 分工 / 数据流）
docs/spec/             # AA 格式规范 5 篇（.aap / 指令 / 资源包 / 枚举 / 索引）
docs/USAGE.md          # 使用说明（编辑器操作、播放器键位、资源导入）
fixtures/              # 真实 .aap 样本、合成工程、合成 aa_pack
tools/                 # AA 官方资源包 → aa_pack 转换器等 Python 工具
tests/                 # headless 测试套件
scripts/               # 构建 / 测试 / class 缓存 / 截图脚本
```

## 文档

- [docs/spec/](docs/spec/) — `.aap`、指令、资源包、枚举的逆向格式规范（基于 36 个真实工程统计）
- [docs/DESIGN.md](docs/DESIGN.md) — 架构与模块契约
- [docs/USAGE.md](docs/USAGE.md) — 使用说明
- [docs/BUILD.md](docs/BUILD.md) — Windows / Android 构建说明

## 已知限制

- `.aas`（FlatBuffers）不解析：直接播放 `.aap`，不需要编译
- Spine 骨骼动画运行时未接入：支持静态帧 / atlas 与 PNG 立绘，接口已预留
- 官方资源的特殊过渡 / 粒子类 bgEffect 用近似实现；UI_FX prefab 不复刻
- AA 1.0 的 AUTO 选项等未公开字段：未知字段原样保留但不参与播放

## 许可

- 本仓库原创代码与文档：**MIT**，见 [LICENSE](LICENSE)
- 第三方内容（AA 官方文档、真实 `.aap` 样本、HaloCue 片段、文泉驿字体）：按各自许可处理，见 [NOTICE.md](NOTICE.md)
- 真实 `.aap` 样本与官方文档转储**不随仓库分发**：`.gitignore` 排除，需要时用 `scripts/fetch_fixtures.py` 自行拉取

## 致谢

AA 官方文档与格式研究、HaloCue（MIT）、真实工程样本作者、文泉驿字体。
详细许可与来源见 [NOTICE.md](NOTICE.md)。
