# 六西格码 - 缺陷指标

* * *

在继续之前，让我们定义两个术语：

*   六西格码缺陷被定义为任何超出客户规格的缺陷。

*   六西格码机会是缺陷机会的总数。

本章提供了通常用于衡量与六西格码缺陷相关的不同指标的列表公式。

## 每单位缺陷数 - DPU

```
         Total Number of Defects
DPU =    ------------------------
         Total number of Product Units

```

可以使用泊松分布来预测具有给定 DPU 率的样本中出现“r”个缺陷的概率。

## 机会总数 - TO

```
TO = Total number of Product Units x Opportunities

```

## 每个机会的缺陷 - DPO

```
         Total Number of Defects
DPO =    ------------------------
         Total Opportunity

```

## 每百万次机会中的缺陷数 - DPMO

```
DPMO =   DPO x 1,000,000

```

[然后，可以使用六西格码测量阶段](https://www.tutorialspoint.com/six_sigma/six_sigma_measure_phase.htm)中给出的良率到西格玛转换表，将每百万机会的缺陷数或 DPMO 转换为西格玛值。

根据换算表 -

```
6 Sigma = 3.4 DPMO

```

## 如何找到您的西格玛水平

*   明确定义客户的明确要求。
*   计算出现的缺陷数量。
*   确定无缺陷物品的良率。
*   使用换算表确定 DPMO 和 Sigma 水平。

## 简化西格玛换算表

| 如果你的产量是 | 您的 DPMO 是 | 你的西格玛是 |
| 30.9% | 690,000 | 1.0 |
| 62.9% | 308,000 | 2.0 |
| 93.3 | 66,800 | 3.0 |
| 99.4 | 6,210 | 4.0 |
| 99.98 | 320 | 5.0 |
| 99.9997 | 3.4 | 6.0 |