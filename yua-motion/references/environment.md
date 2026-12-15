# Windows x64 工具包与环境检测

## 使用入口

解压 Windows 便携包到一个固定的、可写的短路径，例如 `D:\YuaMotion`。不要在压缩包内直接运行。首次运行“安装工作流”需要联网下载锁定依赖。已完成运行时安装的机器可以直接从“环境检测”开始。

| 入口 | 作用 |
|---|---|
| 安装工作流.cmd | 校验包内文件，首次安装从上游下载并校验组件，将技能复制到 CODEX_HOME 下的 skills，默认使用用户目录中的 .codex。已有技能的同名文件先备份到 backups。检测到已有 Chrome DevTools MCP 时保留原配置，缺少时添加包内 MCP。新开 Codex 会话使用。 |
| 环境检测.cmd | 检查本地组件、编辑器连接、MCP 握手和已打开的 Flow 页面。Chrome 可能要求确认连接，只在认可此次连接时允许。不会创建项目、填提示、上传或生成。 |
| 启动Zipzi.cmd | 打开包内编辑器。已有 Zipzi 编辑器在运行时先复用当前实例。仅用离线引擎时无需打开。 |
| YuaMotion.html | 在浏览器选择路线、执行方式、生成任务文本。页面本身不执行本机命令。 |

## 助手如何检查

在已安装技能目录读取 `runtime-root.txt` 获取本机工具包根目录。若直接使用解压版，根目录就是 `yua-motion` 的上一级。以下 PowerShell 示例在工具包根目录运行。

```powershell
$py = './runtime/python/python.exe'
& $py -B -X utf8 ./toolkit.py check --json
& $py -B -X utf8 ./toolkit.py check --browser
& $py -B -X utf8 ./toolkit.py verify
& $py -B -X utf8 ./toolkit.py mcp-config
```

- 只需本地制作时用第一条。检查会临时启动包内 MCP 做握手和工具枚举，默认不连接 Chrome。已有 Codex MCP 时优先在当前会话用 list_pages 和 take_snapshot 核对连接；独立检查可用第二条。脚本仅查看最多三个符合条件的 Flow 标签页，不打印页面内容。看见创作框不代表额度或提交权限充足，模型名出现也不等于当前选中。提交前按 [Flow 操作步骤](flow-mcp.md) 复查实际设置。
- OK 表示该项实测成功，INFO、SKIP 或 WARN 表示待确认、未检查或可选项受限。FAIL 表示组件检测失败，脚本返回 1。按当前任务选择需要的组件。例如离线制作不要求开 Chrome，编辑器没启动也可以运行 zipzi.local()。
- 第三条校验包内文件。第四条只打印按当前路径生成的 MCP 配置，供其他工具参考，或移动目录后核对原条目。安装器不会修改已有 MCP 条目，包括已停用的条目。若原条目指向已移动的包，请先核对路径，再按需更新该条目。重跑安装可更新技能的本地路径记录。
- 包内 Python 使用隔离搜索路径。运行独立脚本可用 `& $py -B -X utf8 脚本.py`。需要导入项目内其他模块时，在自己的脚本中显式添加受信任的项目目录，或沿用该工程已验证的解释器。

## 完成首次安装后的运行时

- `runtime/zipzi_tools/editor/lib/app/zipzi-editor.exe` 为 Zipzi 编辑器 0.8.0-alpha.2，保留原目录结构、构建信息与许可文件。对应 [Zipzi 源代码版本](https://github.com/getzipzi/zipzi-2d/tree/8a5b0d43d8a4b453ef90085cd32a1ca79a839674)。旧工程在副本上打开和保存。
- `runtime/python` 内含 CPython 3.14.10、Zipzi SDK 与 native 0.8.0a2、Pillow、psd-tools、NumPy、OpenCV 和 imageio-ffmpeg。使用工程原生画面输出。检查与单轮导出示例见 [本机工具](checks.md)。
- `runtime/node` 和 `runtime/chrome-devtools-mcp` 内含 Node.js 24.21.0 和 Chrome DevTools MCP 1.16.0。启动参数开启自动连接并关闭用量统计和 CrUX 查询。不需要 npx 在线拉包。
- Chrome、Codex、Flow 账号、浏览器用户数据和项目素材需要在使用端自行提供。包内不保存个人登录状态或 Codex 配置。
