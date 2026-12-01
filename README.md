# linux-mcp

通过官方 MCP Python SDK 提供只读项目发现和 GitHub Actions 运行查询。

使用 Python 3.12，按 test.sh 创建虚拟环境并安装带哈希的 requirements.txt。在 MCP 客户端配置 stdio command 为环境中的 Python，args 为 server.py 绝对路径。projects 按关键词筛选，recent_runs 返回真实状态、结论、提交和原始链接。仅接受平台目录中的仓库名，可匿名使用 GitHub 公共 API。

## 验证

使用 Ubuntu 24.04。运行 `./test.sh` 执行与 PR 相同的验收。查看 Actions 工件 evidence 获取本次日志、摘要或原始测量结果。

项目原创脚本采用 MIT 许可证。外部软件及被处理的文件保留其上游许可证。

platform_run_evidence 根据仓库与 run_id 返回每个作业、失败步骤、实际提交、重试序号和当前工件摘要、过期时间。每次最多 100 个作业和 100 个工件，返回总数以识别截断。smoke.py 通过真实 MCP 连接核对历史失败运行的失败步骤。

共享出口可能耗尽 GitHub 匿名 API 配额。可通过客户端环境传入仅有读取权限的 LKB_GITHUB_TOKEN。CI 使用该次运行的短期只读令牌。
