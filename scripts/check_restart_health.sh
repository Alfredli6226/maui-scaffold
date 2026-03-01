#!/bin/bash
set -euo pipefail

BASE_BIZ="/Users/alfredli6226/Business_Workspace"
BASE_TRADE="/Users/alfredli6226/AI_Trading/binance_engine"

echo "========================================"
echo "  Atlas-Trader Restart Health Check"
echo "  $(date)"
echo "========================================"
echo ""

# 1) Engine process
PID=$(pgrep -f "app/engine.py" || true)
if [ -n "$PID" ]; then
  echo "✅ Engine running (PID: $PID)"
else
  echo "❌ Engine NOT running"
fi

# 2) Control file
if [ -f "$BASE_TRADE/config/control.json" ]; then
  HALT=$(python3 -c "import json; print(json.load(open('$BASE_TRADE/config/control.json')).get('manual_halt', 'unknown'))" 2>/dev/null || echo "parse error")
  if [ "$HALT" = "False" ]; then
    echo "✅ Engine unhalted (manual_halt: false)"
  else
    echo "⚠️  Engine halted (manual_halt: $HALT)"
  fi
else
  echo "⚠️  No control.json found"
fi

# 3) Mode check
MODE=$(grep '^MODE=' "$BASE_TRADE/config/.env" 2>/dev/null | cut -d= -f2 || echo "unknown")
LIVE=$(grep '^LIVE_TRADING=' "$BASE_TRADE/config/.env" 2>/dev/null | cut -d= -f2 || echo "unknown")
ARM=$(grep '^LIVE_TRADING_ARM=' "$BASE_TRADE/config/.env" 2>/dev/null | cut -d= -f2 || echo "unknown")
echo ""
echo "Mode: $MODE"
echo "Live Trading: $LIVE"
echo "Live Trading Arm: $ARM"

if [ "$MODE" = "paper" ] && [ "$LIVE" = "0" ] && [ "$ARM" = "NO" ]; then
  echo "✅ Safe paper mode confirmed"
else
  echo "⚠️  WARNING: Not in safe paper mode!"
fi

# 4) Open positions
echo ""
echo "--- Open Positions ---"
python3 -c "
import json
s = json.load(open('$BASE_TRADE/logs/state.json'))
pos = s.get('positions_live', {})
for sym, p in pos.items():
    if p.get('open'):
        print(f'  {sym}: qty={p.get(\"qty\",\"?\")} entry_type={p.get(\"entry_type\",\"?\")} SL={p.get(\"sl\",\"?\")} TP={p.get(\"tp\",\"?\")}')
if not any(p.get('open') for p in pos.values()):
    print('  No open positions')
" 2>/dev/null || echo "  Could not parse state.json"

# 5) Equity
echo ""
echo "--- Equity ---"
python3 -c "
import json
s = json.load(open('$BASE_TRADE/logs/state.json'))
print(f'  Peak: {s.get(\"equity_peak\",\"?\"):.2f} USDT')
print(f'  Day start: {s.get(\"equity_day_start\",\"?\"):.2f} USDT')
dd = 1 - (s.get('equity_day_start',0) / s.get('equity_peak',1)) if s.get('equity_peak',0) > 0 else 0
print(f'  Drawdown: {dd*100:.2f}%')
" 2>/dev/null || echo "  Could not parse equity"

# 6) Config paths
echo ""
echo "--- Config Paths ---"
[ -f "$BASE_BIZ/config/atlas_trader_runtime.json" ] && echo "✅ atlas_trader_runtime.json exists" || echo "❌ atlas_trader_runtime.json missing"
[ -f "$BASE_BIZ/config/atlas_trader.paper.env" ] && echo "✅ atlas_trader.paper.env exists" || echo "❌ atlas_trader.paper.env missing"
[ -d "$BASE_BIZ/logs/atlas-trader/paper-live" ] && echo "✅ paper-live logs dir exists" || echo "❌ paper-live logs dir missing"

echo ""
echo "========================================"
echo "  Health check complete"
echo "========================================"
