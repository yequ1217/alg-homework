# HW14 - 用 Lean 證明費式數列

## 題目
以 Lean 做一個專案，本週選擇費式數列，定義並證明其基本性質（檔案 `Fib.lean`）。

## 步驟
1. 遞迴定義 `fib : Nat -> Nat`：`fib 0 = 0`、`fib 1 = 1`、`fib (n+2) = fib (n+1) + fib n`。
2. 基本等式 `fib_zero`、`fib_one`、`fib_two`、`fib_add_two` 以 `rfl` 或 `simp [fib]` 得證。
3. `fib_pos`（`n > 0 -> fib n > 0`）以歸納/案例分析：排除 `n=0`、化簡 `n=1`、對 `n+2` 用歸納假設 `fib (n+1) > 0` 推得。
4. 執行檢查：`lean HW14/Fib.lean`（需 Lean 4 / elan），並以 `#eval fib 10` 驗證結果為 55。

本說明與 Lean 範例由 opencode 撰寫。
