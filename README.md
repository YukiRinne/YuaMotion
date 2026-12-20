# YuaMotion

**在 Codex 里发素材、说动作，拿到能继续编辑的 Zipzi 工程。** 支持从单张立绘、分层 PSD 或已有工程开始，也能根据参考视频制作动作、局部返修和检查循环。

> 用 $yua-motion 把这份 PSD 做成 4 秒循环。加呼吸、眨眼和迎面微风，手和背景保持不动。另存可编辑工程和 60 FPS 预览。

> 用 $yua-motion 精简这个循环，保护脸和手。逐帧检查网格，另存工程，把变化最大的一帧并排给我看。

[动作验收](yua-motion/references/checks.md#动作验收和返修)支持检查网格翻转、沿绑定链定位偏差、精简骨骼曲线和按基准恢复轨道。也可以从固定机位视频估算肩肘腕轨迹和两段骨骼的角度，供制作时参考。

## 升级 Zipzi

本版使用 [Zipzi 0.9.0-alpha.2](https://github.com/getzipzi/zipzi-2d/releases/tag/v0.9.0-alpha.2) 和 Python SDK / native 0.9.0a2。**保存会写入 v48 工程格式，0.8.0-alpha.2 及更早版本无法打开。** 请保留旧工程，另存副本。更新技能会复用已有环境，升级制作工具请将新版 Windows 包解压到新目录后安装，用 `doctor` 核对实际版本。

## 在 Codex 里开始

**已下载仓库**　用 Codex 打开项目根目录，附上素材或给出路径，直接说“用 YuaMotion 把这张立绘做成循环壁纸”。[仓库入口](AGENTS.md) 会引导 Codex 读取[技能](yua-motion/SKILL.md)，当前会话就能开始。

**在任意项目使用**　把下面这句话发给 Codex，安装一次即可。已有本地源码时也可以直接说“把这个项目的技能安装到 Codex，保留现有配置”。

> 帮我从 https://github.com/YukiRinne/YuaMotion/tree/main/yua-motion 安装 yua-motion 技能，复用已有的 Zipzi 环境，保留我的 MCP 设置。

在素材目录新开会话，输入 `$yua-motion` 和需求。后续直接说“风再大一点，眨眼保留上一版”即可。

**已有独立技能包**　将 `yua-motion.zip` 交给 Codex，告诉它“安装这里的技能，保留已有配置”。解压后应为 `skills/yua-motion/SKILL.md`。

## 一句话从不同阶段开始

| 手头的素材 | 可以直接对 Codex 说 |
|---|---|
| 原画 | 这张图只需要眨眼和发梢轻摆，先告诉我最少拆哪些层，不上传。 |
| 分层 PSD | 用这份 PSD 做动态立绘，保留眼睛差分和衣摆物理，只交工程。 |
| 原画和参考片 | 按视频第 2 到第 5 秒的动作做，先对照抬手最高点，外观以原画为准。 |
| Zipzi 工程 | 第 83 帧手腕被拉长了，只修这一处，别动呼吸和眨眼。 |
| 已有循环 | 导出 Breeze 动作，沿用原帧率，检查首尾接缝和总帧数。 |

## 什么时候需要额外工具

- **规划和诊断建议**可以直接对话。实际读写 PSD、Zipzi 或视频时，Codex 可先检查并复用本机工具。Windows x64 上，即便没有系统 Python，Codex 也能通过技能内的 PowerShell 脚本安装和校验本地制作依赖。已有兼容环境可离线使用。
- **在线拆图**仅在需要并获授权时通过 Chrome DevTools MCP 操作 Google Flow，上传指定素材，可能消耗额度。已有合格 PSD 可直接绑定。想交给其他工具时，直接说“拆图交给反重力”，取回 PSD 后继续。
- **需要完整编辑器和浏览器工具**时，可选用 Windows x64 便携包。首次安装联网，之后离线引擎可独立工作。技能不包含角色素材，生成质量需要结合实际画面、极限姿态和连播检查。

[使用示例](docs/guide.md) · [运行环境](yua-motion/references/environment.md) · [脚本用法](yua-motion/references/checks.md) · [构建与测试](docs/release.md)

## 许可

YuaMotion 自有代码和文档采用 [MIT 许可证](LICENSE)。第三方组件各自适用其许可证。已定位 [Zipzi Editor 0.9.0-alpha.2 的上游二进制及对应源码包](https://github.com/getzipzi/zipzi-2d/releases/tag/v0.9.0-alpha.2)。公开便携包不再重新分发 FFmpeg 和 OpenCV 的视频二进制：首次安装从上游直接获取，经 SHA-256 校验后解压到本机。组件清单和上游入口见[第三方说明](THIRD_PARTY_NOTICES.md)。
