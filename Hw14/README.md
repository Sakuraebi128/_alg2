# 用 Lean 4 實作 Lambda Calculus 專案

這次專案我選了之前做過的 Lambda Calculus 來用 Lean 4 重寫一次。選這個主題是因為 Lean 底層本來就是 λ 演算，而且不用裝 Mathlib，只用 core Lean 就能跑。

## 這個專案做了什麼

以前用 Python 寫直譯器，只能丟幾組測資進去看看輸出對不對。這次改用 Lean 4，重點是把語法跟歸約規則寫成嚴格的數學定義，再直接用定理證明某些表達式化簡之後一定會對。

整個專案分成這幾個部分：

* 用 `inductive` 定義 Lambda 的語法樹，包含變數、抽象跟應用
* 實作變數位移跟替代，這裡用 de Bruijn index 處理，省掉變數撞名的麻煩
* 定義單步跟多步的 β-歸約關係
* 證明恆等函數 I 作用在任何東西上面都會化簡回自己，並驗證 I 作用在 I 上的結果

## Lean 4 核心程式碼

整份檔案可以直接貼到 live.lean-lang.org 試跑：

```lean
namespace LambdaProject

inductive Term where
  | var : Nat → Term
  | lam : Term → Term
  | app : Term → Term → Term
  deriving Repr, DecidableEq

def shift (d : Int) (c : Nat) : Term → Term
  | .var k =>
    if k < c then .var k
    else .var (Int.toNat (k + d))
  | .lam t => .lam (shift d (c + 1) t)
  | .app t1 t2 => .app (shift d c t1) (shift d c t2)

def subst (j : Nat) (s : Term) : Term → Term
  | .var k =>
    if k == j then s else .var k
  | .lam t => .lam (subst (j + 1) (shift 1 0 s) t)
  | .app t1 t2 => .app (subst j s t1) (subst j s t2)

def betaSubst (s t : Term) : Term :=
  shift (-1) 0 (subst 0 (shift 1 0 s) t)

inductive Step : Term → Term → Prop where
  | beta (body arg : Term) :
      Step (.app (.lam body) arg) (betaSubst arg body)
  | appL {t1 t1' t2 : Term} :
      Step t1 t1' → Step (.app t1 t2) (.app t1' t2)
  | appR {t1 t2 t2' : Term} :
      Step t2 t2' → Step (.app t1 t2) (.app t1 t2')
  | lamBody {t t' : Term} :
      Step t t' → Step (.lam t) (.lam t')

inductive Steps : Term → Term → Prop where
  | refl (t : Term) : Steps t t
  | step {t1 t2 t3 : Term} : Step t1 t2 → Steps t2 t3 → Steps t1 t3

def idTerm : Term := .lam (.var 0)

theorem id_reduces (t : Term) : Step (.app idTerm t) (betaSubst t (.var 0)) := by
  exact Step.beta (.var 0) t

theorem id_app_id : Steps (.app idTerm idTerm) idTerm := by
  apply Steps.step (Step.beta (.var 0) idTerm)
  simp [betaSubst, subst, shift, idTerm]
  exact Steps.refl idTerm

def cTrue  : Term := .lam (.lam (.var 1))
def cFalse : Term := .lam (.lam (.var 0))

end LambdaProject
```

## 小結

把之前寫過的 Python 版本換成 Lean 4 之後，最大的差別就是「測試」變成「證明」。寫起來確實比較花時間，尤其是替代跟歸約規則要定義得很精準，型別只要差一點就編譯不過。不過編譯亮綠燈的時候真的很有成就感，之後也可以再繼續補上 Church 布林值跟數字的證明。
