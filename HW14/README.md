# HW14 - Lean 證明費式數列

## 怎麼做
- 實作檔：`Fib.lean`，定義 `fib : Nat -> Nat`（`0,1,n+2 = fib(n+1)+fib(n)`）。
- 證明：`fib_two`、`fib_add_two`（定義展開）、`fib_pos`（`n>0 -> fib n > 0`，遞迴/案例分析）。
- 執行檢查：`lean HW14/Fib.lean`（需 Lean 4/elan 環境）；可用 `#eval fib 10` 驗證。
- AI 使用：有使用 AI 協助撰寫 Lean 範例與說明，實際通過以本機 toolchain 為準。
