# PROGRESS · 项目进度 〔本项目活记忆 · AI 维护〕

> **记录**:已完成、当前在做、下一步、决策(ADR)、踩坑(GOTCHAS)。倒序排列,最新的在最上面。
> **更新时机**:每完成一个模块/决策/踩坑后立即追加。

---

## 当前状态

- **六步流程位置**:第①步准备中(项目上下文与需求已填写,等待人工确认后进入第②步)
- **最后更新**:2026-06-07 · by AI

---

## 决策记录 (ADR)

_暂无_

---

## 踩坑记录 (GOTCHAS)

_暂无_

---

## 进度时间线

### 2026-06-07 · 项目初始化阶段

- [x] 填写 `standards/00-project-context.md`(项目身份、技术栈、目录地图、端口 8004)
- [x] 填写 `standards/01-requirements.md`(US-1 ~ US-5 用户故事与验收标准)
- [x] 创建 `standards/PROGRESS.md`

---

## TODO · 第一批

> 待人工确认以上内容后,按以下顺序推进:

1. **项目工程化骨架**(对应 US-1)
   - 创建目录结构(`src/`, `src/pages/`, `tests/`, `models/`)
   - 编写 `requirements.txt`、`requirements-dev.txt`
   - 编写 `Dockerfile`
   - 编写 `.github/workflows/ci.yml`
   - 编写 `.gitignore`(排除 `data/`、`models/`、`__pycache__`、`.venv/` 等)

2. **数据加载模块**(对应 US-2)
   - 编写 `src/data_loader.py`:加载 train/test CSV,列校验,基础清洗
   - 编写 `tests/test_data_loader.py`:正常加载 + 文件缺失用例

3. **数据分析页面**(对应 US-3)
   - 编写 `src/pages/analysis.py`:数据概览、分布图、相关性热力图
   - 编写 `src/app.py`:Streamlit 入口,组装页面导航

4. **模型训练模块**(对应 US-4)
   - 编写 `src/model_trainer.py`:预处理(编码+标准化) + 训练(逻辑回归/随机森林) + 保存
   - 编写 `tests/test_model_trainer.py`:训练流程 + AUC 门槛 + 异常输入

5. **在线预测页面**(对应 US-5)
   - 编写 `src/predictor.py`:模型加载 + 单条推理
   - 编写 `src/pages/prediction.py`:输入表单 + 预测结果展示
   - 编写 `tests/test_predictor.py`:正常推理 + 模型缺失场景

6. **本地 CI 自检 + 联调**
   - ruff format --check + ruff check
   - pytest --cov --cov-fail-under=80
   - docker build + docker run -p 8004:8501 验证
   - 启动后提供 URL 供人工验证
