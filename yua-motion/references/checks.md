# 本机工具与实测

三支检查脚本只读输入并输出 JSON，另有一支单轮视频导出脚本。工程脚本在临时目录打开副本，不接管用户的编辑器。以下 PowerShell 示例使用 [工具包的便携环境](environment.md)。在解压后的 YuaMotion 根目录执行，将工作目录、文件名、动画名称和分辨率换成实际值。

```powershell
$skill = './yua-motion'
$py = './runtime/python/python.exe'
$out = 'D:/MyArt'
& $py -B -X utf8 "$skill/scripts/inspect_psd.py" "$out/character.psd"
& $py -B -X utf8 "$skill/scripts/inspect_psd.py" "$out/character.psd" --pair 4 22 --pair 4 23
& $py -B -X utf8 "$skill/scripts/inspect_rig.py" "$out/character.zipzi" --loop Breeze
& $py -B -X utf8 "$skill/scripts/check_loop.py" "$out/Breeze_native.mp4" --fps 60 --seconds 4
```

- **PSD**　Python 3.11+，psd-tools、NumPy。读 SHA256、画布、从底到顶的叶层、组路径、有效可见性、边界、蒙版和同名提醒。先查本次报告的 ID，再选一对可能重复的部件。按单层独立渲染的 Alpha ≥ 32 计算交集、各自被覆盖比例和交并比，可用 --threshold 调整。不反映全部父组混合和最终遮挡，不检查线稿语义。不要把所有相交区抠掉。
- **工程**　使用已装 zipzi 的解释器。省略 --loop 可列动作名和 ID，再按名称或 ID 取边界五个时刻。报告含物理约束数量、频率、动画帧率、周期、端点几何是否相同、相邻最大顶点步长和可见对象变化数。步长比较仅包含相邻两帧都可见的同一网格。检查不覆盖内部每帧、渲染颜色或速度方向。外链贴图工程注意副本可能缺少依赖。
- **视频**　内置 OpenCV 和 NumPy。输入恒定帧率的单轮成片，支持 --fps 30000/1001 与 --roi X Y W H。按解码数量及帧率判定 timing_matches，不符时返回 1。跨接缝的平均绝对 BGR 差值仅辅助筛查，不能判断透明通道、音频、运动方向或主观流畅度。多轮、音乐成片和可变帧率素材另外核时间戳。
- 工具包已带 FFmpeg。用 `& $py -B -X utf8 -c "import imageio_ffmpeg as ff; print(ff.get_ffmpeg_exe())"` 读取可执行文件路径。

## 按 Zipzi 动画帧率导出单轮视频

先从工程报告选择循环动作名称、画布与取景范围。示例假定工程含名为 Breeze 的循环。输出必须为新路径，脚本只在临时副本上渲染。

```powershell
& $py -B -X utf8 "$skill/scripts/render_loop.py" "$out/character.zipzi" "$out/Breeze_native.mp4" --loop Breeze --size 1920 1080
& $py -B -X utf8 "$skill/scripts/check_loop.py" "$out/Breeze_native.mp4" --fps 60 --seconds 4
```

每帧直接取自工程，导出 H.264 无声 MP4。默认视口以模型原点为中心，宽高与 --size 一致。原画布和输出尺寸不一致时按模型坐标指定 --roi 左 下 右 上。例如 1752×2336 全画布预览可用 --size 438 584 --roi -876 -1168 876 1168。只支持循环动画，保留工程中原有的停拍。需要透明或带音乐时另按 [导出说明](animation.md) 处理。

## 读数怎样判断

工程报告 mesh_setup 给出初始网格名、层序、启用、透明度和顶点数，实际显示还受动画和插槽控制。正立背手样例中，眼部组件合并、增加微笑差分后，源图层数与网格数不同。另要核对眉毛透明度，原 PSD 为 155/255，绑定工程该网格初始为 1.0。逐层核对导入副本才能发现这种差异。

视频报告 timing_matches 只对应给定帧率和最近整数帧数。若 exact_frame_grid 为 false，同时报告 rounding_offset_seconds 与实际时长。比如 208 帧预览与 209 帧工程的差异可能来自重复末键，先查输出区间。

按导出时使用的视口抽查一段背手短动作，第 0 与 32 帧渲染相同，第 31 到 32 帧同时切换眼和嘴。第 8、12 帧裙摆下缘被裁切。先确定要保留原片裁切和停拍，还是要展示全身连续弹跳，再选视口与循环区间。

| 实测案例（示例文件未附带） | 实测 | 下一步 |
|---|---|---|
| 长发立绘 PSD | 28 叶层。左后发对左外鬓发 IoU 约 0.025，对左内鬓发约 0.169 | 看轮廓和偏转，短鬓发被长发底色覆盖很多也可能合理 |
| 长发立绘 Breeze | 53 骨、34 网格、33 个 60 Hz 物理约束。4 秒 240 帧。0 与 T 几何相同，接缝前、中、后最大顶点步长约 1.81、1.81、2.08 | 编码视频接缝差值 1.44，略高于片内最大 1.33，结合局部和连播判断 |
| 飘带立绘 loop_physics | 烘焙版 92 骨、39 网格、0 实时约束。4 秒 120 帧，接缝步长约 6.45 | 要调物理，改 live 版并重烘 |
| 正立背手 Spring bounce | 17 骨、12 网格、7 个 60 Hz 约束，时间轴约 29.97 FPS。短循环 33 帧，跨缝步长为 0 | 检查是否有意停拍。另有 Reference timing 动作，不能混作同一片段 |
