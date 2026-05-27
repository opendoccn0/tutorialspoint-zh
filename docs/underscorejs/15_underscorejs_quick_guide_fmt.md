# Underscore.JS - 快速指南

## Underscore.JS - 概述

Underscore.JS 是一个流行的基于 javascript 的库，它提供了 100 多个函数来促进 Web 开发。它提供了辅助函数，如映射、过滤器、调用以及函数绑定、JavaScript 模板、深度相等检查、创建索引等。Underscore.JS 可以直接在浏览器中使用，也可以与 Node.js 一起使用。

使用 JavaScript 处理对象可能非常具有挑战性，特别是当您需要对它们进行大量操作时。Underscore 附带许多功能，可以简化您使用对象的工作。

Underscore.JS 是一个开源项目，您可以轻松地为库做出贡献并以插件的形式添加功能，并使其在 GitHub 和 Node.js 中可用。

### 特征

让我们详细了解 Underscore 提供的所有重要功能 -

#### 收藏

Underscore.JS 为集合提供了各种函数，例如 every、map、reduce，用于对集合的每个项目应用操作。它提供了像 groupBy、countBy、max、min 这样的方法来处理集合并简化大量任务。

#### 数组

Underscore.JS 为数组提供了各种函数，例如迭代和处理数组，如first、initial、lastIndexOf、intersection、difference 等。

#### 功能

Underscore.JS提供了bind、delay、before、after等函数。

#### 对象

Underscore.JS 提供了操作对象、映射对象和比较对象的函数。例如，键、值、extends、extendsOwn、isEqual、isEmpty 等。

#### 公用事业

Underscore.JS 提供了各种实用方法，如 noConflict、random、iteratee、escape 等。

#### 链接

Underscore.JS 提供了链接方法，如 chain、value。

在后续章节中，我们将介绍 Underscore.JS 的重要功能

## Underscore.JS - 环境设置

在本章中，您将详细了解如何在本地计算机上设置 Underscore.JS 的工作环境。在开始使用 Underscore.JS 之前，您需要有权访问该库。您可以通过以下任何方法访问其文件 -

### 方法一：在浏览器中使用Underscore.JS文件

在此方法中，我们需要从其官方网站获取 Underscore.JS 文件，并将直接在浏览器中使用它。

#### 步骤 1

第一步，访问 Underscore.JS 的官方网站 `https://underscorejs.org/`。

请注意，有一个可用的下载选项，它为您提供最新的 `underscore-min.js` 文件 [UMD（生产）](https://underscorejs.org/underscore-min.js)。右键单击该链接并选择另存为。请注意，文件可以缩小或不缩小。

#### 步骤 2

现在，将`underscore-min.js`包含在 `<script>` 标记内并开始使用 Underscore.JS。为此，您可以使用下面给出的代码 -

```html
<script type = "text/JavaScript" src = "https://underscorejs.org/underscore-min.js"></script>
```

这里给出一个工作示例及其输出，以便更好地理解 -

#### 例子

```html
<html>
   <head>
      <title>Underscore.JS - Working Example</title>
      <script type = "text/JavaScript" src = "https://underscorejs.org/underscore-min.js"></script>
      <style>
         div {
            border: solid 1px #ccc;
            padding:10px;
            font-family: "Segoe UI",Arial,sans-serif;
            width: 50%;
         }
      </style>
   </head>
   <body>
      <div style = "font-size:25px" id = "list">
	  </div>
      <script type = "text/JavaScript">
         var numbers = [1, 2, 3, 4];
         var listOfNumbers = '';
         _.each(numbers, function(x) { listOfNumbers += x + ' ' });
         document.getElementById("list").innerHTML = listOfNumbers;
      </script>
   </body>
</html>
```

#### 输出

`/underscorejs/src/underscorejs_inside_script_tag.htm`

### 方法二：使用Node.js

如果您选择此方法，请确保您的系统上安装了 `Node.js` 和 `npm`。您可以使用以下命令来安装 Underscore.JS -

```bash
npm install underscore
```

成功安装 Underscore.JS 后，您可以观察到以下输出 -

```
+ 下划线@1.10.2
添加了来自 1 个贡献者的 1 个包，并在 6.331 秒内审核了 1 个包
发现0个漏洞
```

现在，要测试 Underscore.JS 是否可以与 Node.js 一起正常工作，请创建文件 `tester.js` 并向其中添加以下代码 -

```javascript
var _ = require('underscore');
var numbers = [1, 2, 3, 4];
var listOfNumbers = '';
_.each(numbers, function(x) { listOfNumbers += x + ' ' });
console.log(listOfNumbers);
```

将上述程序保存在 `tester.js` 中。以下命令用于编译和执行该程序。

#### 命令

```bash
node tester.js
```

#### 输出

```
1 2 3 4
```

## Underscore.JS - 迭代集合

Underscore.JS 有许多易于使用的方法，有助于迭代集合。本章详细讨论它们。

Underscore.JS 提供了各种方法来迭代集合，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [每个](/underscorejs/underscorejs_each.htm) `_.each(列表, iteratee, [上下文])` |
| 2 | [地图](/underscorejs/underscorejs_map.htm) `_.map(列表, iteratee, [上下文])` |
| 3 | [减少](/underscorejs/underscorejs_reduce.htm) `_.reduce(列表, iteratee, [备忘录], [上下文])` |
| 4 | [减少右](/underscorejs/underscorejs_reduceright.htm) `_.reduceRight(列表, iteratee, [备忘录], [上下文])` |
| 5 | [寻找](/underscorejs/underscorejs_find.htm) `_.find(列表、谓词、[上下文])` |
| 6 | [筛选](/underscorejs/underscorejs_filter.htm) `_.filter(列表、谓词、[上下文])` |
| 7 | [在哪里](/underscorejs/underscorejs_where.htm) `_.where(列表，属性)` |
| 8 | [查找地点](/underscorejs/underscorejs_findwhere.htm) `_.findWhere(列表，属性)` |
| 9 | [拒绝](/underscorejs/underscorejs_reject.htm) `_.reject(列表、谓词、[上下文])` |
| 10 | [每一个](/underscorejs/underscorejs_every.htm) `_.every(列表, [谓词], [上下文])` |
| 11 | [一些](/underscorejs/underscorejs_some.htm) `_.some(列表, [谓词], [上下文])` |

## Underscore.JS - 处理集合

Underscore.JS 有许多易于使用的方法，有助于处理集合。本章详细讨论它们。

Underscore.JS 提供了各种方法来处理集合，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [包含](/underscorejs/underscorejs_contains.htm) `_.contains(列表, 值, [fromIndex])` |
| 2 | [调用](/underscorejs/underscorejs_invoke.htm) `_.invoke(列表, 方法名, *参数)` |
| 3 | [采摘](/underscorejs/underscorejs_pluck.htm) `_.pluck(列表, 属性名称)` |
| 4 | [最大限度](/underscorejs/underscorejs_max.htm) `_.max(列表, [迭代对象], [上下文])` |
| 5 | [分钟](/underscorejs/underscorejs_min.htm) `_.min(列表, [迭代对象], [上下文])` |
| 6 | [排序方式](/underscorejs/underscorejs_sortby.htm) `_.sortBy(列表, iteratee, [上下文])` |
| 7 | [通过...分组](/underscorejs/underscorejs_groupby.htm) `_.groupBy(列表, iteratee, [上下文])` |
| 8 | [索引依据](/underscorejs/underscorejs_indexby.htm) `_.indexBy(列表, iteratee, [上下文])` |
| 9 | [计数依据](/underscorejs/underscorejs_countby.htm) `_.countBy(列表, iteratee, [上下文])` |
| 10 | [随机播放](/underscorejs/underscorejs_shuffle.htm) `_.shuffle(列表)` |
| 11 | [样本](/underscorejs/underscorejs_sample.htm) `_.sample(列表，[n])` |
| 12 | [到数组](/underscorejs/underscorejs_toarray.htm) `_.toArray(列表)` |
| 13 | [尺寸](/underscorejs/underscorejs_size.htm) `_.大小（列表）` |
| 14 | [分割](/underscorejs/underscorejs_partition.htm) `_.partition(列表，谓词)` |
| 15 | [袖珍的](/underscorejs/underscorejs_compact.htm) `_.紧凑（列表）` |

## Underscore.JS - 迭代数组

Underscore.JS 有许多易于使用的方法，有助于迭代数组。本章详细讨论它们。

Underscore.JS 提供了各种方法来迭代数组，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [第一的](/underscorejs/underscorejs_first.htm) `_.first(数组, [n])` |
| 2 | [最初的](/underscorejs/underscorejs_initial.htm) `_.initial(数组, [n])` |
| 3 | [最后的](/underscorejs/underscorejs_last.htm) `_.last(数组, [n])` |
| 4 | [休息](/underscorejs/underscorejs_rest.htm) `_.rest(数组，[索引])` |
| 5 | [指数](/underscorejs/underscorejs_indexof.htm) `_.indexOf(数组，值，[已排序])` |
| 6 | [最后一个索引](/underscorejs/underscorejs_lastindexof.htm) `_.lastIndexOf(数组, 值, [fromIndex])` |
| 7 | [排序索引](/underscorejs/underscorejs_sortedindex.htm) `_.sortedIndex（数组，值，[iteratee]，[上下文]）` |
| 8 | [查找索引](/underscorejs/underscorejs_findindex.htm) `_.findIndex(数组、谓词、[上下文])` |
| 9 | [查找最后一个索引](/underscorejs/underscorejs_findlastindex.htm) `_.findLastIndex（数组，谓词，[上下文]）` |

## Underscore.JS - 处理数组

Underscore.JS 有许多易于使用的方法，有助于处理数组。本章详细讨论它们。

Underscore.JS 提供了处理数组的各种方法，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [压扁](/underscorejs/underscorejs_flatten.htm) `_.展平（数组，[浅]）` |
| 2 | [没有](/underscorejs/underscorejs_without.htm) `_.without(数组, *值)` |
| 3 | [联盟](/underscorejs/underscorejs_union.htm) `_.union(*数组)` |
| 4 | [路口](/underscorejs/underscorejs_intersection.htm) `_.intersection(*数组)` |
| 5 | [不同之处](/underscorejs/underscorejs_difference.htm) `_.difference(数组, *其他)` |
| 6 | [独特的](/underscorejs/underscorejs_uniq.htm) `_.uniq(数组, [isSorted], [iteratee])` |
| 7 | [压缩](/underscorejs/underscorejs_zip.htm) `_.zip(*数组)` |
| 8 | [解压](/underscorejs/underscorejs_unzip.htm) `_.unzip(数组)` |
| 9 | [目的](/underscorejs/underscorejs_object.htm) `_.object(列表, [值])` |
| 10 | [块](/underscorejs/underscorejs_chunk.htm) `_.chunk(数组，长度)` |
| 11 | [范围](/underscorejs/underscorejs_range.htm) `_.range([开始], 停止, [步骤])` |

## Underscore.JS - 函数

Underscore.JS 有许多易于使用的方法，有助于处理函数。本章详细讨论它们。

Underscore.JS 提供了各种方法来处理函数，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [绑定](/underscorejs/underscorejs_bind.htm) `_.bind(函数、对象、*参数)` |
| 2 | [部分的](/underscorejs/underscorejs_partial.htm) `_.partial(函数, *参数)` |
| 3 | [记忆](/underscorejs/underscorejs_memoize.htm) `_.memoize(函数, [hashFunction])` |
| 4 | [延迟](/underscorejs/underscorejs_delay.htm) `_.delay（函数，等待，*参数）` |
| 5 | [一次](/underscorejs/underscorejs_once.htm) `_.once(函数)` |
| 6 | [前](/underscorejs/underscorejs_before.htm) `_.before(计数，函数)` |
| 7 | [裹](/underscorejs/underscorejs_wrap.htm) `_.wrap(函数，包装器)` |
| 8 | [否定](/underscorejs/underscorejs_negate.htm) `_.negate(谓词)` |
| 9 | [撰写](/underscorejs/underscorejs_compose.htm) `_.compose(*函数)` |

## Underscore.JS - 映射对象

Underscore.JS 有许多易于使用的方法，有助于映射对象。本章详细讨论它们。

Underscore.JS 提供了各种方法来处理对象映射，如下所示 -

| 先生。 | 方法和语法 |
| 1 | `_.keys(对象)` |
| 2 | `_.allKeys(对象)` |
| 3 | `_.values(对象)` |
| 4 | `_.mapObject(对象, iteratee, [上下文])` |
| 5 | `_.pairs(对象)` |
| 6 | `_.invert(对象)` |
| 7 | `_.create(原型, 道具)` |
| 8 | `_.functions(对象)` |
| 9 | `_.findKey(对象, 谓词, [上下文])` |

## Underscore.JS - 更新对象

Underscore.JS 有许多易于使用的方法，有助于更新对象。本章详细讨论它们。

Underscore.JS 提供了各种方法来处理对象更新，如下所示 -

| 先生。 | 方法和语法 |
| 1 | `_.extend(目标, *源)` |
| 2 | `_.pick(对象, *键)` |
| 3 | `_.omit(对象, *键)` |
| 4 | `_.defaults(对象, *defaults)` |
| 5 | `_.clone(对象)` |
| 6 | `_.tap(对象, 拦截器)` |
| 7 | `_.has(对象, 键)` |
| 8 | `_.property(路径)` |
| 9 | `_.propertyOf(对象)` |

## Underscore.JS - 比较对象

Underscore.JS 有许多易于使用的方法，有助于比较对象。本章详细讨论它们。

Underscore.JS 提供了各种方法来处理对象比较，如下所示 -

| 先生。 | 方法和语法 |
| 1 | `_.matcher(属性)` |
| 2 | `_.isEqual(对象, 其他)` |
| 3 | `_.isMatch(对象, 属性)` |
| 4 | `_.isEmpty(对象)` |
| 5 | `_.isArray(对象)` |
| 6 | `_.isObject(值)` |
| 7 | `_.isArguments(对象)` |
| 8 | `_.isFunction(对象)` |
| 9 | `_.isString(对象)` |
| 10 | `_.isNumber(对象)` |
| 11 | `_.isFinite(对象)` |
| 12 | `_.isBoolean(对象)` |
| 13 | `_.isDate(对象)` |
| 14 | `_.isRegExp(对象)` |
| 15 | `_.isError(对象)` |
| 16 | `_.isSymbol(对象)` |
| 17 | `_.isMap(对象)` |
| 18 | `_.isWeakMap(对象)` |
| 19 | `_.isSet(对象)` |
| 20 | `_.isWeakSet(对象)` |
| 21 | `_.isNaN(对象)` |
| 22 | `_.isNull(对象)` |
| 23 | `_.isUndefined(值)` |

## Underscore.JS - 实用程序

Underscore.JS 有许多易于使用的实用方法。本章详细讨论它们。

Underscore.JS 提供了各种实用方法，如下所列 -

| 先生。 | 方法和语法 |
| 1 | `_.identity(值)` |
| 2 | `_.constant(值)` |
| 3 | `_.noop()` |
| 4 | `_.times(n, iteratee, [上下文])` |
| 5 | `_.random(最小值, 最大值)` |
| 6 | `_.mixin(对象)` |
| 7 | `_.iteratee(值, [上下文])` |
| 8 | `_.uniqueId([前缀])` |
| 9 | `_.escape(字符串)` |
| 10 | `_.unescape(字符串)` |
| 11 | `_.result(对象, 属性, [默认值])` |
| 12 | `_.now()` |
| 13 | `_.template(templateString, [设置])` |

## Underscore.JS - 链接

Underscore.JS 具有创建方法链然后检索其有效结果的方法。本章详细讨论它们。

Underscore.JS 提供了各种实用方法，如下所列 -

| 先生。 | 方法和语法 |
| 1 | `_.chain(对象)` |
| 2 | `_.chain(obj).value()` |