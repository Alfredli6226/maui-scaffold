# Decision Log (Template)
- timestamp:
- task_type:
- routed_to:
- models:
- prompts_digest:
- response_digest:
- outcome:
- risk_level:
| 2026-02-27 | dryrun-TRADING-1772125117 | Atlas-Trader | Atlas-Trader: detected bullish signal on BTC/USDT pair; Volume spike 15%; Risk-adjusted EV=0.04; Action=MOCK_BUY | Low |
| 2026-02-27 | dryrun-TRADING-1772125117 | DeepResearch | DeepResearch: Macro sentiment bullish (70%); Social volume high; whale wallet activity increased (+2%); Confidence=0.82 | Low |
| 2026-02-27 | dryrun-TRADING-1772125117 | PrismQwen | PrismQwen: Potential bear trap scenario identified; RSI overbought on 4h; Recommended hedge or tight stop-loss at -2%; Divergence=High | Medium |
| 2026-02-27 | dryrun-TRADING-1772125117 | Gatekeeper | Gatekeeper: Risk audit PASSED. Position size limited to 2% of equity per MAUI rule #4. Stop-loss mandated. | Low |
| 2026-02-27 | dryrun-TRADING-1772125117 | Blueprint | Blueprint: Execution plan finalized. Step 1: Limit Order at . Step 2: Set Trailing Stop. Step 3: Log PnL to Memory. | Low |
{"task_id":"paper-test-1772157640","ts":"2026-02-27T10:00:40","type":"paper_test","atlas":"mock_buy","deepresearch":"neutral_55pct","prism":"sideways_or_mild_bull","gatekeeper":"passed","blueprint":"paper_exec_plan"}
