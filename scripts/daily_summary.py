#!/usr/bin/env python3
"""Daily Trading Summary Generator — sends summary to Telegram via stdout."""
import json
import os
import subprocess
from datetime import datetime
from pathlib import Path

BASE_TRADE = Path.home() / "AI_Trading" / "binance_engine"
BASE_BIZ = Path.home() / "Business_Workspace"
SUMMARY_DIR = BASE_BIZ / "governance" / "daily_summaries"
SUMMARY_DIR.mkdir(parents=True, exist_ok=True)

DATE = datetime.now().strftime("%Y-%m-%d")
TIME = datetime.now().strftime("%H:%M:%S")

# --- Helpers ---
def read_json(path):
    try:
        return json.loads(Path(path).read_text())
    except Exception:
        return {}

def grep_env(key):
    env_path = BASE_TRADE / "config" / ".env"
    if not env_path.exists():
        return "unknown"
    for line in env_path.read_text().splitlines():
        if line.startswith(f"{key}="):
            return line.split("=", 1)[1].strip()
    return "unknown"

def get_pid():
    try:
        r = subprocess.run(["pgrep", "-f", "app/engine.py"], capture_output=True, text=True)
        return r.stdout.strip() or "NOT RUNNING"
    except:
        return "unknown"

# --- Data ---
state = read_json(BASE_TRADE / "logs" / "state.json")
control = read_json(BASE_TRADE / "config" / "control.json")
perf = state.get("perf", {})
positions = state.get("positions_live", {})

eq_peak = state.get("equity_peak", 0)
eq_day = state.get("equity_day_start", 0)
dd = (1 - eq_day / eq_peak) * 100 if eq_peak > 0 else 0

# Open positions
open_pos = []
for sym, p in positions.items():
    if p.get("open"):
        open_pos.append(f"  • {sym}: qty={p.get('qty')}, SL={p.get('sl',0):.4f}, TP={p.get('tp',0):.4f}")

# Recent trades from trades.jsonl
trades_log = BASE_TRADE / "logs" / "trades.jsonl"
recent_trades = []
if trades_log.exists():
    lines = trades_log.read_text().strip().splitlines()
    for line in lines[-5:]:
        try:
            t = json.loads(line)
            recent_trades.append(f"  • {t.get('type','?')} {t.get('symbol','?')} PnL={t.get('pnl_usdt', t.get('net_pnl_usdt','?'))} USDT")
        except:
            pass

# Recent alerts from engine.log
engine_log = BASE_TRADE / "logs" / "engine.log"
recent_alerts = []
if engine_log.exists():
    lines = engine_log.read_text().strip().splitlines()
    for line in lines[-20:]:
        try:
            d = json.loads(line)
            if d.get("type") in ("error", "risk", "alert"):
                recent_alerts.append(f"  • {d.get('type')}: {d.get('msg', d.get('drawdown_pct', ''))}")
        except:
            pass

# --- Build Summary ---
summary = f"""📊 Daily Trading Summary
━━━━━━━━━━━━━━━━━━━━━━
📅 Date: {DATE}
🕐 Time: {TIME}

⚙️ System Status
• Mode: {grep_env('MODE')}
• Live Trading: {grep_env('LIVE_TRADING')}
• Armed: {grep_env('LIVE_TRADING_ARM')}
• Engine PID: {get_pid()}
• Manual Halt: {control.get('manual_halt', 'unknown')}

💰 Equity
• Peak: {eq_peak:.2f} USDT
• Day Start: {eq_day:.2f} USDT
• Drawdown: {dd:.2f}%
• Daily Blocked: {state.get('daily_blocked', False)}

📈 Trades Today
• Total: {perf.get('trades_today', 0)}
• Wins: {perf.get('wins_today', 0)}
• Losses: {perf.get('losses_today', 0)}
• Net PnL: {perf.get('net_pnl_usdt_today', 0.0):.2f} USDT
• Consecutive Losses: {perf.get('consecutive_losses', 0)}

📦 Open Positions
{chr(10).join(open_pos) if open_pos else '  • None'}

🔔 Recent Alerts
{chr(10).join(recent_alerts[-5:]) if recent_alerts else '  • None'}

📜 Recent Trades
{chr(10).join(recent_trades) if recent_trades else '  • None'}

⚙️ Config
• Order Size: {grep_env('ORDER_USDT')} USDT
• Max Concurrent: {grep_env('MAX_CONCURRENT')}
• Daily Stop: {grep_env('DAILY_STOP_PCT')}%
• Symbols: {grep_env('SYMBOLS')}
━━━━━━━━━━━━━━━━━━━━━━"""

# Save to file
summary_file = SUMMARY_DIR / f"summary_{DATE}.md"
summary_file.write_text(summary)

# Print to stdout (for Telegram delivery)
print(summary)
