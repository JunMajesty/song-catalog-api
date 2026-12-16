# song-catalog-api

基于真实开源项目 [`testdrivenio/fastapi-sqlmodel-alembic`](https://github.com/testdrivenio/fastapi-sqlmodel-alembic) 的 fork 改造，用于展示后端工程能力：读懂源码、定位问题、做可验证的改进、编写集成测试、生成文档与压测数据。

- 上游作者：testdriven.io
- 上游许可证：MIT（见 `LICENSE`）
- 本仓库保留上游 MIT 许可与版权声明
- 上游的架构与接口形态归功于原作者

## 真实改造点

上游面向 PostgreSQL 并使用 SQLModel + Alembic 迁移链，本地复现需要数据库服务与迁移步骤。

具体改动：保留上游 Song(name, artist) 真实字段，用 SQLite 建表替代迁移链，加入分页、索引、集成测试与压测；SQLModel/Alembic 的设计归功于原作者。

## 本地运行与复现

见各框架标准启动方式。验证命令：

```bash
python -m pytest tests/ --cov=app --cov-report=term-missing -q
python scripts/benchmark.py
```

## 说明

测试与压测数字均来自本机真实运行，保存在 `docs/` 下；不同环境会有差异。
