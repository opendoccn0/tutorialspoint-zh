# BackboneJS - 集合

集合是有序的模型集。我们只需要扩展主干的集合类来创建我们自己的集合。在集合中的模型上触发的任何事件也将直接在集合上触发。这允许您侦听集合中任何模型中特定属性的更改。

下表列出了可用于操作 BackboneJS-Collection 的所有方法 -

| 编号 | 方法与说明 |
| --- | --- |
| 1 | [`extend`](/backbonejs/coll_extend.htm) 扩展主干的集合类以创建集合。 |
| 2 | [`model`](/backbonejs/coll_model.htm) 要指定模型类，我们需要重写集合类的 `model` 属性。 |
| 3 | [`initialize`](/backbonejs/coll_initialize.htm) 创建模型实例时，通过在创建集合时定义初始化函数来调用它。 |
| 4 | [`models`](/backbonejs/coll_models.htm) 在集合内创建的模型数组。 |
| 5 | [`toJSON`](/backbonejs/coll_tojson.htm) 使用集合中的 JSON 格式返回模型属性的副本。 |
| 6 | [`sync`](/backbonejs/coll_sync.htm) 它表示模型的状态并使用 `Backbone.sync` 来显示集合的状态。 |
| 7 | [`add`](/backbonejs/coll_add.htm) 将模型或模型数组添加到集合中。 |
| 8 | [`remove`](/backbonejs/coll_remove.htm) 从集合中删除模型或模型数组。 |
| 9 | [`reset`](/backbonejs/coll_reset.htm) 它会重置集合并填充新的模型数组，或者清空整个集合。 |
| 10 | [`set`](/backbonejs/coll_set.htm) 它用于使用模型中的一组项目来更新集合。如果发现任何新模型，这些项目将添加到该模型中。 |
| 11 | [`get`](/backbonejs/coll_get.htm) 它用于使用 `id` 或 `cid` 从集合中检索模型。 |
| 12 | [`at`](/backbonejs/coll_at.htm) 使用指定索引从集合中检索模型。 |
| 13 | [`push`](/backbonejs/coll_push.htm) 它类似于 `add()` 方法，该方法获取模型数组并将模型推送到集合中。 |
| 14 | [`pop`](/backbonejs/coll_pop.htm) 它类似于 `remove()` 方法，该方法获取模型数组并从集合中删除模型。 |
| 15 | [`unshift`](/backbonejs/coll_unshift.htm) 在集合的开头添加指定的模型。 |
| 16 | [`shift`](/backbonejs/coll_shift.htm) 它从集合中删除第一项。 |
| 17 | [`slice`](/backbonejs/coll_slice.htm) 显示集合模型中元素的浅表副本。 |
| 18 | [`length`](/backbonejs/coll_length.htm) 计算集合中模型的数量。 |
| 19 | [`comparator`](/backbonejs/coll_comparator.htm) 它用于对集合中的项目进行排序。 |
| 20 | [`sort`](/backbonejs/coll_sort.htm) 对集合中的项目进行排序，并使用 `comparator` 属性对项目进行排序。 |
| 21 | [`pluck`](/backbonejs/coll_pluck.htm) 从集合中的模型检索属性。 |
| 22 | [`where`](/backbonejs/coll_where.htm) 它用于通过使用集合中匹配的属性来显示模型。 |
| 23 | [`findWhere`](/backbonejs/coll_findwhere.htm) 它返回与集合中指定属性匹配的模型。 |
| 24 | [`url`](/backbonejs/coll_url.htm) 它创建集合的实例并返回资源所在的位置。 |
| 25 | [`parse`](/backbonejs/coll_parse.htm) 通过传递响应对象返回集合的数据，并以 JSON 格式表示数据。 |
| 26 | [`clone`](/backbonejs/coll_clone.htm) 它返回指定对象的浅表副本。 |
| 27 | [`fetch`](/backbonejs/coll_fetch.htm) 它使用 `sync` 方法从集合中的模型中提取数据。 |
| 28 | [`create`](/backbonejs/coll_create.htm) 它在集合中创建模型的新实例。 |

## 下划线方法

下表列出了 Underscore.js 方法，这些方法提供了在 `Backbone.Collection` 上使用的功能。

| 编号 | 方法与说明 |
| --- | --- |
| 1 | `_.each(list, iteratee, [context])` 使用 `iteratee` 函数迭代集合中的每个元素。 |
| 2 | `_.map(list, iteratee, [context])` 它映射每个值并使用 `iteratee` 函数将它们显示在新的值数组中。 |
| 3 | `_.reduce(list, iterator, memo, [context])` 它将值列表减少为单个值，也称为 `inject` 和 `fold`。 |
| 4 | `_.reduceRight(list, iterator, memo, [context])` 它是 `reduce` 的正确关联版本。 |
| 5 | `_.find(list, predicate, [context])` 它找到每个值并返回第一个通过谓词或测试的值。 |
| 6 | `_.filter(list, predicate, [context])` 它过滤每个值并返回通过谓词或测试的值数组。 |
| 7 | `_.reject(list, predicate, [context])` 它返回列表中未通过预测值的拒绝元素。 |
| 8 | `_.every(list, predicate, [context])` 如果列表中的元素通过预测值，则返回 `true`。 |
| 9 | `_.some(list, predicate, [context])` 如果列表中的元素通过预测值，则返回 `true`。 |
| 10 | `_.contains(list, value, [fromIndex])` 如果列表中存在 `value`，则返回 `true`。 |
| 11 | `_.invoke(list, methodName, *args)` 它对列表中的每个值使用 `methodName()` 调用方法名称。 |
| 12 | `_.max(list, [iteratee], [context])` 它指定列表中的最大值。 |
| 13 | `_.min(list, [iteratee], [context])` 它指定列表中的最小值。 |
| 14 | `_.sortBy(list, [iteratee], [context])` 它通过使用列表中的 `iteratee` 按升序返回排序后的元素。 |
| 15 | `_.groupBy(list, [iteratee], [context])` 它将集合值划分为集合，并使用列表中的 `iteratee` 进行分组。 |
| 16 | `_.shuffle(list)` 它返回列表的打乱后的副本。 |
| 17 | `_.toArray(list)` 它定义了列表的数组。 |
| 18 | `_.size(list)` 它定义列表中值的数量。 |
| 19 | `_.first(array, [n])` 它指定列表中数组的第一个元素。 |
| 20 | `_.initial(array, [n])` 它返回所有内容，但指定列表中数组的最后一个条目。 |
| 21 | `_.last(array, [n])` 它指定列表中数组的最后一个元素。 |
| 22 | `_.rest(array, [index])` 它定义了数组中的剩余元素。 |
| 23 | `_.without(array, *values)` 它返回列表中删除的所有实例的值。 |
| 24 | `_.indexOf(array, value, [isSorted])` 如果在指定索引处找到该值，则返回该值；如果未找到，则返回 `-1`。 |
| 25 | `_.lastIndexOf(array, value, [fromIndex])` 它返回数组中最后一次出现的值，如果未找到，则返回 `-1`。 |
| 26 | `_.isEmpty(object)` 如果列表中没有值，则返回 `true`。 |
| 27 | `_.chain(object)` 它返回一个包装的对象。 |