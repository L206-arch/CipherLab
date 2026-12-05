# CipherLab 密码工坊

> 把抽象的密码学理论，变成可交互、可练习、可验证的实战能力。

CipherLab 是一个面向网络安全学习者、CTF 入门者与密码学爱好者的**单文件、纯前端**密码学学习工具箱。全部运算在浏览器本地完成，无需注册、无需后端、数据不出端。

## 功能特性

- **12 个核心工具**
  - 编码转换：Base64、Hex、URL、ASCII
  - 古典密码：凯撒（含 26 种偏移爆破）、摩斯、栅栏密码（2–10 栏加解密）
  - 现代密码：AES-GCM 对称加密、RSA 非对称加密（含 OAEP 加解密、PSS 签名验签）
  - 哈希与口令：SHA-1/256/512、密码强度检测
  - 二进制分析：010 Editor 风格十六进制查看器（文件头识别、ASCII 转储）
- **10 题 CTF 小测验**：自动计分、逐题解析，覆盖编码、古典密码、对称/非对称加密、AEAD、后量子标准、文件头识别与栅栏换位。
- **练习平台（15 关）**：入门 / 进阶 / 挑战三档闯关，涵盖 Base64、凯撒、Hex、摩斯、URL、ASCII、栅栏、哈希、双重编码、AEAD、RSA、文件头、后量子标准与组合题；支持逐级提示（每题最多 3 条，每条扣 3 分）、即时判分、积分累计与本地进度保存。
- **前沿动态板块**：NIST FIPS 203/204/205、HQC、混合密钥交换、2030/2035 迁移时钟。
- **学习闭环**：本地记录工具使用进度与测验成绩，刷新不丢失。
- **隐私优先**：无网络请求、无第三方运行时依赖、无用户追踪。

## 快速开始

直接双击 `index.html` 即可使用。若浏览器限制 Web Crypto，建议通过本地服务器打开：

```bash
python -m http.server 8000
# 然后访问 http://localhost:8000
```

> Web Crypto API 需要安全上下文（HTTPS / localhost）。直接用 `file://` 打开在多数现代浏览器中也可运行。

## 技术栈

- HTML5 + CSS3（科技深色主题、响应式布局）
- 原生 JavaScript（无框架、无构建步骤）
- Web Crypto API：`crypto.subtle.digest / encrypt / decrypt / sign / verify / deriveKey`
- TextEncoder / TextDecoder（UTF-8 安全编解码）
- LocalStorage（本地进度存储）

## 目录结构

```text
CipherLab/
├── index.html        # 完整单文件应用（所有样式与脚本内嵌）
├── LICENSE           # MIT 许可证
├── CONTRIBUTING.md   # 贡献指南
└── .gitignore
```

## 贡献

欢迎提交 Issue 与 Pull Request，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

[MIT](LICENSE) © 2026 CipherLab Contributors

## 免责声明

本项目仅用于密码学教学、CTF 练习与学习研究。请勿用于处理真实敏感数据或替代生产环境的安全方案。
