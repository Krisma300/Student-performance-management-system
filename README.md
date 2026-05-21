# 学生成绩管理系统

基于 **Python FastAPI + Vue3** 的前后端分离学生成绩管理系统，适用于课程设计/毕业设计。

## 项目截图

| 登录页面 | 系统首页 |
|:---:|:---:|
| ![登录](docs/screenshots/登录.png) | ![主页面](docs/screenshots/主页面.png) |

| 学生管理 | 课程管理 |
|:---:|:---:|
| ![学生管理](docs/screenshots/学生管理.png) | ![课程管理](docs/screenshots/课程管理.png) |

| 成绩管理 | 数据统计 |
|:---:|:---:|
| ![成绩管理](docs/screenshots/成绩管理.png) | ![统计分析](docs/screenshots/统计分析.png) |

| 后端接口文档 |
|:---:|
| ![后端](docs/screenshots/后端.png) |

## 技术栈

### 后端
- Python 3.11+
- FastAPI (Web框架)
- SQLAlchemy 2.0 (ORM)
- SQLite (数据库)
- JWT (认证)
- Pydantic v2 (数据校验)

### 前端
- Vue 3 + TypeScript
- Vite (构建工具)
- Element Plus (UI组件库)
- Pinia (状态管理)
- Vue Router 4 (路由)
- ECharts (图表)
- Axios (HTTP请求)

## 项目结构

```
├── backend/
│   ├── app/
│   │   ├── api/           # API路由
│   │   ├── core/          # 核心组件(安全/异常/依赖)
│   │   ├── models/        # SQLAlchemy模型
│   │   ├── schemas/       # Pydantic模式
│   │   ├── services/      # 业务逻辑层
│   │   ├── utils/         # 工具函数
│   │   ├── config.py      # 配置管理
│   │   ├── database.py    # 数据库连接
│   │   └── main.py        # FastAPI入口
│   ├── data/              # SQLite数据库文件
│   ├── seed_data.py       # 初始数据脚本
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── api/           # API请求封装
│   │   ├── components/    # 公共组件
│   │   ├── layouts/       # 布局组件
│   │   ├── router/        # 路由配置
│   │   ├── stores/        # Pinia状态
│   │   ├── types/         # TypeScript类型
│   │   ├── utils/         # 工具函数
│   │   └── views/         # 页面视图
│   └── package.json
├── docs/screenshots/      # 项目截图
└── README.md
```

## 快速启动

### 1. 后端启动

```bash
cd backend
pip install -r requirements.txt
python seed_data.py          # 初始化数据
python -m uvicorn app.main:app --reload --port 8000
```

后端运行在 http://localhost:8000
Swagger 文档: http://localhost:8000/docs

### 2. 前端启动

```bash
cd frontend
npm install
npm run dev
```

前端运行在 http://localhost:5173

## 默认账号

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | admin | admin123 |
| 教师 | teacher001 | teacher123 |
| 学生 | student001 | student123 |

## 功能模块

- **登录认证** - JWT认证、权限控制、角色鉴权
- **学生管理** - 增删改查、分页查询、搜索筛选
- **教师管理** - 增删改查、分页查询
- **课程管理** - 增删改查、教师绑定
- **成绩管理** - 录入修改删除、自动计算总成绩和GPA
- **数据统计** - 平均分、分布图、排名、雷达图
- **个人中心** - 修改密码、查看信息

## API 接口

所有接口以 `/api` 为前缀，需携带 JWT Token:

```
POST /api/auth/login        # 登录
GET  /api/students          # 学生列表
POST /api/students          # 新增学生
GET  /api/teachers          # 教师列表
GET  /api/courses           # 课程列表
GET  /api/grades            # 成绩列表
GET  /api/statistics/dashboard  # 首页统计
```

详细接口文档请访问 http://localhost:8000/docs

## 成绩计算规则

- 总成绩 = 平时成绩 × 0.2 + 期中成绩 × 0.3 + 期末成绩 × 0.5
- GPA = (总成绩 - 50) / 10 （当总成绩 ≥ 60），不及格为 0

## License

MIT
