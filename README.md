# ACRdemo

用于演示 **ACR（AI Code Review）** 在 GitHub PR 上的审查闭环的示例仓库。

> ⚠️ **本仓库的代码故意包含多种常见安全缺陷**（SQL 注入、命令注入、硬编码密钥、路径遍历、不安全反序列化、弱哈希、XSS 等），
> 仅用于代码审查演示与教学，**请勿用于生产环境**。

## 演示内容

`feature/security-demo` 分支包含一段迷你的 Python / JS 示例服务：

- `app/config.py` — 演示配置（含硬编码密钥与调试开关）
- `app/db.py` — 用户查询 / 订单删除（演示 SQL 拼接）
- `app/auth.py` — 登录与 JWT 签发（演示弱哈希、密码日志、JWT 密钥硬编码）
- `app/orders.py` — 订单导出 / 规则加载 / 回执读取（演示命令注入、YAML 反序列化、路径遍历）
- `app/utils.py` — 会话工具（演示 pickle 反序列化）
- `app/routes.py` — 小型 Flask 路由，把上述逻辑串起来
- `static/profile.js` — 前端个人页脚本（演示 innerHTML XSS）

## ACR 审查演示

1. 打开 Pull Request（`feature/security-demo` → `main`）。
2. ACR 读取 PR diff，按项目模板与统一评分协议（五维 40/30/20/5/5）输出结论、评分与问题清单。
3. ACR 将 **summary 评论** 与 **行内评论** 回写到 PR；问题进入问题台账，可确认/修复/复核/关闭。
4. 在 ACR 的「数据洞察」查看质量趋势与 Token 用量。

## 本地运行（仅演示）

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python app/routes.py
```

不要在生产环境部署本仓库。
