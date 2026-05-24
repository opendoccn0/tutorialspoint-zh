# 分布式 DBMS - 快速指南

例如，让我们考虑以下学生数据库 -

| **学生** |
| **卷号** | **姓名** | **课程** | **学期** | **性别** |
| 2 | 阿米特·普拉萨德 | BCA | 1 | 男性 |
| 4 | 瓦尔莎·蒂瓦里 | BCA | 1 | 女性 |
| 5 | 阿西夫·阿里 | MCA | 2 | 男性 |
| 6 | 乔·华莱士 | MCA | 1 | 男性 |
| 8 | 希瓦尼·艾扬格 | BCA | 1 | 女性 |

如果我们想显示所有学生的姓名和课程，我们将使用以下关系代数表达式 -

<nobr aria-hidden="true">π氮我, C _ _我们的_ _ _（S时间U德_氮时间）</nobr><msub><mi>π</mi><mrow class="MJX-TeXAtom-ORD"><mi>N</mi><mi>a</mi><mi>m</mi><mi>e</mi><mo>,</mo><mi>C</mi><mi>o</mi><mi>u</mi><mi>r</mi><mi>s</mi><mi>e</mi></mrow></msub><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">(</mo><mi>S</mi><mi>T</mi><mi>U</mi><mi>D</mi><mi>E</mi><mi>N</mi><mi>T</mi><mo stretchy="false">)</mo></mrow>

### 选择

选择操作显示满足特定条件的表的元组子集。这给出了表的水平分区。

**关系代数语法**

<nobr aria-hidden="true">σ< C上_ _它> _ _ _ _ _( < T能够N _ _ _我的>） _</nobr><msub><mi>σ</mi><mrow class="MJX-TeXAtom-ORD"><mo><</mo><mrow class="MJX-TeXAtom-ORD"><mi>C</mi><mi>o</mi><mi>n</mi><mi>d</mi><mi>i</mi><mi>t</mi><mi>i</mi><mi>o</mi><mi>n</mi><mi>s</mi></mrow><mo>></mo></mrow></msub><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">(</mo><mo><</mo><mrow class="MJX-TeXAtom-ORD"><mi>T</mi><mi>a</mi><mi>b</mi><mi>l</mi><mi>e</mi><mi>N</mi><mi>a</mi><mi>m</mi><mi>e</mi></mrow><mo>></mo><mo stretchy="false">)</mo></mrow>

例如，在学生表中，如果我们想显示所有选择 MCA 课程的学生的详细信息，我们将使用以下关系代数表达式 -

<nobr aria-hidden="true">σC我们的_ _ _=” BC _一个“（S时间U德_氮时间）</nobr><msub><mi>σ</mi><mrow class="MJX-TeXAtom-ORD"><mi>C</mi><mi>o</mi><mi>u</mi><mi>r</mi><mi>s</mi><mi>e</mi></mrow></msub><mo>=</mo><msup><mrow class="MJX-TeXAtom-ORD"><mstyle mathsize="0.85em"><mo>"</mo><mi>B</mi><mi>C</mi><mi>A</mi><mo>"</mo></mstyle></mrow><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">(</mo><mi>S</mi><mi>T</mi><mi>U</mi><mi>D</mi><mi>E</mi><mi>N</mi><mi>T</mi><mo stretchy="false">)</mo></mrow></msup>

### 投影和选择操作的组合

对于大多数查询，我们需要投影和选择操作的组合。有两种方法可以编写这些表达式 -

*   使用投影和选择操作的顺序。
*   使用重命名操作来生成中间结果。

例如，显示 BCA 课程所有女学生的姓名 -

*   使用投影和选择操作序列的关系代数表达式

<nobr aria-hidden="true">π [TutorialSpoint在线教程](/)</nobr>