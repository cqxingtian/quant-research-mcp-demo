# quant-research-mcp-demo
> Demo Repository｜Standardized Quantitative Research MCP Workflow Skeleton
> ⚠️ IMPORTANT DISCLAIMER: This project is only a demo for research workflow assistance.
> It does NOT provide trading strategies, buy/sell signals, market forecasts, or profit guarantees. It is NOT investment advice. All trading decisions and risks are borne solely by the user.
> Deployment model: Local deployment. Users manage their own LLM API keys and market data.
> Mirror for mainland China (use this if GitHub is unreachable): https://gitee.com/cqxintian/quant-research-mcp-demo

## Introduction
Many quantitative researchers face these common pain points:
- Experiments are scattered, with no unified log. After some time, the original hypothesis and test conditions become unclear.
- Metric definitions change arbitrarily, making backtest results hard to compare across runs.
- Strategies, parameters, datasets and conclusions are stored separately, making it difficult to build a library of failed experiments.
- There is no standardized review workflow, increasing handover cost for small research teams.

This repository publishes a lightweight demo skeleton of a quantitative research MCP pipeline.
It connects the full research path: data cleaning → strategy profiling → backtest metric aggregation → experiment logging → risk warning → report drafting.

This is a deliberately trimmed public demo. The full commercial licensed package is distributed separately.

## Contents of Demo Version
```
demo/
├── mcp-demo-server/          # Minimal working MCP server skeleton
│   ├── server.py
│   └── requirements.txt
├── templates-sample/
│   ├── strategy-profile.md   # Simplified strategy profile template
│   ├── research-log.md      # Simple experiment log sample
│   └── metric-intro.md      # Excerpt of metric specification
├── docs/
│   ├── quick-start.md       # Quick deployment guide
│   └── demo-flow.md         # Walkthrough of the demo workflow
└── demo-case/               # Fictional research example for education only, NOT for live trading
```

### Available Nodes in Demo
1. Basic strategy profile reading
2. Basic metric calculation for a single backtest result (equity, max drawdown, win rate only)
3. Simple experiment log writing
4. Basic workflow report export

### Limitations of Demo Version
- **Single case only**: one strategy profile and one backtest result at a time. A second experiment requires manually clearing the data directory and restarting the server. No bulk import, no bulk data cleaning scripts, no batch parameter comparison.
- **Only three metrics**: equity, max drawdown, win rate. No Calmar ratio, profit factor, Sharpe, and no full metric set.
- **No cross-validation module**: no cross-dataset comparison, no train/test split divergence alerts, no overfitting suspicion warnings.
- No full troubleshooting guide or advanced configuration documentation.

> Simple test: if you need to run many parameter sets at once, need the full metric set, or need a systematic failed-experiment library, the demo is not enough — please use the full package.

## Full Commercial Package (Paid License)
The full package will NOT be pushed to this public repository.
Deliverables:
1. Complete MCP research pipeline with all nodes
   - Bulk market data cleaning, time alignment and outlier marking
   - Full structured strategy archiving (hypothesis, parameters, symbols, timeframes, preconditions)
   - Unified full metric aggregation: equity curve, max drawdown, Calmar ratio, win rate, profit factor, Sharpe, etc.
   - Cross-dataset validation and overfitting risk alerts
   - Standardized research log + failed-experiment library management
   - Auto-draft standardized research reports
2. Official templates and complete metric specification documents (including boundaries and common misuse per metric)
3. Full installation guide, troubleshooting docs and advanced usage instructions
4. Rich demonstration research cases
5. Subscription benefits: workflow update packages, template upgrades, text support for workflow-related questions

> License types: Individual license. Contact separately for team multi-machine licensing.

## Target Users
Suitable for independent quantitative researchers and small research teams who:
- Design, write and verify strategies by themselves and need traceable research procedures
- Want consistent metric definitions and experiment records to avoid repeated mistakes
- Wish to connect this research workflow into their AI assistant via MCP

Not suitable for:
- Users seeking ready profitable strategies or automatic trading signals
- Users expecting guaranteed live-trading performance from backtests
- Users requiring fully automatic compliance auditing or live-risk hosting

## Prerequisites
- Local environment: Windows / Mac / Linux / NAS
- Python 3.9+ (the demo server has no third-party dependencies)
- User provides their own valid LLM API key. This MCP does not store or host your keys.
- User prepares market data source independently. No market data service is included.

## Quick Start
1. Clone this repository
2. Go to `demo/mcp-demo-server/` and run `python server.py`
3. Add this local stdio server inside your MCP-capable AI client
4. Load the sample profile in `templates-sample` and run the demo flow

## Get the Full Version
If you want the complete research pipeline, contact me by email for licensing, onboarding support and annual update subscription:

**cqxingtian@gmail.com**

Please briefly describe: your use case (individual research / small team), the pain points in your current research workflow, and whether you need the self-service package or deployment assistance.

## Risk Statement
1. This is only a workflow orchestration tool. LLM outputs and backtesting have inherent limitations; it cannot catch all risks.
2. Market data quality, strategy logic and trading judgements are the sole responsibility of the user.
3. No investment guidance is provided. Any profit or loss resulting from self-directed trading is unrelated to this tool and its author.

## Contributing
This is a solo project and collaboration is welcome: point out workflow design
flaws, share metric pitfalls you have hit, contribute anonymized research cases,
fix bugs, improve docs, translate, or propose new ideas.

- Open an Issue first, then a PR that references it
- By submitting a PR you grant the maintainer the right to use your contribution
  in this project and in commercial versions (you keep your copyright)
- Merged contributors get a free individual license of the full package

See [CONTRIBUTING.md](CONTRIBUTING.md). Note: requests for profitable strategies
or buy/sell signals are out of scope and will be declined.

## License
The demo code is licensed under the **PolyForm Noncommercial License 1.0.0**.
Chinese summary: [LICENSE-zh.md](LICENSE-zh.md).

- ✅ Permitted: personal study, research, experiment, teaching; charitable,
  educational, public research, public safety/health, environmental and
  government organizations; modification and redistribution with the license and
  copyright notice kept intact
- ❌ Not permitted: **any commercial use**, including internal production use in
  a company, client delivery, bundling into a sold product, running as a paid or
  commercial SaaS, or commercial redistribution; relicensing under a more
  permissive license is also prohibited
- 💼 Commercial use requires a separate written license:
  **cqxingtian@gmail.com**, see [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md)

The full commercial package is under a separate proprietary license. Resale and
redistribution are prohibited.
