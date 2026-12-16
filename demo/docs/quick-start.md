# 快速部署指南（演示版）

## 前置条件
- Python 3.9 及以上（服务端只用标准库，不需要 pip install）
- 支持 MCP 的客户端（能添加本地 stdio 服务）
- 自己准备大模型 API Key 与行情数据：本演示不自带模型、不自带行情

## 步骤
1. 进入服务目录
```
cd demo/mcp-demo-server
```

2. 启动服务
```
python server.py
```
（Windows 可用 `py server.py`；NAS 上需要先确认 python3 可用）

3. 在 MCP 客户端里添加本地 stdio 服务，命令形如：
```
command: python
args: ["<绝对路径>/demo/mcp-demo-server/server.py"]
```

4. 验证连通
   - 客户端应该能看到 5 个工具：`profile_read`、`metrics_compute`、`log_write`、`report_export`、`reset_demo_case`

5. 跑一遍演示流程
   - 先 `profile_read` 读 `../templates-sample/strategy-profile.md`
   - 再 `metrics_compute` 传一组示范交易
   - 再 `log_write` 写一条台账
   - 最后 `report_export` 出报告草稿

## 演示版限制（必读）
- **单实验锁**：`metrics_compute` 成功一次之后，第二次会直接返回限制提示。
  想继续必须先调 `reset_demo_case`，然后重启服务。这一条是为了演示完整版的批量能力差异。
- **指标只有三项**：期末净值、最大回撤、胜率。
- **无交叉校验**：不做训练/检验集差异提示，不做多样本比对。
- 数据落盘在 `demo/mcp-demo-server/demo_data/`，全部留在你本机，不上传。

## 排错
- 客户端连不上：确认 server.py 绝对路径正确，且手动 `python server.py` 不报错
- 工具调用无响应：客户端一般要求服务启动后先发 initialize，检查客户端版本是否支持 MCP
- 中文乱码：确认终端与客户端使用 UTF-8

> 完整版提供详细排错手册、进阶配置、批量实验与全套指标。
> 咨询：cqxingtian@gmail.com
