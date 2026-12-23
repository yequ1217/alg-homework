# HW13 - 用 AI 和 minilib 學 Lean 數學證明

這週的目標其實不太一樣：不是要解很難的題目，而是把 Lean 和 minilib 跑起來、寫出東西並證明它，就算過關。

我的做法是先把環境架起來，裝 Lean 4（elan），再 `git clone https://github.com/ccc-lean/lean-minilib/`，進去 `lake build` 確認能編譯。接著翻了一下 minilib 的 Logic 章節，發現它最核心的觀念其實很漂亮：命題就是型別、證明就是構造那個型別的項（term），所以證明一隻 `P ∧ Q -> Q ∧ P` 就是在把打包好的東西拆開再裝回去。

示範檔 `logic_demo.lean` 我寫了三個最基礎的證明：
- `and_swap`：`P ∧ Q -> Q ∧ P`，拆開 `And` 再 `constructor` 調換順序
- `or_swap`：`P ∨ Q -> Q ∨ P`，對 `Or` 做 `cases`，左右兩邊各自接回去
- `imp_trans`：蘊涵的傳遞，一路 `intro` 再用 `apply` 接起來

要單檔檢查可以跑 `lean HW13/logic_demo.lean`，或放進 minilib 專案裡 `lake build`。

這次的 Lean 範例和學習路徑是用 opencode 輔助寫出來的，對我這種剛碰 Lean 的人來說，先從這幾個邏輯命題下手比較不會一開始就被語法卡住。
