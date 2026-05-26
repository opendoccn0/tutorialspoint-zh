# DOM - 节点对象

*节点*接口是整个文档对象模型的主要数据类型。该节点用于表示整个文档树中的单个 XML 元素。

节点可以是任何类型，即属性节点、文本节点或任何其他节点。包含属性`nodeName`、`nodeValue`和`attributes`作为一种获取节点信息的机制，而无需向下强制转换为特定的派生接口。

## 属性

下表列出了`Node`对象的属性：

| 属性 | 类型 | 描述 |
| :--- | :--- | :--- |
| `attributes` | `NamedNodeMap` | 这是`NamedNodeMap`类型，包含该节点的属性（如果它是元素），否则为 null。*该内容已被删除。参考[规格](https://dom.spec.whatwg.org/#interface-node)* |
| [基本URI](/dom/dom_node_baseuri.htm) | DOM字符串 | 它用于指定节点的绝对基URI。 |
| [子节点](/dom/dom_node_childnodes.htm) | 节点列表 | 它是一个`NodeList`，包含该节点的所有子节点。如果没有子节点，则这是一个不包含节点的`NodeList`。 |
| [第一个孩子](/dom/dom_node_firstchild.htm) | 节点 | 它指定节点的第一个子节点。 |
| [最后一个孩子](/dom/dom_node_lastchild.htm) | 节点 | 它指定节点的最后一个子节点。 |
| [本地名称](/dom/dom_node_localname.htm) | DOM字符串 | 它用于指定节点的本地部分的名称。*该内容已被删除。请参阅[规格](https://dom.spec.whatwg.org/#interface-node)*。 |
| `namespaceURI` | DOM字符串 | 它指定节点的名称空间 URI。*该内容已被删除。参考[规格](https://dom.spec.whatwg.org/#interface-node)* |
| [下一个兄弟姐妹](/dom/dom_node_nextsibling.htm) | 节点 | 它返回紧接着该节点的节点。如果不存在这样的节点，则返回 null。 |
| [节点名](/dom/dom_node_nodename.htm) | DOM字符串 | 该节点的名称，取决于其类型。 |
| [节点类型](/dom/dom_node_nodetype.htm) | 无符号短 | 它是表示底层对象类型的代码。 |
| [节点值](/dom/dom_node_nodevalue.htm) | DOM字符串 | 它用于根据节点的类型指定节点的值。 |
| [所有者文件](/dom/dom_node_ownerdocument.htm) | 文档 | 它指定与节点关联的`Document`对象。 |
| [父节点](/dom/dom_node_parentnode.htm) | 节点 | 该属性指定节点的父节点。 |
| `prefix` | DOM字符串 | 该属性返回节点的命名空间前缀。*该内容已被删除。参考[规格](https://dom.spec.whatwg.org/#interface-node)* |
| [上一个兄弟姐妹](/dom/dom_node_previoussibling.htm) | 节点 | 这指定紧邻当前节点之前的节点。 |
| [文本内容](/dom/dom_node_textcontent.htm) | DOM字符串 | 这指定节点的文本内容。 |

## 节点类型

我们列出了节点类型如下：

*   元素节点
*   `ATTRIBUTE_NODE`
*   实体节点
*   `ENTITY_REFERENCE_NODE`
*   `DOCUMENT_FRAGMENT_NODE`
*   文本节点
*   `CDATA_SECTION_NODE`
*   评论节点
*   `PROCESSING_INSTRUCTION_NODE`
*   文档节点
*   `DOCUMENT_TYPE_NODE`
*   `NOTATION_NODE`

## 方法

下表列出了不同的节点对象方法：

| 编号 | 方法及说明 |
| :--- | :--- |
| 1 | [追加子节点（节点新子节点）](/dom/dom_node_appendchild.htm)该方法在指定元素节点的最后一个子节点之后添加一个节点。它返回添加的节点。 |
| 2 | [克隆节点（布尔深度）](/dom/dom_node_clonenode.htm)当在派生类中重写时，此方法用于创建重复节点。它返回重复的节点。 |
| 3 | [比较文档位置（节点其他）](/dom/dom_node_comparedocumentposition.htm)该方法用于根据文档顺序将当前节点的位置与指定节点进行比较。返回`unsigned Short`，表示节点相对于参考节点的定位方式。 |
| 4 | `getFeature(DOMString feature, DOMString version)`返回实现指定功能和版本的专用 API 的 DOM 对象（如果有）；如果没有对象，则返回 null。*该内容已被删除。请参阅[规格](https://dom.spec.whatwg.org/#interface-node)*。 |
| 5 | `getUserData(DOMString key)`检索与该节点上的键关联的对象。必须首先通过使用相同键调用`setUserData`将对象设置到此节点。返回与此节点上给定键关联的`DOMUserData`，如果没有，则返回 null。*该内容已被删除。请参阅[规格](https://dom.spec.whatwg.org/#interface-node)*。 |
| 6 | `hasAttributes()`返回此节点（如果它是元素）是否具有任何属性。如果指定节点中存在任何属性，则返回`true`，否则返回`false`。*该内容已被删除。请参阅[规格](https://dom.spec.whatwg.org/#interface-node)*。 |
| 7 | [hasChildNodes()](/dom/dom_node_haschildnodes.htm)返回该节点是否有子节点。如果当前节点有子节点，则此方法返回`true`，否则返回`false`。 |
| 8 | [insertBefore(Node newChild, Node refChild)](/dom/dom_node_insertbefore.htm)此方法用于将新节点作为该节点的子节点插入到该节点的现有子节点之前。它返回正在插入的节点。 |
| 9 | [isDefaultNamespace(DOMString namespaceURI)](/dom/dom_node_isDefaultNamespace.htm)此方法接受命名空间 URI 作为参数，如果该命名空间是给定节点上的默认命名空间，则返回值为`true`的`布尔`值，否则返回`false`值。 |
| 10 | [isEqualNode(Node arg)](/dom/dom_node_isequalnode.htm)该方法测试两个节点是否相等。如果节点相等则返回`true`，否则返回`false`。 |
| 11 | `isSameNode(Node other)`此方法返回当前节点是否与给定节点相同。如果节点相同则返回`true`，否则返回`false`。*该内容已被删除。请参阅[规格](https://dom.spec.whatwg.org/#interface-node)*。 |
| 12 | `isSupported(DOMString feature, DOMString version)`该方法返回当前节点是否支持指定的 DOM 模块。如果此节点支持指定的功能，则返回`true`，否则返回`false`。*该内容已被删除。请参阅[规格](https://dom.spec.whatwg.org/#interface-node)*。 |
| 13 | [LookupNamespaceURI(DOMString prefix)](/dom/dom_node_lookupnamespaceuri.htm)此方法获取与命名空间前缀关联的命名空间的 URI。 |
| 14 | [LookupPrefix(DOMString namespaceURI)](/dom/dom_node_lookupprefix.htm)此方法返回当前命名空间中为命名空间 URI 定义的最接近的前缀。如果找到则返回关联的命名空间前缀，如果未找到则返回 null。 |
| 15 | [normalize()](/dom/dom_node_normalise.htm)规范化添加所有文本节点，包括定义规范形式的属性节点，其中包含元素、注释、处理指令、CDATA 部分和实体引用的节点结构分隔文本节点，即，既不是相邻的文本节点，也不是空的文本节点。 |
| 16 | [removeChild(Node oldChild)](/dom/dom_node_removechild.htm)该方法用于从当前节点中删除指定的子节点。这将返回删除的节点。 |
| 17 | [replaceChild(Node newChild, Node oldChild)](/dom/dom_node_replacechild.htm)该方法用于用新节点替换旧的子节点。这将返回被替换的节点。 |
| 18 | `setUserData(DOMString key, DOMUserData data, UserDataHandler handler)`此方法将一个对象与该节点上的键相关联。稍后可以通过使用相同的键调用`getUserData`从此节点检索该对象。这将返回先前与该节点上的给定键关联的`DOMUserData`。*该内容已被删除。请参阅[规格](https://dom.spec.whatwg.org/#interface-node)*。 |