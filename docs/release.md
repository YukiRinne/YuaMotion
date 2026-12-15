# 维护与发布

仓库名为 **YuaMotion**，Codex 技能目录与标识为 **`yua-motion`**。Git 管理任务单页面、技能、命令行工具、安装器、文档和测试。体积较大的运行环境由维护者单独保管。

## 从源码使用

- 离线任务单可直接在浏览器中打开 `YuaMotion.html`。
- 只需要指令模板时，可将仓库里的整个 `yua-motion` 目录复制到 Codex 的 skills 目录。纯源码没有 `runtime-root.txt` 和便携运行环境，不会主动配置 Chrome DevTools MCP。执行实际任务时使用已配置的本地工具，或安装完整发行包。
- 维护脚本使用 Python 3.11 及以上版本的标准库。Zipzi SDK 的运行环境另见[组件表](../THIRD_PARTY_NOTICES.md)。依赖版本和目录布局以维护者核对的运行环境为准。

## 构建 Windows 包

首发仅提供源代码。下面的构建命令供已有合适运行环境的维护者使用；能在本地成功构建不代表可以公开分发。

在仓库根目录运行。将下面的路径改为一份干净的 `runtime` 目录，例如从已验证的 Windows 包中提取。目录下直接包含 `node`、`chrome-devtools-mcp`、`python`、`zipzi_tools`。首次构建需要维护者另行提供匹配版本的运行环境。

```powershell
python -m unittest discover -s tests -v
python tools/build_release.py --runtime "D:/YuaMotionBuild/runtime"
```

脚本只打包指定的源码文件和已核对的运行环境。在 `dist` 生成完整包及同名 `.sha256` 文件。压缩包内部包含单独的 `SHA256SUMS.txt`。打包后会逐文件重新读回校验。命令可通过 `--out` 选择仓库外的输出目录。

`tools/runtime.sha256` 固定整套运行环境。计算方法是将所有文件按 `runtime/` 开头的相对路径排序，跳过 Python 字节码，逐行拼接小写 SHA-256、两个空格、斜杠路径和换行，再对 UTF-8 字节求 SHA-256。若值不同，检查版本、来源、许可证、个人路径和额外文件。完成审核后再调整摘要。新增项目文件时同步维护打包脚本中的 FILES。

## 发布检查清单

- [ ] 检查 Git 暂存区，只包含项目文件。排除 runtime、dist、用户配置、会话链接、个人素材和测试工程。
- [ ] 检查 README 图片、技能名、MIT 和第三方说明。使用空的测试目录安装，再在已有 MCP 配置下复测。确认不会重复添加条目。
- [ ] 从压缩包重新解压，运行环境检测，试读 PSD、检查 Zipzi 工程并导出一轮。浏览器授权和 Flow 账号在用户端检查。
- [ ] 对 Zipzi Editor、FFmpeg 及其依赖等二进制组件，核对实际构建版本、许可文本、对应源码、补丁与构建说明。安排好公开提供对应材料的方式，再附加完整二进制包。仅有上游主页或版本号不足以验证对应关系。
- [ ] 先上传源码仓库，确认版本和标签，再在 GitHub Release 的附件区放置经核对的 `YuaMotion-Windows-x64.zip` 和 `YuaMotion-Windows-x64.zip.sha256`。若只发布源码，请说明暂未提供完整包。
- [ ] 下载附件后运行 `Get-FileHash -Algorithm SHA256 .\YuaMotion-Windows-x64.zip`，对照摘要文件。验证完成后再公开发布。

建议仓库简介为「用 Codex、Google Flow 和 Zipzi 制作动态立绘与循环壁纸，支持分层 PSD、骨骼物理、参考片动作和原生帧率导出。」
