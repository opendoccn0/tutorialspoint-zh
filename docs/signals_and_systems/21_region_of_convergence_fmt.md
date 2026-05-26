# 收敛区域 (ROC)

* * *

拉普拉斯变换收敛的 σ 的范围变化称为收敛区域。

## 拉普拉斯变换的ROC性质

*   ROC 包含 s 平面中平行于 jω 轴的带状线。

    ![带状线](img/ac9ddc00def7ec8d4066deab7cbeda43.png)
*   如果 `x(t)` 是绝对积分且具有有限持续时间，则 ROC 是整个 s 平面。
*   如果 `x(t)` 是右侧序列，则 `ROC : Re{s} > σ [o]`。
*   如果 `x(t)` 是左侧序列，则 `ROC : Re{s} < σ [o]`。
*   如果 `x(t)` 是两侧序列，则 ROC 是两个区域的组合。

ROC 可以通过使用下面给出的示例来解释：

### 示例 1：求 `$x(t) = e-^{at}u(t)$` 的拉普拉斯变换和 ROC

`$LT[x(t)] = LT[e-^{at}u(t)] = {1 \over S+a}$`

`$ Re{} \gt -a $`

`$ ROC:Re{s} \gt >-a$`

![带状线](img/877d1220e3cbebdacdd8992788e06885.png)

### 示例 2：求 `$x(t) = e^{at}u(-t)$` 的拉普拉斯变换和 ROC

`$ LT[x(t)] = LT[e^{at}u(t)] = {1 \over Sa} $`

`$ Re{s} < a $`

`$ ROC: Re{s} < a $`

![带状线](img/062c23fb74b15bb731c8e246fd1c2641.png)

### 示例 3：求 `$x(t) = e^{-at}u(t)+e^{at}u(-t)$` 的拉普拉斯变换和 ROC

`$LT[x(t)] = LT[e^{-at}u(t)+e^{at}u(-t)] = {1 \over S+a} + {1 \over Sa}$`

对于 `${1 \over S+a} Re\{s\} \gt -a $`

对于 `${1 \over Sa} Re\{s\} \lt a $`

![带状线](img/a691df05518155f6cec3d04b8b34c0e0.png)

参考上图，组合区域是从-a到a。因此，

`$ ROC: -a < Re{s} < a $`

## 因果关系和稳定性

*   对于因果系统，其传递函数的所有极点必须位于 s 平面的右半部分。

    ![休闲系统](img/a737fdb1c63d18c14edea9abb883adcf.png)
*   当系统传递函数的所有极点都位于 s 平面的左半部分时，系统被认为是稳定的。

    ![系统稳定](img/224661cc4b7896fdf133e11bc4bbba3a.png)
*   当系统的传递函数的至少一个极点移动到 s 平面的右半部分时，系统被认为是不稳定的。

    ![系统不稳定](img/a1b94b4609758d66199218fc853bbddb.png)
*   当系统的传递函数的至少一个极点位于 s 平面的 jω 轴上时，系统被认为是边际稳定的。

    ![边际稳定系统](img/424a69d32f425276d7deaba7f6bca29c.png)

## 基本功能ROC

| f(t) | F(s) | 鹏 |
| :--- | :--- | :--- |
| `$u(t)$` | `$${1\超过 s}$$` | `ROC：Re{s} > 0` |
| `$ t\, u(t) $` | `$${1\超过 s^2} $$` | `ROC：Re{s} > 0` |
| `$ t^n\, u(t) $` | `$$ {n！\over s^{n+1}} $$` | `ROC：Re{s} > 0` |
| `$ e^{at}\, u(t) $` | `$$ {1\over sa} $$` | `ROC：Re{s} > a` |
| `$ e^{-at}\, u(t) $` | `$$ {1\over s+a} $$` | `ROC:Re{s} > -a` |
| `$ e^{at}\, u(t) $` | `$$ - {1\over sa} $$` | `ROC:Re{s} < a` |
| `$ e^{-at}\, u(-t) $` | `$$ - {1\over s+a} $$` | `ROC:Re{s} < -a` |
| `$ t\, e^{at}\, u(t) $` | `$$ {1 \over (sa)^2} $$` | `ROC：Re{s} > a` |
| `$ t^{n} e^{at}\, u(t) $` | `$$ {n！\over (sa)^{n+1}} $$` | `ROC：Re{s} > a` |
| `$ t\, e^{-at}\, u(t) $` | `$$ {1 \over (s+a)^2} $$` | `ROC:Re{s} > -a` |
| `$ t^n\, e^{-at}\, u(t) $` | `$${n！\over (s+a)^{n+1}} $$` | `ROC:Re{s} > -a` |
| `$ t\, e^{at}\, u(-t) $` | `$$ - {1 \over (sa)^2} $$` | `ROC:Re{s} < a` |
| `$ t^n\, e^{at}\, u(-t) $` | `$$ - {n！\over (sa)^{n+1}} $$` | `ROC:Re{s} < a` |
| `$ t\, e^{-at}\,u(-t) $` | `$$ - {1 \over (s+a)^2} $$` | `ROC:Re{s} < -a` |
| `$ t^n\, e^{-at}\, u(-t) $` | `$$ - {n！\over (s+a)^{n+1}} $$` | `ROC:Re{s} < -a` |
| `$ e^{-at} \cos \, bt $` | `$$ {s+a \over (s+a)^2 + b^2 } $$` |  |
| `$ e^{-at} \sin\, bt $` | `$$ {b \over (s+a)^2 + b^2 } $$` |  |