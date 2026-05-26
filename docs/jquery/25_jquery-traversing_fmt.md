# jQuery - DOM 遍历

***

jQuery 是一个非常强大的工具，它提供了多种 DOM 遍历方法来帮助我们随机或顺序地选择 HTML 或 XML 文档中的元素。DOM 中的元素被组织成树状数据结构，可以遍历该数据结构来导航、定位 HTML 或 XML 文档中的内容。

> 文档对象模型 (DOM) - 是一种 W3C（万维网联盟）标准，允许我们创建、更改或删除 HTML 或 XML 文档中的元素。

DOM 树可以想象为通过父子和兄弟姐妹关系相互关联的`节点的集合`，根从顶部父级开始，即 HTML 文档中的 HTML 元素。

在开始遍历 DOM 之前，让我们先了解一下`parent`、`child`和`sibling`的术语。让我们看一个例子：

```
<body>
   <p>This is paragrah</p>

<div><span>This is div</span></div>

<button id="b1">Get width</button>
   <button id="b2">Set width</button>
</body>
```

在上面的示例中，我们在顶部有一个`<body>`元素，它被称为所有元素的父元素。`<body>` 元素内的 `<div>`、`<p>` 和 `<button>` 元素称为同级元素。同样，`<div>` 内的 `<span>` 元素是 `<div>` 的子元素，而 `<div>` 被称为 `<span>` 元素的父元素。

`<div>` 元素是 `<p>` 元素的下一个同级元素，而 `<p>` 是 `<div>` 元素的上一个同级元素。

## 遍历 DOM

大多数 DOM 遍历方法不会修改 jQuery DOM 对象，它们用于根据给定条件从文档中过滤出元素。jQuery提供了以下三个方向的遍历方法：

*   **向上遍历**- 这个方向意味着遍历祖先（父母，祖父母，曾祖父母等）
*   **向下遍历**- 这个方向意味着遍历后代（子、孙、曾孙等）
*   **Sideways——**这个方向意味着遍历祖先兄弟姐妹（兄弟、姐妹同级可用）

我们将从下一章开始学习上面所有的遍历方法。

## jQuery 遍历参考

您可以在以下页面获取遍历 DOM 的所有 jQuery 方法的完整参考：[jQuery 遍历参考](/jquery/jquery_ref_traversing.htm)。