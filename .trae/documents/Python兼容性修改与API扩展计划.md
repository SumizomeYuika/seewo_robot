# 实现计划：Python版本兼容性与API扩展

## 任务概述
1. 向下兼容Python版本（降低到Python 3.8+）
2. 修改消息获取逻辑，支持作为参数传入处理API
3. 添加Flask API端点接收onebotv11格式消息上报

## 具体实现步骤

### 步骤1：分析当前Python版本依赖

**检查位置**: [main.py](file:///workspace/main.py)
- 查找Python 3.10+特性使用情况
- 识别需要修改的语法（如match-case语句）

### 步骤2：修改Python版本兼容性

#### 2.1 修改main.py中的match-case语句
- **位置**: [main.py#L65-75](file:///workspace/main.py#L65-75)
- **改动**: 将match-case改为if-elif-else兼容Python 3.8

#### 2.2 更新README.md中的版本要求
- **位置**: [README.md#L12](file:///workspace/README.md#L12)
- **改动**: 将"Python 3.10+"改为"Python 3.8+"

### 步骤3：重构消息获取逻辑

#### 3.1 修改msg.py类
- **位置**: [msg.py](file:///workspace/msg.py)
- **改动**: 将`get_content()`和`get_id()`方法重构为静态方法或独立函数
- **目的**: 支持将消息获取作为参数传入处理函数

#### 3.2 创建消息处理框架
- 新增函数`process_message(content: str)`作为消息处理入口
- 使用pass占位符，等待后续实现
- 支持命令解析和执行

### 步骤4：添加Flask API端点

#### 4.1 创建新的Flask应用模块
- 新建`web_api.py`文件
- 使用Flask框架提供REST API

#### 4.2 实现onebotv11消息接收端点
- **端点**: `POST /onebot/v11/webhook`
- **功能**: 接收onebotv11格式的消息上报
- **处理**: 接收后无需操作（pass占位）

#### 4.3 添加Flask依赖说明
- 更新README.md中的依赖列表
- 添加Flask安装说明

### 步骤5：添加定时任务功能

#### 5.1 创建定时消息获取函数
- 函数名: `scheduled_fetch_messages()`
- 周期: 每30分钟执行一次
- 逻辑: 获取最新消息并传入处理函数

#### 5.2 集成定时任务到主程序
- 在main.py中集成定时调度器
- 使用schedule库或threading实现

### 步骤6：更新Code Wiki文档

- 更新文档中的Python版本要求
- 添加新模块说明
- 更新依赖关系图

## 文件修改清单

| 文件 | 操作 | 说明 |
|------|------|------|
| main.py | 修改 | match-case改为if-elif; 添加定时任务 |
| msg.py | 修改 | 重构消息获取方法 |
| README.md | 修改 | 更新Python版本要求; 添加Flask依赖 |
| web_api.py | 新建 | Flask API服务 |
| Code_Wiki.md | 修改 | 更新文档内容 |

## 依赖更新

### 新增依赖
- Flask (Web API服务)
- APScheduler 或 schedule (定时任务)

### pip安装命令
```bash
pip3 install requests numpy pillow requests_toolbelt flask schedule
```

## 兼容性修改示例

### match-case修改为if-elif

**原代码** ([main.py#L65-75](file:///workspace/main.py#L65-75)):
```python
match args[0]:
    case "getpass":
        send_msg(stu_msg,str(getpass(...)))
    case "发送音乐":
        ...
    case _:
        ...
```

**修改后**:
```python
if args[0] == "getpass":
    send_msg(stu_msg,str(getpass(...)))
elif args[0] == "发送音乐":
    ...
else:
    ...
```

## 验证步骤

1. Python版本测试：使用Python 3.8运行main.py
2. Flask API测试：启动web_api.py并发送测试请求
3. 定时任务测试：确认每30分钟触发消息获取
4. onebotv11测试：发送符合onebotv11格式的测试消息
