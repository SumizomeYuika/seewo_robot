# Seewo 班牌机器人 - Code Wiki

## 项目概述

**Seewo 班牌机器人** 是一个用于「希沃云班」微信小程序或「希沃魔方」APP的自动化聊天机器人。该程序利用希沃统一服务平台的相关API实现亲情留言及相关功能。

> ⚠️ **警告**: 该项目正在开发中，请勿用于学习环境，否则可能会带来严重后果！

### 主要功能
- 微信二维码登录
- 留言接收
- 留言发送
- 文件上传
- 离线签到验证
- 自动化考勤（实验性功能）

### 技术栈
- **语言**: Python 3.8+
- **核心库**: requests, numpy, Pillow, requests_toolbelt, Flask, schedule
- **目标平台**: 希沃云班 API

---

## 项目结构

```
/workspace/
├── .gitignore                 # Git 忽略文件
├── README.md                  # 项目说明文档
├── init.py                    # 初始化模块 - 配置文件路径、URL、HTTP 头部
├── login.py                   # 登录模块 - 账户管理、二维码登录
├── funcs.py                   # 工具函数模块 - 文件操作、日志、编码解码
├── main.py                    # 主程序入口 - 核心业务逻辑、定时任务
├── stu.py                     # 学生信息模块 - 学生相关操作
├── msg.py                     # 消息模块 - 消息收发处理、消息处理框架
├── api.py                     # API 封装模块 - API 请求封装
├── upload.py                  # 上传模块 - 文件上传功能
├── upload_file.py             # 上传文件工具 - 独立的文件上传脚本
├── qrcode.py                  # 二维码模块 - 二维码显示功能
├── yunban.py                  # 云班模块 - 云班 API 和考勤功能
├── web_api.py                 # Web API 模块 - Flask API服务、onebotv11消息接收
└── auto_attend.py             # 自动考勤模块 - 自动化考勤（实验性功能）
```

---

## 核心模块说明

### 1. init.py - 初始化模块
**职责**: 项目初始化配置，包括文件路径定义、API URL、HTTP 头部设置等。

**关键全局变量**:
- `qrcode_file`: 二维码图片路径
- `token_file`: Token 存储路径
- `uploads_file`: 上传文件记录路径
- `headers_nocookie`: 无 Cookie 的 HTTP 请求头
- `urls`: API URL 配置类

**核心类**:
- `urls`: 管理所有 API 端点的 URL

### 2. login.py - 登录模块
**职责**: 处理用户登录、Token 管理、账户状态检查。

**核心类**:
- `acc`: 账户管理类

**主要函数**:
- `login()`: 执行二维码登录流程
- `download_qrcode()`: 下载登录二维码
- `check_qrcode()`: 检查二维码扫描状态
- `get_cookies()`: 获取登录 Cookies

### 3. funcs.py - 工具函数模块
**职责**: 提供项目通用的工具函数。

**主要函数**:
- `encode_json()`: JSON 数据编码
- `pxdecode()` / `pxencode()`: 希沃安全数据编码/解码
- `read_file()` / `write_file()`: 文件读写
- `load_json()`: 加载 JSON 文件
- `datenow()`: 获取当前时间字符串
- `logw()`: 日志写入

### 4. main.py - 主程序
**职责**: 程序主入口，核心业务逻辑处理，消息轮询，命令解析与执行。

**核心函数**:
- `upload_file()`: 上传文件
- `send_msg()`: 发送消息
- `send_audio()`: 发送音频
- `main()`: 主循环函数

**支持的命令**:
- `/getpass <snCode> <time>`: 获取离线验证
- `/发送音乐`: 发送 music 目录下的所有音乐文件
- 其他命令: 作为系统命令执行并返回结果

### 5. stu.py - 学生信息模块
**职责**: 管理学生相关信息和操作。

**核心类**:
- `stu`: 学生信息管理类

### 6. msg.py - 消息模块
**职责**: 处理消息的发送、接收、获取、删除等操作。

**核心类**:
- `msg`: 消息管理类

**消息类型**:
- `type=0/1`: 文本消息
- `type=2`: 图片消息
- `type=3`: 语音消息
- `type=4/5/6`: 其他媒体类型

### 7. api.py - API 封装模块
**职责**: 封装对希沃 API 的调用。

**核心类**:
- `api`: API 调用封装类

### 8. upload.py - 上传模块
**职责**: 处理文件上传到希沃云存储。

**核心类**:
- `Upload`: 文件上传管理类

### 9. yunban.py - 云班模块
**职责**: 云班 API 和考勤功能。

**核心类**:
- `yunban`: 云班管理类

**主要功能**:
- 获取班级列表
- 获取学生列表
- 获取考勤事件
- 随机时间生成
- 签到功能
- 消息发送

### 10. qrcode.py - 二维码模块
**职责**: 在终端显示二维码。

**主要函数**:
- `print_qrcode()`: 在终端打印二维码

### 11. web_api.py - Web API 模块
**职责**: 提供Flask Web API服务，接收onebotv11格式的消息上报。

**核心端点**:
- `POST /onebot/v11/webhook`: 接收onebotv11格式的消息上报
- `GET /onebot/v11/messages`: 获取已接收的消息列表
- `GET /health`: 健康检查端点
- `GET /`: 服务信息端点

**运行方式**:
```bash
python3 web_api.py [端口号] [主机地址] [debug模式]
```

---

## 关键类与函数说明

### urls 类
**位置**: [init.py](file:///workspace/init.py#L29-L40)

**职责**: 管理所有 API 端点的 URL

**属性**:
- `time`: 当前时间戳
- `status`: 用户状态检查 API
- `get_last_msg`: 获取最新消息 API
- `api`: 通用 API 接口
- `login_api`: 登录 API
- `qrcode_image`: 二维码图片 API
- `check_qrcode`: 二维码状态检查 API

---

### acc 类
**位置**: [login.py](file:///workspace/login.py#L10-L68)

**职责**: 账户管理，包括 Token 存储、状态检查、HTTP 头部管理

**初始化参数**:
- `type=0`: 优先从本地 Token 文件加载
- `type=1`: 强制重新登录

**核心方法**:
- `check_status()`: 检查当前 Token 是否有效
- `status(re)`: 解析 API 返回状态

**属性**:
- `uid`: 用户 ID
- `headers`: API 请求头部
- `mheaders`: 移动版 API 请求头部

---

### stu 类
**位置**: [stu.py](file:///workspace/stu.py#L6-L25)

**职责**: 学生信息管理

**初始化参数**:
- `acc`: 账户对象
- `count=0`: 选择第几个学生

**核心方法**:
- `info()`: 获取学生信息列表
- `get_stu(name)`: 按姓名搜索学生
- `add_stu(stu_uid)`: 添加学生（未实现）

**属性**:
- `schoolUid`: 学校 UID
- `classUid`: 班级 UID
- `userUid`: 学生 UID

---

### msg 类
**位置**: [msg.py](file:///workspace/msg.py#L10-L102)

**职责**: 消息收发管理、消息处理框架

**初始化参数**:
- `account`: 账户对象
- `student`: 学生对象

**核心方法**:
- `get_last()`: 获取最新消息提示
- `get(count)`: 获取指定数量的消息
- `get_content(count)`: 获取最新消息内容
- `get_id(count)`: 获取最新消息 ID
- `send(content, type, resUrl, voiceLength, resConfig)`: 发送消息
- `delete(count)`: 删除最新消息
- `get_messages_data(count)`: 获取消息原始数据
- `get_content_from_messages(messages_data, count)`: 从消息数据中提取内容（静态方法）
- `get_id_from_messages(messages_data, count)`: 从消息数据中提取ID（静态方法）

**消息处理框架**:
- `process_message(content, stu_msg_obj)`: 消息处理入口函数（待实现）

---

### api 类
**位置**: [api.py](file:///workspace/api.py#L5-L16)

**职责**: API 请求封装

**核心方法**:
- `action(type, params, account)`: 执行 API 动作

**参数**:
- `type`: API 动作类型
- `params`: 请求参数
- `account`: 账户对象

---

### Upload 类
**位置**: [upload.py](file:///workspace/upload.py#L9-L80)

**职责**: 文件上传管理

**初始化参数**:
- `account`: 账户对象

**核心方法**:
- `get_resource()`: 获取上传凭证和上传 URL
- `upload(file, type)`: 上传文件

**属性**:
- `uploadUrl`: 上传地址
- `downloadUrl`: 下载地址（上传成功后）
- `isupload`: 是否已上传标志

---

### yunban 类
**位置**: [yunban.py](file:///workspace/yunban.py#L33-L214)

**职责**: 云班功能和考勤管理

**初始化参数**:
- `token`: 认证 Token
- `schoolid`: 学校 ID

**核心方法**:
- `getclasslist()`: 获取班级列表
- `getstulist(classid)`: 获取班级学生列表
- `getevents(roomUid)`: 获取考勤事件
- `attend(name, uid, sid, event, date, time, classUid, roomUid)`: 执行签到
- `random_time_in_range(start_str, end_str)`: 在时间范围内生成随机时间
- `send_msg(...)`: 发送消息

---

## 依赖关系

```
main.py
├── init.py
│   ├── urls (API URL 配置)
│   └── 全局配置
├── login.py
│   ├── init.py
│   ├── funcs.py
│   └── qrcode.py
├── funcs.py
├── stu.py
│   ├── init.py
│   ├── login.py
│   └── api.py
├── msg.py (msg_module)
│   ├── init.py
│   ├── funcs.py
│   ├── login.py
│   └── stu.py
├── upload.py
│   ├── init.py
│   ├── funcs.py
│   ├── login.py
│   └── api.py
└── yunban.py
    ├── init.py
    ├── login.py
    └── api.py

api.py
├── init.py
└── login.py

upload_file.py
├── login.py
└── upload.py

web_api.py
├── Flask框架
└── 日志系统

auto_attend.py
└── yunban.py (依赖 yunabn_token 模块)
```

---

## 项目运行方式

### 环境要求
- Python 3.8+
- 已添加至少一个学校和学生到希沃云班账号

### 依赖安装
```bash
pip3 install requests numpy pillow requests_toolbelt flask schedule
```

### 运行主程序
```bash
python3 main.py
```

**功能特性**:
- 实时监控新消息
- 每30分钟自动获取消息（可传入处理函数）
- 支持命令执行（以"/"开头）

### 运行Web API服务
```bash
python3 web_api.py [端口号] [主机地址] [debug模式]
```

**示例**:
```bash
# 默认运行在 0.0.0.0:5000
python3 web_api.py

# 运行在 127.0.0.1:8080
python3 web_api.py 8080 127.0.0.1

# 开启debug模式
python3 web_api.py 5000 0.0.0.0 debug
```

**API端点**:
- `POST /onebot/v11/webhook`: 接收onebotv11格式消息
- `GET /onebot/v11/messages`: 获取消息列表
- `GET /health`: 健康检查

### 运行文件上传工具
```bash
python3 upload_file.py <文件路径>
```

### 首次使用
1. 运行程序
2. 程序会显示二维码
3. 使用微信扫码登录
4. 登录成功后，程序会实时监控新消息
5. 当接收到以 "/" 开头的消息时，会执行命令并返回结果

---

## API 接口说明

### 主要 API 动作类型
- `GET_STUDENT_V1_PARENT_BYPARENTID_CHILDREN_LIST`: 获取学生列表
- `POST_STUDENT_V1_BYSCHOOLUID_CLASS_BYCLASSUID_STUDENTS`: 搜索学生
- `GET_KIDNOTE_V1_BYPARENTUID_BYCHILDUID_NOTES`: 获取留言
- `POST_KIDNOTE_V1_NOTE`: 发送留言
- `DELETE_KIDNOTE_V1_NOTE`: 删除留言
- `POST_MOBILE_V1_RESOURCE_CSTORE_UPLOADPOLICY`: 获取上传凭证
- `GET_AUTHORIZATION_V1_USER_OFFLINE_VERIFY`: 离线验证

### 云班 API（yunban.py）
- `/mis-cloud-route-server/api/classmember/v1/school/{schoolid}/classes`: 获取班级列表
- `/mis-cloud-route-server/api/kidnote/v4/parent/{parentuid}/child/{uid}/notes`: 获取留言
- `/mis-cloud-route-server/api/attendance/v3/{schoolid}/events`: 获取考勤事件
- `/mis-cloud-route-server/api/attendance/v1/{schoolid}/data`: 提交考勤数据

---

## 数据文件说明

### tokens.json
存储登录 Token，格式：
```json
{
  "userId": "用户ID",
  "token": "认证Token"
}
```

### uploads.json
记录已上传文件信息，格式：
```json
{
  "文件名": {
    "downloadUrl": "下载地址",
    "其他字段": "..."
  }
}
```

### logs/
按日期存储的日志文件，格式：`YYYY-MM-DD.log`

---

## 注意事项

1. **安全性**: 项目涉及真实 API，请勿在生产环境中滥用
2. **Token 管理**: Token 会保存在本地，请注意保护
3. **消息限制**: 单次发送消息长度不能超过 199 字符
4. **实验功能**: auto_attend.py 和 yunban.py 中的部分功能为实验性功能
5. **Web API**: web_api.py 需要单独运行，提供onebotv11消息接收服务
6. **定时任务**: main.py 主程序会自动启动定时任务，每30分钟获取一次消息
7. **Python兼容性**: 项目已兼容Python 3.8+，移除了match-case语法

---

## 开发计划（TODO）

- [ ] 多学生选择
- [ ] 消息发送超时处理
- [ ] 异常处理优化
- [ ] 添加更多命令功能
- [ ] 完善学生添加功能
- [ ] 实现process_message消息处理函数（web_api接收的onebotv11消息处理）
- [ ] 集成Web API和主程序（可选）
- [ ] 添加消息队列支持
- [ ] 实现消息去重和历史记录管理
- [ ] 添加配置管理（支持配置文件）

