# AndroidSafeBook

安卓系统 逆向 · 内核 · 运行时 —— 从入门到实战，按学习顺序重排的 Android 逆向全书。

**在线阅读：https://darklinex.github.io/AndroidSafeBook/**

## 这一版有什么

- **循序渐进**：全书按“入门与系统基础 → ARM64 → APK 工程 → Root/TEE/Hook → Frida → LSPosed → 内核 → 内核工程 → ROM → 企业壳 → 混淆 VMP → 模拟执行 → 抓包协议 → 检测对抗 → 游戏跨平台 → AI → 安全评估 → 工具题库 → 实战训练营”重新编排。
- **去掉重复**：合并/删除了 4 讲内容高度重复的章节，并把重复的保活内容收口到统一章节，避免同一主题反复讲。
- **实战放尾部**：T01–T06 六组训练营统一放到第十九部，作为全书的综合实战。
- **加厚进阶专题**：在第二部补 ELF/动态链接/ARM32/C++/Native Hook，第三部补 ART 与 Framework 运行时，第十部补 360/梆梆/爱加密/乐固/易盾与反脱壳，第十四部补 Root 隐藏、设备完整性、反调试与反 Hook，第十七部补 Android 漏洞全景。
- **看得见的过程**：219 幅流程图，把启动链、Inline Hook、Stalker、Text Shadow、Binder、DEX 回填、VMP 解释循环、unidbg 补环境等过程一步步摆出来。

全书围绕三条主线展开：**可信链**（怎么验证）、**运行链**（怎么执行）、**检测链**（怎么发现）。所有技术，都是在这三条线上的某个点做文章。

## 目录

| 部分 | 内容 | 讲数 |
| --- | --- | --- |
| 第一部 · 入门与 Android 系统基础 | 工具链 / 发展史 / 自动化 / 启动链 / linker / dex / Binder / ptrace / zygisk | 10 |
| 第二部 · ARM64、ELF 与 Native 逆向 | 寄存器 / 寻址 / 分支栈帧 / NEON / ELF / 动态链接 / ARM32 / IDA·Ghidra / C++ / Native Hook / dump 修复 / 调试 | 16 |
| 第三部 · APK、Java 与 Android 运行时 | 解包 / Manifest / smali / 签名 / 重打包 / Java Hook / ART / 类加载 / JNI / JVMTI / DEX 重建 / SystemServer / Framework | 17 |
| 第四部 · Root、TEE 与 Hook 基础 | APatch / TEE / Keybox / Hook 原理 / 注入检测 / root 检测 | 6 |
| 第五部 · Frida 与动态调试 | 源码启动 / 注入 / IPC / SELinux / Stalker / 自定义 linker / hook 脚本 | 13 |
| 第六部 · LSPosed 运行时工程 | LSPlant / 回调链 / DEX 生命周期 / 版本适配 / 侧信道 | 10 |
| 第七部 · 内核基础 | 进程调度 / 内存 / 异常 / VFS / 追踪 / BTF / KASLR / SELinux | 8 |
| 第八部 · 内核工程与漏洞利用 | KPM / Text Shadow / 单步 / 硬件断点 / SLUB / UAF / 提权 / 加固 | 17 |
| 第九部 · ROM 编译与定制 | AOSP 构建 / 设备树 / Soong / GKI / AVB / 分区 / SELinux / OTA / 移植 | 10 |
| 第十部 · 企业壳、脱壳与反脱壳 | DexProtect / Promon / 壳图鉴 / 主动脱壳 / eBPF / 360 / 梆梆 / 爱加密·乐固·易盾 / Application 接管 / 反脱壳 / 自动化识别 | 13 |
| 第十一部 · 混淆与 VMP | 编译原理 / OLLVM / 去平坦化 / 间接跳转 / 字符串混淆 / VMP handler 还原 | 7 |
| 第十二部 · 模拟执行：Unicorn 与 unidbg | Unicorn / unidbg / 补环境 / 加载调用 / 算法还原 / 真机互验 | 6 |
| 第十三部 · 抓包、协议与风控对抗 | 证书与代理 / pinning / 网卡抓包 / HTTP/2 与 protobuf / 请求重放 | 5 |
| 第十四部 · 检测对抗与隐藏工程 | 检测面 / 模拟器多开 / Frida 魔改 / ART 特征 / 内核侧信道 / Root 隐藏 / 设备完整性 / 反调试 / 反 Hook / 无 Root / 回归工程 | 11 |
| 第十五部 · 游戏与跨平台逆向 | IL2CPP / Lua / 热更保护 / Flutter / React Native / WebView | 5 |
| 第十六部 · AI 辅助逆向 | MCP / LLM 静态分析 / AI 还原 VMP 与签名 / 验证流水线 | 4 |
| 第十七部 · 安全评估、漏洞与合规 | 样本分析 / 隐私合规 / 取证 / MASTG / 应用漏洞测试 / Android 漏洞全景 | 6 |
| 第十八部 · 系统机制与题库 | 保活与墓碑 / 多开与虚拟化 / CTF 题库 | 3 |
| 第十九部 · 实战训练营 | 检测绕过 / 算法提取 / 隐藏循环 / 抓包签名 / Unity / Flutter | 6 |
| 附录 | 速查表 / 术语 / 学习路线 / 自测答案 / 排错 | 5 |

## 怎么读

1. **先建模型，再记细节**。模型对了，细节可以查；模型错了，细节全是散的。
2. **每个结论配一个可证伪实验**。不做实验的"理解"，多半是错觉。
3. **改完必须回归**。任何"应该没问题"的改动，都要用同一套用例重跑。

## 技术说明

- 纯静态站点，无构建依赖，无 JavaScript 框架
- 113 幅原理图（SVG 矢量图，放大不失真）+ 219 幅流程图
- 流程图以静态步骤卡片 + 箭头呈现，不依赖动态动画；全站图片统一使用 SVG，不再使用 PNG
- 支持移动端、代码一键复制、目录搜索
- `.nojekyll` 已启用，绕过 Jekyll 处理（文件名含下划线/特殊字符也能正常访问）

## 本地预览

```bash
git clone https://github.com/DarkLineX/AndroidBook.git
cd AndroidBook
python -m http.server 8000
# 打开 http://localhost:8000
```

## 许可

本书内容仅供学习与研究使用。
