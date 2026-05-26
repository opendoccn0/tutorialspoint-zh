# DOM - 命名节点映射对象

`NamedNodeMap`对象用于表示可以通过名称访问的节点的集合。

## 属性

下表列出了 `NamedNodeMap` 对象的属性。

| 属性 | 类型 | 描述 |
| --- | --- | --- |
| [`length`](/dom/dom_namednodemap_length.htm) | 无符号长 | 它给出了该映射中的节点数。有效子节点索引的范围是 0 到 `length-1`（含）。 |

## 方法

下表列出了`NamedNodeMap`对象的方法。

| 编号 | 方法与说明 |
| --- | --- |
| 1 | [`getNamedItem()`](/dom/dom_namednodemap_getnameditem.htm) 检索按名称指定的节点。 |
| 2 | [`getNamedItemNS()`](/dom/dom_namednodemap_getnameditemns.htm) 检索由本地名称和命名空间 URI 指定的节点。 |
| 3 | [`item()`](/dom/dom_namednodemap_item.htm) 返回地图中的第`index`项。如果索引大于或等于此映射中的节点数，则返回 `null`。 |
| 4 | [`removeNamedItem()`](/dom/dom_namednodemap_removenameditem.htm) 删除按名称指定的节点。 |
| 5 | [`removeNamedItemNS()`](/dom/dom_namednodemap_removenameditemns.htm) 删除由本地名称和命名空间 URI 指定的节点。 |
| 6 | [`setNamedItem()`](/dom/dom_namednodemap_setnameditem.htm) 使用节点名称属性添加节点。如果具有该名称的节点已存在于该映射中，则该节点将被新节点替换。 |
| 7 | [`setNamedItemNS()`](/dom/dom_namednodemap_setnameditemns.htm) 使用其`namespaceURI`和`localName`添加节点。如果具有该命名空间 URI 和该本地名称的节点已存在于该映射中，则该节点将被新节点替换。单独替换节点没有任何效果。 |