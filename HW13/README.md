# HW13 - 用 AI 和 minilib 學 Lean 數學證明

## 題目
用 AI 與 minilib 把 Lean 跑起來，寫出並完成基本數學/邏輯證明。

## 步驟
1. 安裝 Lean 4（elan），`git clone https://github.com/ccc-lean/lean-minilib/`，於專案內 `lake build` 確認可編譯。
2. 閱讀 minilib 的 Logic 章節：命題即型別、證明即構造該型別的項。
3. 在 `logic_demo.lean` 撰寫三個基礎證明：
   - `and_swap`：`P ∧ Q -> Q ∧ P`，拆開 `And` 再 `constructor`
   - `or_swap`：`P ∨ Q -> Q ∨ P`，對 `Or` 做 `cases` 各自接回
   - `imp_trans`：蘊涵傳遞，以 `intro` 與 `apply` 組合
4. 執行檢查：`lean HW13/logic_demo.lean`，或放入 minilib 專案後 `lake build`。

本說明與 Lean 範例由 opencode 撰寫。
