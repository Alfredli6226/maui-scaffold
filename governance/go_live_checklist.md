# Atlas-Trader Go-Live Checklist

**Date:** $(date +%Y-%m-%d)

## Pre-Go-Live
- [x] Engine running in paper mode (MODE=paper)
- [x] Live trading disabled (LIVE_TRADING=0, ARM=NO)
- [x] Paper-live runtime config created (testnet endpoints)
- [x] Alert monitor re-enabled
- [x] Paper dry-run test passed (no real orders)
- [x] Decision logged in governance/decision_log.md
- [ ] Testnet API keys loaded securely (local vault)

## Before Switching to Live
- [ ] Review strategy performance from paper runs
- [ ] Confirm acceptable drawdown threshold
- [ ] Set conservative position sizing (start 0.5% equity)
- [ ] Rotate any previously exposed API keys
- [ ] Formal sign-off from owner
- [ ] Switch MODE=live, LIVE_TRADING=1, ARM=YES only after above

## Post-Go-Live Monitoring
- [ ] Watch first 3 trades closely
- [ ] Verify OCO orders placed correctly
- [ ] Check logs every 4h for first 24h
- [ ] Confirm daily stop-loss triggers if hit
- [ ] Review governance/decision_log.md daily

## Emergency Rollback
- Set manual_halt: true in control.json
- Switch .env back to MODE=paper, LIVE_TRADING=0
- Disable cron alert monitor if needed
