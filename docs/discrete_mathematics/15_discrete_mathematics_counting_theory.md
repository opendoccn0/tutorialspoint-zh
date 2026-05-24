# 离散数学-计数理论

* * *

在日常生活中，很多时候我们需要找出一系列事件所有可能结果的数量。例如，从50名男性和38名女性中选出一个由6名男性和4名女性组成的评审团，可以通过多少种方式选出？可以生成多少个不同的 10 个字母的 PAN 号码，使得前五个字母是大写字母，接下来的四个是数字，最后一个也是大写字母。为了解决这些问题，使用了计数的数学理论。**计数**主要包括基本计数规则、排列规则和组合规则。

## 和与积的规则

求和**法则**和**乘积法则**用于将困难的计数问题分解为简单的问题。

*   **总和规则**- 如果一系列任务<nobr aria-hidden="true">T1,T2,…,Tm</nobr><msub><mi>T</mi><mn>1</mn></msub><mo>,</mo><msub><mi>T</mi><mn>2</mn></msub><mo>,</mo><mo>…</mo><mo>,</mo><msub><mi>T</mi><mi>m</mi></msub>可以在<nobr aria-hidden="true">w1,w2,…wm</nobr><msub><mi>w</mi><mn>1</mn></msub><mo>,</mo><msub><mi>w</mi><mn>2</mn></msub><mo>,</mo><mo>…</mo><msub><mi>w</mi><mi>m</mi></msub>分别有多种方法（条件是不能同时执行任何任务），那么执行其中一项任务的方法数为<nobr aria-hidden="true">w1+w2+⋯+wm</nobr><msub><mi>w</mi><mn>1</mn></msub><mo>+</mo><msub><mi>w</mi><mn>2</mn></msub><mo>+</mo><mo>⋯</mo><mo>+</mo><msub><mi>w</mi><mi>m</mi></msub>。如果我们考虑两个不相交的任务 A 和 B（即<nobr aria-hidden="true">A∩B=∅</nobr><mi>A</mi><mo>∩</mo><mi>B</mi><mo>=</mo><mi mathvariant="normal">∅</mi>），那么数学上<nobr aria-hidden="true">|A∪B|=|A|+|B|</nobr><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mi>A</mi><mo>∪</mo><mi>B</mi><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mi>A</mi><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mo>+</mo><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mi>B</mi><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow>

*   **产品规则**- 如果一系列任务<nobr aria-hidden="true">T1,T2,…,Tm</nobr><msub><mi>T</mi><mn>1</mn></msub><mo>,</mo><msub><mi>T</mi><mn>2</mn></msub><mo>,</mo><mo>…</mo><mo>,</mo><msub><mi>T</mi><mi>m</mi></msub>可以在<nobr aria-hidden="true">w1,w2,…wm</nobr><msub><mi>w</mi><mn>1</mn></msub><mo>,</mo><msub><mi>w</mi><mn>2</mn></msub><mo>,</mo><mo>…</mo><msub><mi>w</mi><mi>m</mi></msub>且每个任务在前一个任务发生后才到达，则有<nobr aria-hidden="true">w1×w2×⋯×wm</nobr><msub><mi>w</mi><mn>1</mn></msub><mo>×</mo><msub><mi>w</mi><mn>2</mn></msub><mo>×</mo><mo>⋯</mo><mo>×</mo><msub><mi>w</mi><mi>m</mi></msub>执行任务的方法。从数学上讲，如果任务 B 在任务 A 之后到达，则<nobr aria-hidden="true">|A×B|=|A|×|B|</nobr><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mi>A</mi><mo>×</mo><mi>B</mi><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mi>A</mi><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mo>×</mo><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mi>B</mi><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow>

### 例子

**问题**- 一个男孩住在 X，想要去 Z 上学。从他的家 X，他必须先到达 Y，然后从 Y 到 Z。他可以乘坐 3 条公交车路线或 2 条火车路线从 X 到 Y。从那里，他可以选择 4 条巴士路线或 5 条火车路线到达 Z。从 X 到 Z 有多少种方式？

**解决方案**- 从X到Y，他可以进去<nobr aria-hidden="true">3+2=5</nobr><mn>3</mn><mo>+</mo><mn>2</mn><mo>=</mo><mn>5</mn>方式（总和规则）。此后，他可以从 Y 到 Z<nobr aria-hidden="true">4+5=9</nobr><mn>4</mn><mo>+</mo><mn>5</mn><mo>=</mo><mn>9</mn>方式（总和规则）。因此从X到Z他可以进去<nobr aria-hidden="true">5×9=45</nobr><mn>5</mn><mo>×</mo><mn>9</mn><mo>=</mo><mn>45</mn>方式（乘积规则）。

## 排列

排列是一些元素的排列，其中顺序很重要**。**换句话说，排列是元素的有序组合。

### 例子

*   从集合 S ={x, y, z} 中一次取两个，所有排列为 -

    <nobr aria-hidden="true">xy,yx,xz,zx,yz,zy</nobr><mi>x</mi><mi>y</mi><mo>,</mo><mi>y</mi><mi>x</mi><mo>,</mo><mi>x</mi><mi>z</mi><mo>,</mo><mi>z</mi><mi>x</mi><mo>,</mo><mi>y</mi><mi>z</mi><mo>,</mo><mi>z</mi><mi>y</mi>  。

*   我们必须从一组数字中形成三位数的排列<nobr aria-hidden="true">S={1,2,3}</nobr><mi>S</mi><mo>=</mo><mo fence="false" stretchy="false">{</mo><mn>1</mn><mo>,</mo><mn>2</mn><mo>,</mo><mn>3</mn><mo fence="false" stretchy="false">}</mo>。当我们排列数字时，就会形成不同的三位数。排列将为 = 123, 132, 213, 231, 312, 321

### 排列数

一次采用“r”的“n”个不同事物的排列数表示为<nobr aria-hidden="true">nPr</nobr><msub><mi>n</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>P</mi><mrow class="MJX-TeXAtom-ORD"><mi>r</mi></mrow></msub></mrow></msub>

<nobr aria-hidden="true">nPr=n!(n−r)!</nobr><msub><mi>n</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>P</mi><mrow class="MJX-TeXAtom-ORD"><mi>r</mi></mrow></msub></mrow></msub><mo>=</mo><mfrac><mrow><mi>n</mi><mo>!</mo></mrow><mrow><mo stretchy="false">(</mo><mi>n</mi><mo>−</mo><mi>r</mi><mo stretchy="false">)</mo><mo>!</mo></mrow></mfrac>

在哪里<nobr aria-hidden="true">n!=1.2.3.…(n−1).n</nobr><mi>n</mi><mo>!</mo><mo>=</mo><mn>1.2.3.</mn><mo>…</mo><mo stretchy="false">(</mo><mi>n</mi><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo><mo>.</mo><mi>n</mi>

**证明**- 设“n”个不同的元素。

有n种方法可以填满第一个位置。填充第一个位置后，剩下 (n-1) 个元素。因此，有 (n-1) 种方法来填补第二位。填充第一个和第二个位置后，还剩下（n-2）个元素。因此，有(n-2)种方法来填补第三位。我们现在可以将填充第 r 个位置的方法数量概括为 [n – (r–1)] = n–r+1

所以，总数。从第一个位置到第r个位置的填充方法 -

<nobr aria-hidden="true">nPr=n(n−1)(n−2).....(n−r+1)</nobr><msub><mi>n</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>P</mi><mrow class="MJX-TeXAtom-ORD"><mi>r</mi></mrow></msub></mrow></msub><mo>=</mo><mi>n</mi><mo stretchy="false">(</mo><mi>n</mi><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo><mo stretchy="false">(</mo><mi>n</mi><mo>−</mo><mn>2</mn><mo stretchy="false">)</mo><mo>.</mo><mo>.</mo><mo>.</mo><mo>.</mo><mo>.</mo><mo stretchy="false">(</mo><mi>n</mi><mo>−</mo><mi>r</mi><mo>+</mo><mn>1</mn><mo stretchy="false">)</mo>

[TutorialSpoint在线教程](/)