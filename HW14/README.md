# HW14 - 用 Lean 證明費式數列

這週要用 Lean 做一個專案，我選了最熟悉的費式數列來下手，檔案是 `Fib.lean`。

先把 `fib : Nat -> Nat` 用遞迴定義出來：`fib 0 = 0`、`fib 1 = 1`、`fib (n+2) = fib (n+1) + fib n`。定義寫完，前面幾個基本等式（`fib_zero`、`fib_one`、`fib_two`、`fib_add_two`）其實靠 `rfl` 或 `simp [fib]` 就自然成立，這也讓我感受到 Lean 裡「定義本身就是定理」的感覺。

比較需要動腦的是 `fib_pos`：要證 `n > 0` 時 `fib n > 0`。我是用歸納/案例分析去拆 `n`：0 的情形被前提排除、1 直接化簡、後面 `n+2` 就先用歸納假設知道 `fib (n+1) > 0`，再加權到 `fib (n+2)`。跑 `lean HW14/Fib.lean`（需裝好 Lean 4 / elan），再用 `#eval fib 10` 確認數值對得上 55。

老實說這份證明還算入門，沒做到 issue 裡建議的 Lambda Calculus 或 Hilbert 幾何，但至少把「定義 → 命題 → 歸納證明」整套流程自己走過一次。Lean 範例和說明有用 opencode 幫忙，實際能不能編譯通過還是以本機的 toolchain 為準。
