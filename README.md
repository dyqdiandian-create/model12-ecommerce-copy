# E-commerce Copy & Selection Insight — Model 12 电商文案与选品洞察

商品标题、详情页卖点、直播稿、种草文、差评回复。铁律：只用给定参数，绝不编造规格、功效或销量。

> **基座说明（重要）**：设计基座为 **Mistral Small**；2026-12-15 试跑实际使用的是
> 天翼 Xing4.1-Preview 近似通道。本仓是提示词 + 工具原型，**不是训练好的模型权重**，
> 不冒充设计基座已跑通。

## 实测

2026-12-15 试跑 5/5：标题/详情/直播稿/种草/差评回复均小改可用，未见编造参数，达小改可用≥80%口径。
明细见 [docs/grading.md](docs/grading.md) 与 [docs/results12.json](docs/results12.json)（合成题目）。

## 用法

```bash
MODEL_API_BASE=https://<openai-compatible-endpoint>/v1 MODEL_NAME=<model> MODEL_API_KEY=<key> \
  python3 run.py "你的输入"
```

Key 只走环境变量，不进仓库。系统提示词见 [system_prompt.txt](system_prompt.txt)，可直接用于任何大模型对话。

## 目标客户 / 交付形态 / 变现路径

- 目标客户：中小电商卖家、直播运营、代运营团队
- 交付形态：提示词包 + 单文件工具 → API 服务 / 私有部署
- 变现路径：按量 API、代运营文案包、私有部署（模型通道成本自理）

## 作者与版权 / Authors & Copyright

**wdd** — 设计、试跑、实测与维护。

Copyright (c) 2026 wdd。本项目按 [MIT License](LICENSE) 授权；
再分发须保留版权与许可声明并署名原作者。基座模型权重归其权利人，本仓不含权重，见 [NOTICE](NOTICE)。
## v0.2 独立升级 (2026-12-15, wdd)
参考电商文案合规审核（只学方法），独立差异：卖点-参数证据表+`validate.py`绝对化/功效词拦截，只用给定参数可核查。
