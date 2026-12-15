# 第三方组件

[MIT](LICENSE) 适用于 YuaMotion 自有代码和文档。当前 Git 仓库及源码 Release 不分发下列二进制文件。下表记录已有本地便携版的组件，便于使用者查阅各自的许可；它不是对完整包的发布许可确认。

| 组件 | 版本 | 完整包中的说明或上游 |
| --- | --- | --- |
| Zipzi Editor | 0.8.0-alpha.2 | `runtime/zipzi_tools/editor/lib/app/` 中的 LICENSING.md、LICENSE-GPL-3.0、THIRD_PARTY_NOTICES.md、vendor-notices 和 BUILD-INFO.txt。[同版本二进制和源码包](https://github.com/getzipzi/zipzi-2d/releases/tag/v0.8.0-alpha.2) · [构建记录指向的提交](https://github.com/getzipzi/zipzi-2d/tree/8a5b0d43d8a4b453ef90085cd32a1ca79a839674) |
| Zipzi SDK 与 zipzi-native | 0.8.0a2 | 两个包各自的 `.dist-info/licenses/`，含 LICENSE-MIT 和 THIRD_PARTY_NOTICES.md |
| Chrome DevTools MCP | 1.16.0 | `runtime/chrome-devtools-mcp/LICENSE`，Apache-2.0。[上游项目](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| Node.js | 24.21.0 | `runtime/node/LICENSE` |
| CPython | 3.14.10 | `runtime/python/LICENSE.txt` |
| Pillow、NumPy、psd-tools、attrs、OpenCV | 13.0.0、2.5.5、1.28.0、26.1.0、5.1.0.95 | `runtime/python/Lib/site-packages/` 下对应的 `.dist-info` 目录，OpenCV 另含 LICENSE-3RD-PARTY.txt |
| imageio-ffmpeg | 0.6.0 | `imageio_ffmpeg-0.6.0.dist-info/LICENSE` |
| FFmpeg | 7.1 essentials | 独立程序位于 `imageio_ffmpeg/binaries/`。可通过 `-L` 查看程序声明的 GPL 许可，通过 `-buildconf` 查看编译配置。[构建来源](https://www.gyan.dev/ffmpeg/builds/) · [FFmpeg 项目](https://ffmpeg.org/) |

Codex、Chrome、Google Flow 和 Nano Banana 3 由使用者自行安装或访问。YuaMotion 未打包上述账号、服务或用户素材。组件名称仅用于标识兼容对象。

维护者公开分发二进制文件前，请按[发布检查清单](docs/release.md)逐项确认许可、对应源码和构建说明的提供方式。
