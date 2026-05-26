# 原型 - 实用方法

Prototype 库附带了许多预定义的对象和实用函数。您可以直接在 JavaScript 编程中使用这些函数和对象。

这些方法是高效的基于原型的 JavaScript 编码的基石之一。花一些时间研究它们以适应这些方法。

本章通过示例详细介绍了所有这些有用的方法。

| 编号 | 方法及说明 |
| --- | --- |
| 1. | [`$()`](/prototype/prototype_dollar_method.htm) 如果提供了字符串，则返回文档中具有匹配 ID 的元素；否则返回传递的元素。 |
| 2. | [`$$()`](/prototype/prototype_dollars_method.htm) 获取任意数量的 CSS 选择器（字符串）并返回与其中任何一个匹配的扩展 DOM 元素的文档顺序数组。 |
| 3. | [`$A()`](/prototype/prototype_dollara_method.htm) 将其接收到的单个参数转换为 Array 对象。 |
| 4. | [`$F()`](/prototype/prototype_dollarf_method.htm) 返回表单控件的值。这是 Form.Element.getValue 的方便别名。 |
| 5. | [`$H()`](/prototype/prototype_dollarh_method.htm) 将对象转换为类似于关联数组的可枚举哈希对象。 |
| 6. | [`$R()`](/prototype/prototype_dollarr_method.htm) 创建一个新的 ObjectRange 对象。 |
| 7. | [`$w()`](/prototype/prototype_dollarw_method.htm) 将字符串拆分为数组，将所有空格视为分隔符。 |
| 8. | [`试试这些`](/prototype/prototype_try_these_method.htm) 接受任意数量的函数并返回第一个不抛出错误的函数的结果。 |

## document.getElementsByClassName

此方法检索（并扩展）具有 CSS 类名称 `className` 的所有元素。

但是，该方法在最新版本的 Prototype 中已被弃用。