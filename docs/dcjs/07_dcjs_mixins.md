# DC.js - 混合

* * *

Mixin 是一个**抽象函数对象，**具有很多预定义的函数，可以在 JavaScript 类中混合使用。但是，它们不能单独使用。例如，DC.js 有**Mixin**和**dc.baseMixin**，它们不能按原样使用，但可以被所有 DC 图表类使用，例如折线图、饼图等。DC.js 有一组有限的有用的 Mixins 可以轻松高效地创建图表。它们如下 -

*   **baseMixin** - baseMixin 为所有类型的图表提供通用功能。它集成了 crossfilter 和 d3.js JavaScript 库，并提供了一组简单的函数来创建图表，即使对 D3.js 的了解有限。

*   **capMixin** - capMixin 为低于限制（上限）的数据元素提供分组支持。

*   **colorMixin** - colorMixin 为图表提供颜色支持。

*   **marginMixin** - marginMixin 为图表提供保证金支持。

*   **坐标网格混合**- 坐标网格混合为图表提供坐标支持。

*   **stackMixin - stackMixin 使用****d3.layout.stack**提供堆叠支持。

*   **bubbleMixin** - bubbleMixin 为图表提供气泡支持。

让我们在后续章节中详细了解所有这些 mixin。