# CipherLab 密码工坊 · 全栈版

面向网络安全学习者的 CTF 与密码学工具箱。前端仍是零依赖单文件 HTML；新增 Python 标准库实现的后端与 SQLite 数据库，用于把转换记录**同时写入本地浏览器数据库和服务器数据库**。

## 功能

- 29 个工具 / 39 个闯关练习 / 35 道测验题 / 知识图谱
- 「我的数据库」面板：自动留存每次转换的输入与输出，支持收藏、搜索、筛选、回填、删除、导入导出
- 双写存储：在线访问时写入浏览器 IndexedDB + 服务端 SQLite；直接双击 HTML 打开时自动回退到浏览器本地存储
- 敏感数据保护：RSA 私钥等敏感输出不会进入留存库
- 明暗主题、工具搜索、快捷键、进度导入导出

## 启动

需要 Python 3.8+，无需安装第三方依赖。

```bash
python server.py
```

浏览器打开 <http://127.0.0.1:8765/>。

自定义端口：

```bash
CIPHERLAB_PORT=9000 python server.py
```

## 目录

```text
cipherlab-fullstack/
├── index.html   # 单文件前端，也可直接双击离线使用
├── server.py    # 零依赖 HTTP 服务 + SQLite API
├── cipherlab.db # 运行时自动生成，已加入 .gitignore
└── README.md
```

## API

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | `/api/health` | 健康检查，返回记录数 |
| GET | `/api/vault` | 读取全部留存记录 |
| POST | `/api/vault` | 新增或按 id 覆盖一条记录 |
| PUT | `/api/vault/<id>` | 更新一条记录 |
| DELETE | `/api/vault/<id>` | 删除一条记录 |
| DELETE | `/api/vault` | 清空全部记录 |

记录结构：

```json
{
  "id": "r_xxx",
  "tool": "Base64",
  "toolId": "base64",
  "input": "Hello",
  "output": "SGVsbG8=",
  "starred": false,
  "source": "auto",
  "createdAt": 1765270000000,
  "updatedAt": 1765270000000
}
```

## 隐私说明

所有加解密运算都在浏览器本地完成，明文和密钥不会随请求发送到服务器；只有用户主动开启的「转换留存」记录会写入服务端 SQLite。私钥输出被显式排除。生产部署时请自行增加认证与访问控制。

## License

MIT
