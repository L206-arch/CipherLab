# CipherLab 密码工坊

> 把抽象的密码学理论，变成可交互、可练习、可验证的实战能力。

CipherLab 是一个面向网络安全学习者、CTF 入门者与密码学爱好者的**单文件、纯前端**密码学学习工具箱。全部运算在浏览器本地完成，无需注册、无需后端、数据不出端。

## 功能特性

- **25 个核心工具，按五大类组织**
  - **编码转换**：Base64、Base32 / Base58、Hex、URL、ASCII、图片 Base64 互转（Data URL 双向转换与下载）、时间戳转换（Unix 秒/毫秒 ↔ 本地/UTC 日期）、编码自动识别（Base64/Hex/Base32/Base58/URL/Morse/JWT/时间戳等启发式检测）
  - **古典密码**：凯撒（26 种偏移爆破）、维吉尼亚（含卡西斯基密钥长度分析）、摩斯、栅栏密码
  - **现代密码**：AES-GCM 对称加密、RSA（OAEP 加解密 / PSS 签名验签）、**国密 SM 系列**（SM2 密钥生成与签名验签、SM3 杂凑、SM4 ECB/CBC 加解密，纯 JS 实现）
  - **哈希与校验**：SHA-1/224/256/384/512、MD5、SM3、哈希自动识别（按长度与特征推断 MD5/SHA/SM3/bcrypt/Argon2 等）、文件哈希校验（本地计算并比对）、密码强度检测
  - **取证与识别**：010 Editor 风格十六进制查看器、二维码识别（浏览器原生 BarcodeDetector）、图片隐写检测（LSB 最低位统计 + 卡方检验 + 隐藏文本提取）、文件头识别 / 修复（魔数比对与一键修复）、压缩包伪加密检测（本地头与中央目录加密位比对及修复）、零宽字符检测（ZWSP/ZWJ/BOM 可视化与清除）
- **25 题 CTF 小测验**：自动计分、逐题解析，覆盖编码、古典/现代密码、AEAD、国密标准、后量子标准、文件头识别、LSB 隐写、ZIP 伪加密、零宽字符、Base32/58、时间戳与 Kasiski 分析等。
- **练习平台（27 关）**：入门 / 进阶 / 挑战三档闯关，涵盖 Base64、凯撒、Hex、摩斯、URL、ASCII、栅栏、哈希、双重编码、AEAD、RSA、文件头、后量子标准、Base32/58、时间戳、编码识别、哈希识别、文件完整性、LSB、文件头伪装、伪加密、零宽字符、二维码 API、SM2 与组合题；支持逐级提示（每题最多 3 条，每条扣 3 分）、即时判分、积分累计与本地进度保存。
- **交互式知识体系图**：SVG 可视化「密码学」中心节点、五大知识域与 25 个工具节点；点击节点查看知识要点并直达对应工具，支持按掌握状态筛选、六阶段推荐学习路径，以及随本地使用记录自动点亮的掌握度统计。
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
- 纯 JS 密码学实现：MD5、SM3、SM4（ECB/CBC + PKCS#7）、SM2（BigInt 椭圆曲线点运算与签名验签）、Base32/Base58
- 浏览器原生 `BarcodeDetector` API（二维码识别）
- Canvas `getImageData` + 卡方检验（LSB 隐写分析）、ZIP 结构解析（伪加密检测）、魔数表（文件头识别）
- 原生 SVG + 事件委托（交互式知识体系图，无图形库依赖）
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
