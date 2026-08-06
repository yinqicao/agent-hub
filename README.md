# Agent Hub

Agent Hub 的单体仓库骨架，包含 Vue 3 Web 前端、FastAPI API 服务和异步 Agent Worker。

## 目录

- `apps/web`：Vue 3 前端。
- `apps/api`：按业务域组织的 FastAPI 模块化单体。
- `apps/worker`：不暴露 HTTP 的异步 Agent 执行服务。
- `packages/contracts`：共享 API 与事件契约。
- `packages/prompts`：可版本化 Prompt 模板。
- `infrastructure`：本地容器编排和生产部署配置。
- `docs`：架构、API、数据库和 ADR 文档。

复制 `.env.example` 为 `.env` 后，再按需补充服务实现与依赖。
