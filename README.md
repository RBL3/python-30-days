# Python 30 天实战训练营

## 1. 学习目标

- 学习周期：30 天
- 每天投入：2～3 小时
- 总投入：60～90 小时
- 学习语言：Python 3.12+
- 包管理工具：uv
- 学习方向：Python 基础 → Python 进阶 → 后端开发 → 工程化 → AI Agent 开发基础

### 学习者背景

具备 React、TypeScript、前端工程化经验，学习时重点关注：

- Python 与 TypeScript 的语法差异
- Python 的类型系统和运行机制
- Python 异步编程与 JavaScript Promise 的区别
- FastAPI 与前端的协作方式
- Python 在 LLM、AI Agent 开发中的应用

## 2. 30 天学习任务

### 第一阶段：Python 核心语法（Day 1～7）

- [ ] Day 01：Python 环境、变量和基础数据类型
  - Python 解释器、REPL、脚本运行
  - int、float、str、bool、None
  - 字符串格式化、切片和常用方法
  - 动态类型、类型转换、== 与 is
  - 习题：用户信息录入程序

- [ ] Day 02：Python 数据结构
  - list、tuple、dict、set
  - 索引、切片、遍历
  - 推导式
  - 可变与不可变对象
  - 习题：通讯录管理程序

- [ ] Day 03：函数与作用域
  - 函数定义、参数、返回值
  - 默认参数、关键字参数
  - \*args、\*\*kwargs
  - lambda、闭包、作用域
  - 习题：函数化数据处理工具

- [ ] Day 04：面向对象编程
  - class、self、**init**
  - 实例属性和类属性
  - 继承、多态、封装
  - classmethod、staticmethod、property
  - dataclass
  - 习题：用户和订单管理系统

- [ ] Day 05：异常处理和文件操作
  - try、except、else、finally
  - raise、自定义异常
  - with 上下文管理
  - 文件读写、pathlib
  - JSON、CSV
  - 习题：JSON 文件持久化管理程序

- [ ] Day 06：模块、包和环境变量
  - import、from import
  - **init**.py
  - 相对导入与绝对导入
  - **name** == "**main**"
  - os.environ、.env
  - 习题：拆分一个多模块 Python 项目

- [ ] Day 07：第一阶段综合实践
  - 复习 Day 1～6
  - 独立完成命令行任务管理程序
  - 支持新增、删除、修改、查询任务
  - 使用 JSON 保存数据
  - 编写 README 和基本测试
  - 阶段验收：能够独立组织一个小型 Python 项目

### 第二阶段：Python 进阶（Day 8～14）

- [ ] Day 08：类型注解
  - 基础类型注解
  - list[str]、dict[str, int]
  - Optional、Union、Any
  - 函数参数和返回值类型
  - 习题：为 Day 7 项目补充类型注解

- [ ] Day 09：泛型与结构化类型
  - TypeVar、Generic
  - TypedDict
  - Protocol
  - 类型约束
  - 习题：实现通用数据响应结构

- [ ] Day 10：装饰器
  - 函数作为对象
  - 闭包
  - 普通装饰器
  - 带参数的装饰器
  - functools.wraps
  - 习题：实现日志、计时、权限装饰器

- [ ] Day 11：迭代器和生成器
  - iterable、iterator
  - iter、next
  - yield
  - 生成器表达式
  - 惰性求值
  - 习题：实现大文件逐行处理工具

- [ ] Day 12：上下文管理器
  - with 原理
  - **enter**、**exit**
  - contextlib.contextmanager
  - 资源释放
  - 习题：实现自定义文件处理上下文管理器

- [ ] Day 13：多线程和多进程
  - threading
  - multiprocessing
  - GIL
  - CPU 密集型与 I/O 密集型
  - 线程池、进程池
  - 习题：并发下载任务

- [ ] Day 14：Python 异步编程
  - async、await
  - asyncio
  - coroutine
  - create_task、gather
  - 超时和异常处理
  - 习题：异步任务调度程序
  - 阶段验收：能够编写并发和异步 Python 程序

### 第三阶段：Python 后端开发（Day 15～21）

- [ ] Day 15：HTTP 与网络编程
  - HTTP 请求与响应
  - GET、POST、PUT、DELETE
  - Headers、Status Code
  - JSON
  - httpx
  - 习题：编写异步 HTTP 客户端

- [ ] Day 16：Pydantic 数据验证
  - BaseModel
  - Field
  - 字段校验
  - 嵌套模型
  - 序列化和反序列化
  - 习题：定义用户和聊天消息模型

- [ ] Day 17：FastAPI 基础
  - 路由
  - Path、Query
  - Request Body
  - Response Model
  - 自动生成 OpenAPI 文档
  - 习题：实现用户 CRUD API

- [ ] Day 18：FastAPI 进阶
  - Depends 依赖注入
  - Middleware
  - 异常处理
  - 生命周期
  - 习题：实现统一异常处理和请求日志

- [ ] Day 19：数据库与 ORM
  - PostgreSQL
  - SQLAlchemy
  - ORM 模型
  - CRUD
  - 事务
  - 异步数据库操作
  - 习题：实现聊天记录持久化

- [ ] Day 20：Redis 与缓存
  - Redis 数据结构
  - Key、Value
  - 过期时间
  - 缓存读写
  - 基础队列概念
  - 习题：实现 API 缓存

- [ ] Day 21：SSE 流式响应
  - StreamingResponse
  - 异步生成器
  - SSE 协议
  - 心跳与连接断开处理
  - 前端消费流式数据
  - 阶段项目：LLM Chat Backend

第三阶段综合项目要求：

- POST /api/chat
- POST /api/chat/stream
- GET /api/conversations
- POST /api/conversations
- PostgreSQL 会话持久化
- Redis 缓存
- Pydantic 数据验证
- 异常处理
- 环境变量管理

### 第四阶段：工程化和部署（Day 22～30）

- [ ] Day 22：uv 和 Python 项目管理
  - pyproject.toml
  - uv init、uv add、uv sync
  - uv.lock
  - 虚拟环境
  - 依赖分组
  - 习题：规范化已有项目

- [ ] Day 23：代码规范与静态检查
  - Ruff
  - 格式化
  - Lint
  - mypy
  - 习题：为项目配置自动代码检查

- [ ] Day 24：自动化测试
  - pytest
  - fixture
  - 参数化测试
  - mock
  - 异步测试
  - API 测试
  - 习题：为 Chat Backend 编写测试

- [ ] Day 25：日志和配置管理
  - logging
  - 结构化日志
  - 环境变量
  - Pydantic Settings
  - 开发、测试、生产环境配置
  - 习题：实现统一配置管理

- [ ] Day 26：Docker 容器化
  - Dockerfile
  - 镜像和容器
  - Volume
  - Network
  - Docker Compose
  - 习题：容器化 FastAPI、PostgreSQL、Redis

- [ ] Day 27：Linux 部署基础
  - SSH
  - 进程管理
  - 端口检查
  - 文件权限
  - 环境变量
  - 日志排查
  - 习题：在 Linux 环境启动 Python 服务

- [ ] Day 28：生产服务部署
  - Uvicorn
  - ASGI
  - Worker
  - Nginx 反向代理
  - HTTPS
  - 健康检查
  - 习题：部署完整 API 服务

- [ ] Day 29：服务安全与稳定性
  - 超时
  - 重试
  - 限流
  - CORS
  - 鉴权
  - 密钥管理
  - SQL 注入防护
  - 习题：完善服务安全策略

- [ ] Day 30：最终项目验收
  - 完整部署 Chat Backend
  - API 功能测试
  - 日志和异常排查
  - README
  - 架构图
  - CI/CD 基础
  - 最终代码 Review
  - 总结 Python 学习成果

## 3. 学习资料

### 官方文档

- Python：https://docs.python.org/zh-cn/3/
- FastAPI：https://fastapi.tiangolo.com/zh/
- Pydantic：https://docs.pydantic.dev/latest/
- SQLAlchemy：https://docs.sqlalchemy.org/
- uv：https://docs.astral.sh/uv/
- pytest：https://docs.pytest.org/
- Docker：https://docs.docker.com/

### 推荐书籍

1. 《Python编程：从入门到实践》（第 3 版）
2. 《Python Cookbook》（第 3 版）
3. 《流畅的 Python》（第 2 版）

## 4. 每日验收规则

每天学习完成后必须提交：

- 当天的代码
- 习题答案
- 运行结果
- README 学习总结
- 遇到的问题

每日评分：

| 项目     | 分数 |
| -------- | ---: |
| 基础练习 |   30 |
| 综合练习 |   40 |
| 代码质量 |   20 |
| 学习总结 |   10 |
| 总分     |  100 |

80 分及以上通过。

未通过时，先修复问题并重新验收，不自动进入下一天。

## 5. 学习规则

1. 每天学习 2～3 小时。
2. 中文资料优先。
3. 以实际编码为主，不以阅读教程代替练习。
4. 不要求一次性完成全部任务。
5. 每天提交 GitHub 后进行代码 Review。
6. 验收通过后再进入下一天。
7. 不允许跳过未通过的阶段任务。
8. 根据实际掌握程度调整难度和学习时间。

## 6. 最终学习目标

完成 30 天后，能够：

- 独立编写规范的 Python 项目。
- 熟练使用 Python 类型注解和异步编程。
- 使用 FastAPI 构建后端服务。
- 使用 PostgreSQL 和 Redis。
- 实现 SSE 流式响应。
- 编写测试并完成代码质量检查。
- 使用 Docker 部署 Python 服务。
- 理解 LLM API 集成所需的 Python 基础。

下一阶段：学习 LLM 应用开发、RAG、Tool Calling、MCP 和 AI Agent。
