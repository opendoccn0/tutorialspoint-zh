# 原型 - 枚举

`Enumerable` 类提供了大量有用的枚举方法。枚举是充当值集合的对象。

枚举方法主要用于枚举`数组`和`散列`。还有其他对象，例如`ObjectRange`和各种 DOM 或 AJAX 相关对象，您可以在其中使用枚举方法。

## 上下文参数

每个采用迭代器的 `Enumerable` 方法也将上下文对象作为下一个（可选）参数。上下文对象是迭代器将要绑定的对象，因此其中的`this`关键字将指向该对象。

```
var myObject = {};

['foo', 'bar', 'baz'].each(function(name, index) {
   this[name] = index;
}, myObject); // we have specified the context

myObject;
```

这将产生以下结果 -

### 输出

```
{ foo: 0, bar: 1, baz: 2}
```

## 有效地使用它

- 当您需要对所有元素调用相同的方法时，请使用`invoke()`方法。
- 当您需要在所有元素上获取相同的属性时，请使用`pluck()`方法。
- `findAll`/`select`方法检索与给定谓词匹配的所有元素。相反，`reject()`方法检索所有与谓词不匹配的元素。在需要这两个集合的特定情况下，您可以避免循环两次：只需使用`partition()`方法。

这是与 `Enumerable` 相关的所有方法的完整列表。

## 原型枚举方法

**注意** - 确保您至少拥有 `prototype.js` 版本 1.6。

| 编号 | 方法及说明 |
| :--- | :--- |
| 1. | [`all()`](/prototype/prototype_enum_all.htm) 直接或通过提供的迭代器计算确定所有元素是否布尔值等于 `true`。 |
| 2. | [`any()`](/prototype/prototype_enum_any.htm) 直接或通过提供的迭代器计算确定至少一个元素是否布尔值等于 `true`。 |
| 3. | [`collect()`](/prototype/prototype_enum_collect.htm) 返回将迭代器应用于每个元素的结果。别名为 `map()`。 |
| 4. | [`detect()`](/prototype/prototype_enum_detect.htm) 查找迭代器返回 `true` 的第一个元素。由 `find()` 方法别名。 |
| 5. | [`each()`](/prototype/prototype_enum_each.htm) 它允许您以通用方式迭代所有元素，然后返回 `Enumerable`，从而允许链调用。 |
| 6. | [`eachSlice()`](/prototype/prototype_enum_eachslice.htm) 根据给定大小将项目分组为块，最后一个块可能更小。 |
| 7. | [`entries()`](/prototype/prototype_enum_entries.htm) 更通用的 `toArray` 方法的别名。 |
| 8. | [`find()`](/prototype/prototype_enum_find.htm) 查找迭代器返回 `true` 的第一个元素。`detect()` 的便捷别名。 |
| 9. | [`findAll()`](/prototype/prototype_enum_findall.htm) 返回迭代器返回 `true` 的所有元素。别名为 `select()`。 |
| 10. | [`grep()`](/prototype/prototype_enum_grep.htm) 返回与过滤器匹配的所有元素。如果提供了迭代器，它将用于为每个选定元素生成返回值。 |
| 11. | [`inGroupsOf()`](/prototype/prototype_enum_ingroupsof.htm) 将项目分组为固定大小的块，如有必要，使用特定值填充最后一个块。 |
| 12. | [`include()`](/prototype/prototype_enum_include.htm) 根据 `==` 比较运算符确定给定对象是否在 `Enumerable` 中。别名为 `member()`。 |
| 13. | [`inject()`](/prototype/prototype_enum_inject.htm) 根据迭代器的连续结果增量构建结果值。 |
| 14. | [`invoke()`](/prototype/prototype_enum_invoke.htm) 针对 `each()` 或 `collect()` 的常见用例进行优化：使用相同的潜在参数对所有元素调用相同的方法。 |
| 15. | [`map()`](/prototype/prototype_enum_map.htm) 返回将迭代器应用于每个元素的结果。`collect()` 的便捷别名。 |
| 16. | [`max()`](/prototype/prototype_enum_max.htm) 返回最大元素（或基于元素的计算），如果枚举为空，则返回 `undefined`。元素可以直接比较，也可以首先应用迭代器并比较返回值。 |
| 17. | [`member()`](/prototype/prototype_enum_member.htm) 根据 `==` 比较运算符确定给定对象是否在 `Enumerable` 中。`include()` 的便捷别名。 |
| 18. | [`min()`](/prototype/prototype_enum_min.htm) 返回最小元素（或基于元素的计算），如果枚举为空，则返回 `undefined`。元素可以直接比较，也可以首先应用迭代器并比较返回值。 |
| 19. | [`partition()`](/prototype/prototype_enum_partition.htm) 将元素分为两组：被视为 `true` 的元素和被视为 `false` 的元素。 |
| 20. | [`pluck()`](/prototype/prototype_enum_pluck.htm) 对 `collect()` 常见用例的优化：为所有元素获取相同的属性。返回属性值。 |
| 21. | [`reject()`](/prototype/prototype_enum_reject.htm) 返回迭代器返回 `false` 的所有元素。 |
| 22. | [`select()`](/prototype/prototype_enum_select.htm) `findAll()` 方法的别名。 |
| 23. | [`size()`](/prototype/prototype_enum_size.htm) 返回枚举的大小。 |
| 24. | [`sortBy()`](/prototype/prototype_enum_sortby.htm) 根据迭代器为每个元素计算的标准，提供元素的自定义排序视图。 |
| 25. | [`toArray()`](/prototype/prototype_enum_toarray.htm) 返回枚举的数组表示形式。别名为 `entries()`。 |
| 26. | [`zip()`](/prototype/prototype_enum_zip.htm) 拉链在一起（想想一条裤子上的拉链）2 + 序列，提供元组数组。每个元组包含每个原始序列的一个值。 |