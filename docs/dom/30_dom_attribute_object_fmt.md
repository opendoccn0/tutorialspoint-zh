# DOM - 属性对象

`Attr`接口表示 Element 对象中的属性。通常，属性的允许值是在与文档关联的模式中定义的。`Attr`对象不被视为文档树的一部分，因为它们实际上不是它们所描述的元素的子节点。因此，对于子节点`ParentNode`、`previousSibling`和`nextSibling`，属性值为`null`。

## 属性

下表列出了`Attribute`对象的属性：

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| [`name`](/dom/dom_attribute_name.htm) | DOM字符串 | 这给出了属性的名称。 |
| [`specified`](/dom/dom_attribute_specified.htm) | 布尔值 | 它是一个布尔值，如果文档中存在该属性值，则返回 true。 |
| [`value`](/dom/dom_attribute_value.htm) | DOM字符串 | 返回属性的值。 |
| [`ownerElement`](/dom/dom_attribute_ownerelement.htm) | Element | 它给出与属性关联的节点，如果未使用属性，则给出 null。 |
| [`isId`](/dom/dom_attribute_isid.htm) | 布尔值 | 它返回该属性是否已知为 ID 类型（即包含其所有者元素的标识符）。 |