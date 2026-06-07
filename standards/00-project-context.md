# 00 · 项目上下文 〔本项目活记忆 · AI 维护〕

> **作用**:这是项目的"身份档案"。AI 接管项目时先读这里,了解项目目标、技术栈、目录、部署取值。
> **更新时机**:架构、技术栈、目录结构、端口、部署目录、重要约束变化时更新。

---

## 1. 项目是什么

- **项目名称**:`bank-marketing-predict`
- **一句话目标**:基于银行营销历史数据,提供交互式数据分析与客户认购预测服务。
- **使用者/受益者**:银行营销分析师 / 业务人员
- **核心功能**:
  - 交互式数据分析页面(数据概览、特征分布、相关性、筛选)
  - 离线模型训练 + 在线认购预测(用户通过点选表单输入特征,实时返回是否会认购定期存款)
- **输入/数据**:葡萄牙银行营销数据(`data/train.csv` 含标签 22500 条,`data/test.csv` 无标签),公开数据集,不敏感,**不进 Git**(`.gitignore` 排除)。

## 2. 技术栈

| 层 | 选型 | 理由 |
|---|---|---|
| 语言/运行时 | Python 3.11 | 课程指定;ML 生态成熟 |
| Web/应用框架 | Streamlit | 课程指定;快速构建数据交互页面,适合分析与预测场景 |
| ML 框架 | scikit-learn | 经典分类模型,适合表格数据 |
| 测试 | pytest + pytest-cov | 课程指定;标准 Python 测试框架 |
| 格式/静态检查 | ruff (format + check) | 课程指定;快且一站式的 Python 工具 |
| 打包/运行 | Docker | 课程指定;可复现部署 |
| CI/CD | GitHub Actions (仅 CI,不做 CD) | 目标:跑通 CI,本地部署 |

## 3. 目录地图

```text
bank-marketing-predict/
├── standards/                     # AI 项目记忆与通用规范
├── data/                          # 数据集(不进 Git)
│   ├── train.csv                  # 训练集 22500 条,含 subscribe 标签
│   └── test.csv                   # 测试集,无标签
├── src/                           # 源码
│   ├── __init__.py
│   ├── app.py                     # Streamlit 入口,组装页面
│   ├── data_loader.py             # 数据加载与校验
│   ├── model_trainer.py           # 离线模型训练与保存
│   ├── predictor.py               # 模型加载与在线预测
│   └── pages/                     # Streamlit 多页面
│       ├── __init__.py
│       ├── analysis.py            # 数据分析页面
│       └── prediction.py          # 在线预测页面
├── models/                        # 训练产物(不进 Git)
├── tests/                         # 测试
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_model_trainer.py
│   └── test_predictor.py
├── requirements.txt               # 生产运行依赖
├── requirements-dev.txt           # CI/本地检查依赖
├── Dockerfile                     # 容器构建
├── .github/workflows/
│   └── ci.yml                     # CI 门禁(不配 CD)
└── README.md
```

> 新增目录前先更新本节,避免项目越做越散。

## 4. 质量门槛

| 类型 | 本项目标准 |
|---|---|
| 格式检查 | `ruff format --check .` |
| 静态检查 | `ruff check .` |
| 单元测试 | `pytest` |
| 覆盖率 | `>=80%` |
| 构建 | `docker build` 成功(CI 执行) |
| 业务/模型指标 | 模型 AUC >= 0.80;预测接口返回概率与二分类结果 |

## 5. 不变约束

- 密钥、密码、私钥、Token **绝不写进代码或文档**,只进 GitHub Secrets / 环境变量。
- 数据集(`data/`)与模型产物(`models/`)**不进 Git**,通过 `.gitignore` 排除。
- `main` 分支受保护,日常开发必须走 feature 分支 + PR。
- CI 红灯不合并。
- 不做 CD(远程部署),仅本地 `docker run` 部署验证。

## 6. 部署/CI 占位符取值

> `guides/` 和 workflow 里的通用占位符,在本项目里的真实值只写这里。

| 占位符 | 本项目取值 | 说明 |
|---|---|---|
| `<APP>` | `bank-marketing-predict` | 应用名/镜像名/容器名 |
| `<DEPLOY_DIR>` | 不适用(仅本地部署) | 无远程服务器 |
| `<PORT>` | `8004` | 服务端口(主机端口) |
| `<PORT_MAX>` | `8014` | 端口回退上限 |
| `<PYVER>` | `3.11` | Python 版本 |
| `<HEALTHCHECK>` | `/_stcore/health` 或 `/` | Streamlit 健康检查 |
| `<SSH_USER>` | 不适用(仅本地部署) | 无远程部署 |
| `<SSH_HOST>` | 不适用(仅本地部署) | 无远程部署 |

> **端口说明**:容器内端口固定 8501(Streamlit 默认);主机端口 8004,被占用时回退到 8014。
