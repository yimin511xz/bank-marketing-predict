# 01 · 需求 / 活 PRD 〔本项目活记忆 · AI 维护〕

> **作用**:这是本项目唯一的需求文档。所有新功能、缺陷、技术债都追加到这里,不要另起多个 PRD 文件。
> **更新时机**:每次有新需求、需求变更、验收标准变化时更新。

---

## 1. 需求来源

| 类型 | 来源 | 进入方式 |
|---|---|---|
| 功能需求 Feature | 用户 / 老师 | 写成用户故事 |
| 缺陷 Bug | 测试 / 线上日志 / 用户反馈 | 写复现步骤和期望结果 |
| 技术债 Tech Debt | 开发 / Review / CI/CD 故障 | 写影响和修复目标 |

---

## 2. Issue 生命周期

| 阶段 | 状态 | 动作 |
|---|---|---|
| 提出 | Open | 写清场景、目标、验收标准 |
| 排期 | Backlog / Todo | 决定优先级和负责人 |
| 开发 | In Progress | 从 main 开 feature 分支 |
| 评审 | In Review | 提 PR,等待 CI 和 Review |
| 合并 | Done | PR 合并 main,自动关闭 Issue |
| 验收 | Verified | 按验收标准确认 |

**追踪规则**:分支名带 Issue 号,PR 描述写 `closes #<编号>`。

---

## 3. 用户故事模板

```text
### US-<编号> <一句话标题> · 状态: Backlog
作为 <角色>,
我想要 <能力>,
以便 <价值>。

验收标准:
- AC1: Given <前提>,When <动作>,Then <可验证结果>。
- AC2: <补充标准>

技术备注:
- <可选:约束、边界、风险>
```

---

## 4. 需求清单

### US-1 初始化项目工程化与 CI · 状态: Backlog

作为 **项目开发者**,
我想要 项目具备基础工程结构、测试、lint/format 与 CI 门禁,
以便 后续每次提交都能自动检查代码质量,确保不会引入低级错误。

验收标准:
- AC1: 从 `main` 开 feature 分支完成初始化,不直接 push main。
- AC2: 目录结构符合 `00-project-context.md` 的目录地图(含 `src/`、`tests/`、`requirements.txt`、`requirements-dev.txt`、`Dockerfile`、`.github/workflows/ci.yml`)。
- AC3: PR 触发 CI,至少包含 ruff format --check、ruff check、pytest --cov --cov-fail-under=80、docker build。
- AC4: CI 全绿后合并 main。
- AC5: 数据文件(`data/*.csv`)和模型目录(`models/`)已写入 `.gitignore`,不会误入库。
- AC6: 本地 `docker run -p 8004:8501 <镜像名>` 后可访问 Streamlit 页面。

### US-2 数据加载与校验模块 · 状态: Backlog

作为 **系统开发者**,
我想要 一个健壮的数据加载模块,能正确读取 CSV 并校验列完整性,
以便 上层页面和训练模块依赖统一、可靠的数据入口。

验收标准:
- AC1: Given `data/train.csv` 存在且格式正确,When 调用 `load_data("train")`,Then 返回 pandas DataFrame 且包含全部 21 列(含 subscribe)。
- AC2: Given `data/test.csv` 存在且格式正确,When 调用 `load_data("test")`,Then 返回 DataFrame 且包含全部 20 列(无 subscribe)。
- AC3: Given 数据文件不存在,When 调用加载函数,Then 抛出明确错误信息,不返回 None 或空 DataFrame。
- AC4: 模块有对应单元测试(`tests/test_data_loader.py`),覆盖正常加载与文件缺失场景。

### US-3 交互式数据分析页面 · 状态: Backlog

作为 **银行营销分析师**,
我想要 在 Web 页面上交互式浏览银行营销数据,查看各特征分布、target 比例、特征间相关性,
以便 快速理解数据特征,为营销策略提供洞察。

验收标准:
- AC1: Given 启动 Streamlit 应用,When 打开浏览器访问,Then 默认展示数据分析页面,包含以下区块:
  - 数据概览(总行数、列数、缺失值统计)
  - 原始数据表格(可翻页、可排序)
  - subscribe 目标变量分布(饼图或柱状图,显示 yes/no 比例)
  - 至少 3 个关键特征的可交互分布图(用户可选特征名切换)
  - 特征相关性热力图
- AC2: Given 页面加载,When 用户切换特征选择或调整筛选条件,Then 图表实时更新(响应时间 < 3 秒)。
- AC3: Given 数据中包含缺失值或异常值,When 页面渲染,Then 缺失值在概览中明确标出,图表仍正常显示(crash 视为不通过)。
- AC4: 页面在 8004 端口可正常访问。

### US-4 离线模型训练模块 · 状态: Backlog

作为 **数据科学家**,
我想要 一个命令行/脚本入口对训练数据进行预处理并训练分类模型,并保存模型文件,
以便 后续在线预测系统加载模型使用。

验收标准:
- AC1: Given `data/train.csv` 存在,When 运行训练脚本,Then 完成数据预处理(编码分类变量、标准化数值变量)、训练模型、保存模型文件到 `models/` 目录。
- AC2: Given 训练完成,When 在训练集上评估(交叉验证),Then 模型 AUC >= 0.80。
- AC3: Given 训练完成,When 检查 `models/` 目录,Then 存在模型文件(如 `model.pkl`)和预处理管道文件(如 `preprocessor.pkl`)。
- AC4: Given 数据中无 subscribe 列(如 test.csv),When 误传入训练函数,Then 抛出明确错误。
- AC5: 模块有单元测试,覆盖模型训练流程(AUC 达标断言)和异常入参场景。

### US-5 在线预测页面 · 状态: Backlog

作为 **银行营销业务人员**,
我想要 在 Web 页面上通过点选表单输入客户特征,点击预测按钮后查看该客户是否会认购定期存款,
以便 在营销活动中快速筛选高意向客户,提高转化率。

验收标准:
- AC1: Given 启动 Streamlit 应用,When 导航到预测页面,Then 展示输入表单,包含以下必填字段(点选/下拉形式):
  - age(滑块,18-95)
  - job(下拉,从数据中提取的职业列表)
  - marital(单选:married/single/divorced)
  - education(下拉)
  - default(单选:yes/no/unknown)
  - housing(单选:yes/no/unknown)
  - loan(单选:yes/no/unknown)
  - contact(单选:cellular/telephone)
  - month(下拉)
  - day_of_week(下拉)
  - duration(数字输入)
  - campaign(数字输入)
  - pdays(数字输入)
  - previous(数字输入)
  - poutcome(下拉:failure/nonexistent/success)
  - 以及 5 个经济指标(emp_var_rate, cons_price_index, cons_conf_index, lending_rate3m, nr_employed)
- AC2: Given 表单填写完整,When 点击"预测"按钮,Then 显示预测结果:文字显示"会认购"/"不会认购",并附上认购概率百分比。
- AC3: Given 表单有必填字段为空,When 点击"预测",Then 显示输入错误提示,不崩溃。
- AC4: Given 模型未训练(`models/` 目录为空),When 进入预测页面,Then 显示友好提示"请先训练模型",不崩溃。
- AC5: 预测响应时间 < 2 秒(不含 Streamlit 自身重渲染)。

---

## 5. 非功能需求

- **安全**:密钥只进 Secrets,不进 Git。
- **可维护**:一需求一小 PR,避免大爆炸式提交。
- **可测试**:核心逻辑必须有单元测试(模型训练、数据加载、预测推理)。
- **可部署**:本地 `docker build` + `docker run` 后健康检查通过,8004 端口可访问。
- **性能**:数据分析页面图表渲染 < 3 秒;单次预测 < 2 秒。
