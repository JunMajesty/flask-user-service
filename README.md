# flask-user-service

基于真实开源项目 [`damianoalves/flask-service`](https://github.com/damianoalves/flask-service) 的 fork 改造，用于展示后端工程能力：读懂源码、定位问题、做可验证的改进、编写集成测试、生成文档与压测数据。

- 上游作者：damianoalves
- 上游许可证：MIT（见 `LICENSE`）
- 本仓库保留上游 MIT 许可与版权声明
- 上游的架构与接口形态归功于原作者

## 真实改造点

上游是模块化 Flask 服务样板，User 模型依赖 PostgreSQL 与 sqlalchemy_utils.EmailType，本地运行需要额外服务。

具体改动：保留上游 User(fullname, username) 真实字段，用 SQLite 应用工厂替代 PostgreSQL，加入分页、集成测试与压测；模块化分层归功于原作者。

## 本地运行与复现

见各框架标准启动方式。验证命令：

```bash
python -m pytest tests/ --cov=app --cov-report=term-missing -q
python scripts/benchmark.py
```

## 说明

测试与压测数字均来自本机真实运行，保存在 `docs/` 下；不同环境会有差异。
