# 维护与发布

仓库名 **YuaMotion**，Codex 技能为 **yua-motion**。Git 只管理任务单、技能、安装脚本、文档和测试。

## 从源码使用

- 直接打开 YuaMotion.html 可离线生成任务单。
- 只需要指令模板时，把整个 yua-motion 目录复制到 Codex 的 skills 目录。源码 ZIP 没有便携环境，不会自行更改 MCP 配置。
- 使用已经配置的工具，或从 GitHub Release 下载便携包完成安装。

## 构建公开 Windows 便携包

在仓库根目录用 Python 3.11 或更新版本运行：

```powershell
python -m unittest discover -s tests -v
python tools/build_portable.py
```

该命令下载并校验官方 Windows x64 CPython 嵌入版，保留原始许可，然后以明确的文件清单打包项目。输出到 dist（可用 --out 指定目录）：YuaMotion-Windows-x64.zip、外层 SHA-256 文件。包内 SHA256SUMS.txt 校验初始文件；首次安装在独立临时目录下载并解压其余上游构件，所有校验通过后才建立 runtime，并生成运行时文件清单。首次安装必须联网，已下载的本地组件不用联网重装。

tools/upstream-lock.json 固定文件名、URL 和 SHA-256。更新前核对上游版本和校验值，记录许可证及对应源码，再从空目录试装。不要把个人配置、旧项目素材或已安装的 runtime 上传到 Release。tools/build_release.py 的既有完整运行时归档仅供本地留存；**不要将它的输出与公开 ZIP 混用**。

## 发布检查

1. 只发布由 build_portable.py 构建的 ZIP 和同名 .sha256，核对归档没有 runtime 或外部素材。
2. 从新目录验证 SHA-256、首次安装、已有 MCP 的重复安装、环境检测、PSD 读取和 Zipzi 原生导出。Flow 是否可用另在使用端验证。
3. 将 Release 标签指向生成归档的同一源码提交。附加 ZIP 和校验文件，重新下载对比 SHA-256。
