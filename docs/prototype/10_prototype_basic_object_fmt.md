# 原型 - 基本对象

Prototype 使用 `Object` 作为命名空间，并使用 `Object` 对象调用相关函数。这有以下两种使用方式：

*   如果您是一个简单的开发人员，那么您可以使用现有的功能，例如 `clone()` 或 `inspect()`。
*   如果您希望像 Prototype 一样创建自己的对象，或者像哈希一样探索对象，那么您将转向 `extend()`、`keys()` 和 `values()`。

## 原型对象方法

**注意**：确保至少有 `prototype.js` 版本 1.6。

| 编号 | 方法及说明 |
| :--- | :--- |
| 1. | [`clone()`](/prototype/prototype_object_clone.htm) 使用浅复制克隆传递的对象（将原始对象的所有属性复制到结果中）。 |
| 2. | [`extend()`](/prototype/prototype_object_extend.htm) 将所有属性从源对象复制到目标对象。 |
| 3. | [`inspect()`](/prototype/prototype_object_inspect.htm) 返回对象的面向调试的字符串表示形式。 |
| 4. | [`isArray()`](/prototype/prototype_object_isarray.htm) 如果 `obj` 是数组，则返回 `true`，否则返回 `false`。 |
| 5. | [`isElement()`](/prototype/prototype_object_iselement.htm) 如果 `obj` 是类型 1 的 DOM 节点，则返回 `true`，否则返回 `false`。 |
| 6. | [`isFunction()`](/prototype/prototype_object_isfunction.htm) 如果 `obj` 是函数类型，则返回 `true`，否则返回 `false`。 |
| 7. | [`isHash()`](/prototype/prototype_object_ishash.htm) 如果 `obj` 是 `Hash` 类的实例，则返回 `true`，否则返回 `false`。 |
| 8. | [`isNumber()`](/prototype/prototype_object_isnumber.htm) 如果 `obj` 的类型为数字，则返回 `true`，否则返回 `false`。 |
| 9. | [`isString()`](/prototype/prototype_object_isstring.htm) 如果 `obj` 是字符串类型，则返回 `true`，否则返回 `false`。 |
| 10. | [`isUndefined()`](/prototype/prototype_object_isundefined.htm) 如果 `obj` 的类型为未定义，则返回 `true`，否则返回 `false`。 |
| 11. | [`keys()`](/prototype/prototype_object_keys.htm) 将任何对象视为哈希并获取其属性名称列表。 |
| 12. | [`toHTML()`](/prototype/prototype_object_tohtml.htm) 如果存在，则返回 `obj` 的 `toHTML` 方法的返回值，否则通过 `String.interpret` 运行 `obj`。 |
| 13. | [`toJSON()`](/prototype/prototype_object_tojson.htm) 返回 JSON 字符串。 |
| 14. | [`toQueryString()`](/prototype/prototype_object_toquerystring.htm) 将对象转换为其 URL 编码的查询字符串表示形式。 |
| 15. | [`values()`](/prototype/prototype_object_values.htm) 将任何对象视为哈希并获取其属性值的列表。 |