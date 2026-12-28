# 用户召回 Agent API

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)

一个基于 FastAPI 的企业级用户召回系统，支持通过短信和企业微信触达用户，并提供 H5 落地页用于优惠券领取和转化追踪。

## 🎯 功能特性

- 🔐 **商户登录认证** - 支持用户名密码登录，Token 管理
- 📦 **订单管理** - 批量创建订单数据，灵活查询
- 📢 **用户召回** - 创建召回任务，支持短信和企业微信多渠道触达
- 🎫 **优惠券系统** - H5 落地页展示和领取优惠券
- 📊 **数据追踪** - 完整的用户点击、领取行为记录
- 🔄 **连接池管理** - 数据库连接优化，支持高并发

## 📋 技术栈

| 组件 | 技术方案 |
|------|--------|
| **框架** | FastAPI + Uvicorn |
| **数据库** | MySQL 5.7+ (PyMySQL) |
| **连接池** | DBUtils |
| **模板引擎** | Jinja2 |
| **短信服务** | 云片网 (yunpian_python_sdk) |
| **企业微信** | wechatpy |
| **认证** | SHA256 (建议生产环境升级) |

## 🏗️ 项目架构

```
recall-api/
├── main.py                      # 主应用入口（FastAPI）
├── db/                          # 数据库层
│   ├── config.py               # 数据库配置参数
│   └── connection.py           # 连接池初始化管理
├── services/                    # 业务服务层（核心业务逻辑）
│   ├── base_service.py         # 基础服务类
│   ├── merchant_service.py     # 商户认证和管理
│   ├── order_service.py        # 订单创建和查询
│   ├── recall_service.py       # 用户召回和触达
│   └── dao/                    # 数据访问对象层
│       ├── base_dao.py         # DAO 基类
│       ├── merchant_dao.py     # 商户数据访问
│       ├── order_dao.py        # 订单数据访问
│       ├── recall_dao.py       # 召回数据访问
│       └── query_builder.py    # SQL 查询构建器
├── models/                      # 数据模型定义
│   └── user_portrait.py        # 用户画像模型
├── templates/                   # 前端模板（HTML）
│   ├── landing.html            # 优惠券落地页
│   └── error.html              # 错误提示页面
├── static/                      # 静态资源
│   └── static.css              # 样式文件
├── utils/                       # 工具函数库
│   ├── sms/                    # 短信工具
│   │   └── yunpian.py         # 云片短信 SDK 包装
│   └── qywechat/              # 企业微信工具
│       └── qywechat.py        # 企业微信 SDK 包装
├── aiops.sql                    # 数据库初始化脚本
├── requirements.txt             # Python 依赖包
├── .env                         # 环境变量配置（git ignore）
└── README.md                    # 项目说明文档
```

### 架构说明

- **Controller 层**: FastAPI 路由直接处理 HTTP 请求
- **Service 层**: 包含所有业务逻辑，调用 DAO 层访问数据
- **DAO 层**: 数据持久化层，使用 QueryBuilder 动态构建 SQL 语句
- **DB 层**: 连接池管理，统一处理数据库连接

## ⚡ 快速开始

### 环境要求

- **Python**: 3.8 或更高版本
- **MySQL**: 5.7 或更高版本
- **pip**: Python 包管理工具

### 1️⃣ 克隆项目

```bash
git clone <your-repository-url>
cd recall-api
```

### 2️⃣ 创建虚拟环境

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3️⃣ 安装依赖

```bash
pip install -r requirements.txt
```

### 4️⃣ 数据库初始化

```bash
# 创建数据库并导入 SQL 脚本
mysql -u root -p < aiops.sql

# 或者手动操作
# 1. 登录 MySQL: mysql -u root -p
# 2. 创建数据库: CREATE DATABASE aiops;
# 3. 导入脚本: source aiops.sql;
```

### 5️⃣ 配置环境变量

创建项目根目录下的 `.env` 文件：

```env
# ========== 数据库配置 ==========
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=aiops
DB_PASSWORD=your_password_here
DB_NAME=aiops
CHARSET=UTF8MB4

# ========== 云片短信配置（可选）==========
YUNPIAN_API_KEY=your_yunpian_api_key

# ========== 企业微信配置（可选）==========
WECHAT_CORP_ID=your_corp_id
WECHAT_SECRET=your_secret
```

### 6️⃣ 启动应用

```bash
# 开发环境（自动重载）
uvicorn main:app --reload --host 0.0.0.0 --port 8001

# 生产环境（多进程）
uvicorn main:app --host 0.0.0.0 --port 8001 --workers 4
```

### 7️⃣ 验证服务

服务启动后，访问以下地址：

- **API 文档**: http://localhost:8001/docs (Swagger UI)
- **ReDoc**: http://localhost:8001/redoc (ReDoc 文档)
- **API 根路径**: http://localhost:8001/

## 📡 API 接口文档

### 1️⃣ 用户登录

**端点**: `POST /login`

用商户账号登录系统。

**请求示例**:
```json
{
  "username": "merchant_001",
  "password": "password123"
}
```

**响应示例**:
```json
{
  "status_code": "200",
  "username": "merchant_001",
  "name": "商户名称",
  "token": "<example-token>",
  "message": "登录成功"
}
```

---

### 2️⃣ 批量创建订单

**端点**: `POST /orders/create`

批量导入订单数据到系统。

**请求示例**:
```json
{
  "orders": [
    {
      "merchant_id": 1,
      "user_name": "张三",
      "order_amount": 100.50,
      "order_time": "2024-01-15 12:30:00"
    },
    {
      "merchant_id": 1,
      "user_name": "李四",
      "order_amount": 250.00,
      "order_time": "2024-01-15 13:45:00"
    }
  ]
}
```

**响应示例**:
```json
{
  "status_code": "200",
  "message": "订单创建成功",
  "created_count": 2
}
```

---

### 3️⃣ 创建用户召回任务

**端点**: `POST /recalls/create`

创建召回任务，系统将通过短信或企业微信发送触达消息。

**请求示例**:
```json
{
  "recall_users": [
    {
      "merchant_id": 1,
      "user_name": "张三",
      "product": "游戏充值卡",
      "product_type": "游戏",
      "contact": "13800138000",
      "contact_type": "mobile"
    },
    {
      "merchant_id": 1,
      "user_name": "李四",
      "product": "会员套餐",
      "product_type": "会员",
      "contact": "lisi@company.com",
      "contact_type": "email"
    }
  ]
}
```

**响应示例**:
```json
{
  "status_code": "200",
  "message": "召回任务创建成功",
  "task_id": "recall_20240115_001",
  "recall_count": 2
}
```

---

### 4️⃣ H5 优惠券落地页

**端点**: `GET /landing/{token}`

用户点击短信或企业微信中的链接，访问此页面展示优惠券。

**参数**:
- `token` (路径参数): 召回 token，唯一标识用户和活动

**返回**: HTML 页面，展示优惠券信息和领取按钮

**示例**: `http://localhost:8001/landing/eyJhbGciOiJIUzI1NiIs...`

---

### 5️⃣ 领取优惠券

**端点**: `POST /coupon/get`

用户点击落地页上的"领取"按钮时调用此接口。

**请求示例**:
```json
{
  "token": "<example-token>",
  "username": "张三"
}
```

**响应示例**:
```json
{
  "status_code": "200",
  "message": "优惠券领取成功！请前往游戏内商城使用。",
  "coupon_code": "COUPON_20240115_001",
  "coupon_amount": "50元"
}
```

## 📚 开发指南

### 数据库连接

项目使用 **DBUtils 连接池**管理数据库连接，提供以下功能：
- 连接复用，减少连接开销
- 自动处理连接失败
- 支持高并发场景

**配置位置**: [db/connection.py](db/connection.py)

```python
# 使用示例
from db.connection import pool

connection = pool.connection()
cursor = connection.cursor()
```

### 服务层架构

#### Service 层
- 包含所有业务逻辑处理
- 负责流程控制和数据验证
- 调用 DAO 层获取或修改数据

#### DAO 层
- 数据持久化操作
- 使用 QueryBuilder 构建动态 SQL
- 与数据库交互的唯一入口

**示例**:
```python
# Service 层
class OrderService:
    def create_order(self, order_data):
        # 业务逻辑处理
        return OrderDAO.insert(order_data)

# DAO 层
class OrderDAO:
    @staticmethod
    def insert(data):
        query = QueryBuilder.insert('orders').values(data)
        # 执行 SQL
```

### 用户召回业务流程

```
1. 创建召回任务
   ↓
2. 系统生成唯一 Token
   ↓
3. 短信/企业微信 API 发送消息
   ↓
4. 记录发送日志（contact_time）
   ↓
5. 用户点击链接 → /landing/{token}
   ↓
6. 记录点击行为（click_time）
   ↓
7. 用户领取优惠券 → /coupon/get
   ↓
8. 记录领取行为（coupon_time）
```

### QueryBuilder 使用

[services/dao/query_builder.py](services/dao/query_builder.py) 提供 SQL 构建工具：

```python
from services.dao.query_builder import QueryBuilder

# SELECT 查询
query = QueryBuilder.select('orders') \
    .where('merchant_id', '=', 1) \
    .limit(10)

# INSERT 操作
query = QueryBuilder.insert('orders').values(data)

# UPDATE 操作
query = QueryBuilder.update('orders') \
    .set('status', 'completed') \
    .where('id', '=', 123)
```

## ⚠️ 生产部署注意事项

### 安全性

| 项 | 当前状态 | 建议改进 |
|----|--------|---------|
| **密码加密** | SHA256 | ✅ 使用 bcrypt 或 argon2 |
| **Token 管理** | 内存存储，重启丢失 | ✅ 使用 Redis 持久化 token |
| **HTTPS** | 未启用 | ✅ 使用 SSL/TLS 证书 |
| **CORS** | 未配置 | ✅ 配置跨域白名单 |
| **速率限制** | 未实现 | ✅ 实现 API 速率限制 |
| **输入验证** | 基础验证 | ✅ 增强数据验证和清理 |

### 功能建议

| 功能 | 优先级 | 说明 |
|-----|-------|------|
| **请求日志** | 高 | 记录所有 API 请求用于审计 |
| **性能监控** | 高 | 添加性能指标收集和告警 |
| **错误处理** | 高 | 统一错误响应格式 |
| **API 版本管理** | 中 | 支持多个 API 版本 |
| **数据导出** | 中 | 支持召回报告导出 |
| **定时任务** | 中 | 后台异步处理任务队列 |

### 部署检查清单

- [ ] 数据库备份策略已制定
- [ ] 环境变量已正确配置
- [ ] 日志系统已配置
- [ ] 监控告警已启用
- [ ] SSL 证书已部署
- [ ] 防火墙规则已配置
- [ ] 定期安全审计已计划

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交 Issue。
