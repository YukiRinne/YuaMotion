# YuaMotion

**从一张立绘到可编辑的 Zipzi 动画。** 用 Codex 规划动作和图层，用 Google Flow 拆图，在 Zipzi 里完成骨骼绑定、物理跟随和循环导出。已有分层 PSD 或 Zipzi 工程时，可以直接从中途开始。

[使用教程](docs/guide.md) · [环境检测](yua-motion/references/environment.md) · [命令行工具](yua-motion/references/checks.md) · [第三方组件](THIRD_PARTY_NOTICES.md) · [MIT](LICENSE)

![YuaMotion 离线任务单页面，展示循环壁纸路线、制作阶段和可复制的 Codex 指令](docs/workflow.png)

## 先选一个入口

| 手里有什么 | 可以从哪里开始 | 适合先看什么 |
| --- | --- | --- |
| 一张 PNG 或 JPG | 在 Codex 中规划哪些部分需要独立运动，按需用 Flow 拆图 | 原图与 PSD 重合成对照 |
| 分层 PSD | 检查图层、透明度与遮挡，直接进入 Zipzi | 两端极限姿态和第一轮预览 |
| 角色图和动作参考片 | 按时间戳拆解点头、抬手、表情切换，再做绑定 | 原片和新动作同时间对照 |
| 已有 `.zipzi` 工程 | 读取动作、物理和网格，导出或局部返修 | 跨循环边界的四帧和连续播放 |

## 快速开始

只需要任务单或技能？下载源码后可直接打开 [YuaMotion.html](YuaMotion.html) 离线生成任务单，或将整个 `yua-motion` 目录复制到 `CODEX_HOME/skills`（默认 `~/.codex/skills`），新开 Codex 会话使用已有工具。

### Windows x64 便携包

1. 在 [GitHub Releases](https://github.com/YukiRinne/YuaMotion/releases) 下载 **`YuaMotion-Windows-x64.zip`**，完整解压到固定目录，例如 `D:\YuaMotion`。另有同名 `.sha256` 校验文件。GitHub 的源码 ZIP 与便携包不同。
2. 安装好 Codex 后，双击 **`安装工作流.cmd`**。首次安装会在线下载并校验所需组件，之后本地制作无需重复下载。完成后新开 Codex 会话。需要 Flow 时，用 Chrome 登录 Google Flow，打开项目。需要在编辑器中预览时，双击 **`启动Zipzi.cmd`**。
3. 双击 **`环境检测.cmd`**。在 Codex 中打开自己的素材文件夹，复制下面的指令先试一次。

```text
用 $yua-motion 查看素材目录里的立绘。设计一个 4 秒循环，包含呼吸、眨眼和发梢轻摆。
先列最小拆图清单、每个部件的支点和需要补画的区域。只做规划，不上传、不生成。
```

确认拆图范围后，按[第一次完整制作](docs/guide.md#第一次完整制作)继续。也可以双击 **`YuaMotion.html`** 选择“规律循环壁纸”或“参考片动作”，填写路径后复制任务单。

## 选择谁来拆图

- **同一工具完成**　当前助手通过 Chrome DevTools MCP 操控 Chrome，在 Google Flow 选择 Nano Banana 3，处理图层后继续制作 Zipzi 工程。
- **跨工具交接**　当前助手生成独立拆图任务单，交给反重力等工具执行。拿到 PSD 后回到 Codex 检查并继续绑定。接收方无需安装 YuaMotion。

任务单页面只在本地生成文字。实际拆图会把指定素材上传到 Google Flow，可能消耗账号额度。使用已有 PSD 可以跳过这一步。浏览器、Codex 和 Google 账号需自行准备。

## 能力范围

YuaMotion 包含 Codex 技能 **`$yua-motion`**、任务单页面、安装与检测入口，以及 PSD 清点、工程检查、循环导出和视频检查脚本。拆图方案、骨骼权重和动作曲线由助手按素材制作，实际效果需要结合极限姿态和预览判断。

便携包把 Python、Zipzi、Node.js、Chrome DevTools MCP 和视频工具放在同一目录；不要求全局安装 Python 或 Node.js。单轮脚本按工程原有帧率输出无声 H.264 MP4。新作可直接按 60 FPS 制作，4 秒一轮对应 240 帧。透明输出、音乐版与多镜头合成需另外指定。

## 源码与许可

直接打开仓库里的 [YuaMotion.html](YuaMotion.html) 即可在本地生成任务单。构建 Windows 包、运行测试及发布前检查见[维护指南](docs/release.md)。

YuaMotion 自有代码和文档采用 [MIT 许可证](LICENSE)。第三方组件各自适用其许可证。已定位 [Zipzi Editor 0.8.0-alpha.2 的上游二进制及对应源码包](https://github.com/getzipzi/zipzi-2d/releases/tag/v0.8.0-alpha.2)。公开便携包不再重新分发 FFmpeg 和 OpenCV 的视频二进制：首次安装从上游直接获取，经 SHA-256 校验后解压到本机。组件清单和上游入口见[第三方说明](THIRD_PARTY_NOTICES.md)。
