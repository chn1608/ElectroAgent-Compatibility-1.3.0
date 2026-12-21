# 兼容性说明 1.3.0

## 系统范围

| 系统 | 状态 | 功能边界 |
| --- | --- | --- |
| Windows 10 专业版 22H2 64 位 | 最低兼容目标，尚未实机验证 | Python 3.11、现代浏览器、DPAPI，外部工具按其自身系统要求安装 |
| Windows 11 家庭版 64 位 | 构建 26200、Python 3.14.6 已验证 | 本地计算、工作台、问答、路径与凭据测试 |
| macOS / Linux | 可尝试运行核心服务，尚未实机验证 | 文件、计算和浏览器功能使用跨平台 Python；密钥仅驻留进程内存；原生 Keil 和嘉立创集成面向 Windows |

目标系统需要可用的 Python 和现代浏览器。仿真资源由安装脚本获取。模型调用需要网络、有效 API 地址和密钥。图像识别还需要支持图像输入的模型。扫描件 OCR 需要 Poppler、Tesseract 和相应语言数据。

## 实现说明

工作区统一处理两种路径分隔符，拒绝绝对路径、父目录、Windows 保留设备名和控制字符。Windows 继续使用 DPAPI 保存密钥。其他系统仅在服务进程内按服务地址保存密钥，退出后需重新输入，界面会显示保存范围。程序提供可选的默认浏览器启动参数。窄屏下任务面板移到主工作区下方。

## 验证

执行 `python -m unittest tests.portable tests.revision tests.credentials tests.evidence tests.knowledge` 和 `python -m tests.acceptance`。浏览器测试见 README。测试包含路径约束、密钥作用域、工具回执、不同视口下的本地问答和画布参数修改。Windows 10 的验收需在该系统安装依赖后重复上述步骤。模型 API 和外部专业工具需单独验证。
