# Wyckoff Signal Mapping Table

## How to Use

For each candle, evaluate the combination of: range (WRB/NR), direction (bullish/bearish), volume (expansion/contraction/extreme), and structural position. Map to the Wyckoff signal using the table below.

## Bullish Signals (Bottom / Accumulation / Uptrend)

| Range | Direction | Volume | Position | Signal | Code |
|-------|-----------|--------|----------|--------|------|
| WRB | bearish, large body | extreme high | end of long downtrend | SC (Selling Climax) | SC |
| WRB | bullish, long lower shadow | high | right after SC | SPRING / Initial Support | SPRING |
| WRB | bullish | moderate | right after SC | AR (Automatic Rally) | AR |
| WRB | bearish | contraction vs SC day | retest of SC low area | ST (Secondary Test) | ST |
| NR | bearish, small body | extreme contraction | near prior low, after ST | NS (No Supply) | NS |
| WRB | bullish, gap up | expansion (>1.5x avg) | breaking prior resistance | SOS (Sign of Strength) | SOS |
| WRB | bullish, gapping | expansion | breaking accumulation range top | JOC (Jump Across Creek) | JOC |
| NR | bearish/pullback | contraction | right after SOS/JOC | ST (Secondary Test) | ST |
| WRB | bullish, long lower shadow | moderate | at prior support | SPRING support hold | SPRING |

## Bearish Signals (Top / Distribution / Downtrend)

| Range | Direction | Volume | Position | Signal | Code |
|-------|-----------|--------|----------|--------|------|
| WRB | bullish+long upper shadow | extreme high | end of long uptrend | BC (Buying Climax) | BC |
| WRB | bearish | extreme high | right after BC | SOW (Sign of Weakness) | SOW |
| NR | any, long upper shadow | high | near prior high | UT (Upthrust) | UT |
| WRB | bearish, large body | high | at key support break | BOI (Break of Ice) / SOW | SOW |
| WRB | bullish, long upper shadow | high | attempt to break prior high | UTAD (Upthrust After Distribution) | UTAD |
| NR | any, small body | high, sustained | near top after long rally | SQUAT (Compression) | SQUAT |
| WRB | bullish | moderate or lower | bounce after SOW, fails to break resistance | LPSY (Last Point of Supply) | LPSY |
| WRB | bearish | high, resuming | after LPSY bounce fails | Markdown acceleration | Markdown |

## Neutral / Context-Dependent

| Range | Direction | Volume | Position | Signal | Code |
|-------|-----------|--------|----------|--------|------|
| NR | small body, either | low | any | Dead point / pause | 整理/休整 |
| NR | long upper shadow | contraction | accumulation range | Test of resistance (not UT) | 试盘 |
| NR | long lower shadow | contraction | accumulation range | Test of support (not SPRING) | 试盘 |
| WRB | bullish, long upper shadow | moderate | accumulation, not extreme | Normal test of overhead | 试盘 |

## Volume Classification

Volume is judged relative to the 10-day moving average and the immediate prior 2-3 candles:

| Volume Level | Threshold | Tag |
|--------------|-----------|-----|
| 天量 (extreme) | >2x 10-day MA, or global max in period | vol-hi + bold |
| 放量 (expansion) | 1.3x-2x 10-day MA | vol-hi |
| 正常 (normal) | 0.7x-1.3x 10-day MA | normal |
| 缩量 (contraction) | 0.5x-0.7x 10-day MA | vol-lo |
| 极致缩量 (extreme contraction) | <0.5x 10-day MA | vol-lo + bold |

## Signal Priority

When multiple signals could apply to a candle, use this priority order:
1. SC, BC, SOW (phase-defining, always dominant)
2. SOS, JOC, UTAD (trend-establishing)
3. UT, SPRING, NS (confirmation signals)
4. AR, ST, LPSY (secondary signals)
5. NR/休整 (neutral/rest)
