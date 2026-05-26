# Lodash - 快速指南

## Lodash - 概述

Lodash 是一个流行的基于 `javascript` 的库，它提供了 200 多个函数来促进 Web 开发。它提供了辅助函数，如映射、过滤器、调用以及函数绑定、JavaScript 模板、深度相等检查、创建索引等。Lodash 可以直接在浏览器中使用，也可以与 `Node.js` 一起使用。

使用 JavaScript 处理对象可能非常具有挑战性，特别是当您需要对它们进行大量操作时。Lodash 具有许多功能，可以简化您处理对象的工作。

Lodash 是一个开源项目，您可以轻松地为库做出贡献并以插件的形式添加功能，并使其在 `GitHub` 和 `Node.js` 中可用。

### 特征

让我们详细了解 Lodash 提供的所有重要功能 -

#### 收藏

Lodash 为集合提供了各种函数，例如 `every`、`map`、`reduce`，用于对集合的每个项目应用操作。它提供了像 `groupBy`、`countBy`、`max`、`min` 这样的方法来处理集合并简化大量任务。

#### 数组

Lodash 为数组提供了各种函数，例如迭代和处理数组，如 `first`、`initial`、`lastIndexOf`、`intersection`、`difference` 等。

#### 功能

Lodash 提供了 `bind`、`delay`、`before`、`after` 等功能。

#### 对象

Lodash 提供了操作对象、映射对象和比较对象的函数。例如，`keys`、`values`、`extends`、`extendsOwn`、`isEqual`、`isEmpty` 等。

#### 公用事业

Lodash 提供了各种实用方法，例如 `noConflict`、`random`、`iteratee`、`escape` 等。

#### 链接

Lodash 提供了链接方法，例如 `chain`、`value`。

在后续章节中，我们将介绍 Lodash 的重要功能。

## Lodash - 环境设置

在本章中，您将详细了解如何在本地计算机上设置 Lodash 的工作环境。在开始使用 Lodash 之前，您需要有权访问该库。您可以通过以下任何方法访问其文件 -

### 方法一：在浏览器中使用Lodash文件

在这种方法中，我们需要从其官方网站获取 Lodash 文件，并直接在浏览器中使用它。

#### 步骤1

第一步，访问 Lodash 的官方网站 `https://lodash.com/`。

请注意，有一个可用的下载选项，它为您提供最新的 `lodash.min.js` 文件 `CDN` 副本。单击链接并选择 `lodash.min.js` 的最新链接。

#### 第2步

现在，在 `script` 标签中包含 `lodash.min.js` 并开始使用 Lodash。为此，您可以使用下面给出的代码 -

```
<script type = "text/JavaScript"
   src = "https://cdn.jsdelivr.net/npm/lodash@4.17.20/lodash.min.js">
</script>
```

这里给出一个工作示例及其输出，以便更好地理解 -

#### 例子

```
<html>
   <head>
      <title>Lodash - Working Example</title>
      <script type = "text/JavaScript" src = "https://cdn.jsdelivr.net/npm/lodash@4.17.20/lodash.min.js"></script>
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
      <div style = "font-size:25px" id = "list"></div>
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

`/lodash/src/lodash_inside_script_tag.htm`

### 方法2：使用Node.js

如果您选择此方法，请确保您的系统上安装了 `Node.js` 和 `npm`。您可以使用以下命令来安装 Lodash -

```
npm install lodash
```

Lodash 安装成功后，您可以观察到以下输出 -

```
+ lodash@4.17.20
added 1 package from 2 contributors and audited 1 package in 2.54s
found 0 vulnerabilities
```

现在，要测试 Lodash 是否可以与 `Node.js` 一起正常工作，请创建文件 `tester.js` 并向其中添加以下代码 -

```
var _ = require('lodash');
var numbers = [1, 2, 3, 4];
var listOfNumbers = '';
_.each(numbers, function(x) { listOfNumbers += x + ' ' });
console.log(listOfNumbers);
```

将上述程序保存在 `tester.js` 中。以下命令用于编译和执行该程序。

#### 命令

```
>node tester.js
```

#### 输出

```
1 2 3 4
```

## Lodash - 数组

Lodash 有许多易于使用的方法，有助于处理数组。本章详细讨论它们。

Lodash 提供了各种处理数组的方法，如下所示：

| 先生。 | 方法和语法 |
| --- | --- |
| 1 | [`chunk`](/lodash/lodash_chunk.htm) `_.chunk(array, [size=1])` |
| 2 | [`compact`](/lodash/lodash_compact.htm) `_.compact(array)` |
| 3 | [`concat`](/lodash/lodash_concat.htm) `_.concat(array, [values])` |
| 4 | [`difference`](/lodash/lodash_difference.htm) `_.difference(array, [values])` |
| 5 | [`differenceBy`](/lodash/lodash_differenceby.htm) `_.differenceBy(array, [values], [iteratee=_.identity])` |
| 6 | [`differenceWith`](/lodash/lodash_differencewith.htm) `_.differenceWith(array, [values], [comparator])` |
| 7 | [`drop`](/lodash/lodash_drop.htm) `_.drop(array, [n=1])` |
| 8 | [`dropRight`](/lodash/lodash_dropright.htm) `_.dropRight(array, [n=1])` |
| 9 | [`dropRightWhile`](/lodash/lodash_droprightwhile.htm) `_.dropRightWhile(array, [predicate=_.identity])` |
| 10 | [`dropWhile`](/lodash/lodash_dropwhile.htm) `_.dropWhile(array, [predicate=_.identity])` |
| 11 | [`fill`](/lodash/lodash_fill.htm) `_.fill(array, value, [start=0], [end=array.length])` |
| 12 | [`findIndex`](/lodash/lodash_findindex.htm) `_.findIndex(array, [predicate=_.identity], [fromIndex=0])` |
| 13 | [`findLastIndex`](/lodash/lodash_findlastindex.htm) `_.findLastIndex(array, [predicate=_.identity], [fromIndex=array.length-1])` |
| 14 | [`flatten`](/lodash/lodash_flatten.htm) `_.flatten(array)` |
| 15 | [`flattenDeep`](/lodash/lodash_flattendeep.htm) `_.flattenDeep(array)` |
| 16 | [`flattenDepth`](/lodash/lodash_flattendepth.htm) `_.flattenDepth(array, [depth=1])` |
| 17 | [`fromPairs`](/lodash/lodash_frompairs.htm) `_.fromPairs(pairs)` |
| 18 | [`head`](/lodash/lodash_head.htm) `_.head(array)` |
| 19 | [`indexOf`](/lodash/lodash_indexof.htm) `_.indexOf(array, value, [fromIndex=0])` |
| 20 | [`initial`](/lodash/lodash_initial.htm) `_.initial(array)` |
| 21 | [`intersection`](/lodash/lodash_intersection.htm) `_.intersection([arrays])` |
| 22 | [`intersectionBy`](/lodash/lodash_intersectionby.htm) `_.intersectionBy([arrays], [iteratee=_.identity])` |
| 23 | [`intersectionWith`](/lodash/lodash_intersectionwith.htm) `_.intersectionWith([arrays], [comparator])` |
| 24 | [`join`](/lodash/lodash_join.htm) `_.join(array, [separator=','])` |
| 25 | [`last`](/lodash/lodash_last.htm) `_.last(array)` |
| 26 | [`lastIndexOf`](/lodash/lodash_lastindexof.htm) `_.lastIndexOf(array, value, [fromIndex=array.length-1])` |
| 27 | [`nth`](/lodash/lodash_nth.htm) `_.nth(array, [n=0])` |
| 28 | [`pull`](/lodash/lodash_pull.htm) `_.pull(array, [values])` |
| 29 | [`pullAll`](/lodash/lodash_pullall.htm) `_.pullAll(array, values)` |
| 30 | [`pullAllBy`](/lodash/lodash_pullallby.htm) `_.pullAllBy(array, values, [iteratee=_.identity])` |
| 31 | [`pullAllWith`](/lodash/lodash_pullallwith.htm) `_.pullAllWith(array, values, [comparator])` |
| 32 | [`pullAt`](/lodash/lodash_pullat.htm) `_.pullAt(array, [indexes])` |
| 33 | [`remove`](/lodash/lodash_remove.htm) `_.remove(array, [predicate=_.identity])` |
| 34 | [`reverse`](/lodash/lodash_reverse.htm) `_.reverse(array)` |
| 35 | [`slice`](/lodash/lodash_slice.htm) `_.slice(array, [start=0], [end=array.length])` |
| 36 | [`sortedIndex`](/lodash/lodash_sortedindex.htm) `_.sortedIndex(array, value)` |
| 37 | [`sortedIndexBy`](/lodash/lodash_sortedindexby.htm) `_.sortedIndexBy(array, value, [iteratee=_.identity])` |
| 38 | [`sortedIndexOf`](/lodash/lodash_sortedindexof.htm) `_.sortedIndexOf(array, value)` |
| 39 | [`sortedLastIndex`](/lodash/lodash_sortedlastindex.htm) `_.sortedLastIndex(array, value)` |
| 40 | [`sortedLastIndexBy`](/lodash/lodash_sortedlastindexby.htm) `_.sortedLastIndexBy(array, value, [iteratee=_.identity])` |
| 41 | [`sortedLastIndexOf`](/lodash/lodash_sortedlastindexof.htm) `_.sortedLastIndexOf(array, value)` |
| 42 | [`sortedUniq`](/lodash/lodash_sorteduniq.htm) `_.sortedUniq(array)` |
| 43 | [`sortedUniqBy`](/lodash/lodash_sorteduniqby.htm) `_.sortedUniqBy(array, [iteratee])` |
| 44 | [`tail`](/lodash/lodash_tail.htm) `_.tail(array)` |
| 45 | [`take`](/lodash/lodash_take.htm) `_.take(array, [n=1])` |
| 46 | [`takeRight`](/lodash/lodash_takeright.htm) `_.takeRight(array, [n=1])` |
| 47 | [`takeRightWhile`](/lodash/lodash_takerightwhile.htm) `_.takeRightWhile(array, [predicate=_.identity])` |
| 48 | [`takeWhile`](/lodash/lodash_takewhile.htm) `_.takeWhile(array, [predicate=_.identity])` |
| 49 | [`union`](/lodash/lodash_union.htm) `_.union([arrays])` |
| 50 | [`unionBy`](/lodash/lodash_unionby.htm) `_.unionBy([arrays], [iteratee=_.identity])` |
| 51 | [`unionWith`](/lodash/lodash_unionwith.htm) `_.unionWith([arrays], [comparator])` |
| 52 | [`uniq`](/lodash/lodash_uniq.htm) `_.uniq(array)` |
| 53 | [`uniqBy`](/lodash/lodash_uniqby.htm) `_.uniqBy(array, [iteratee=_.identity])` |
| 54 | [`uniqWith`](/lodash/lodash_uniqwith.htm) `_.uniqWith(array, [comparator])` |
| 55 | [`unzip`](/lodash/lodash_unzip.htm) `_.unzip(array)` |
| 56 | [`unzipWith`](/lodash/lodash_unzipwith.htm) `_.unzipWith(array, [iteratee=_.identity])` |
| 57 | [`without`](/lodash/lodash_without.htm) `_.without(array, [values])` |
| 58 | [`xor`](/lodash/lodash_xor.htm) `_.xor([arrays])` |
| 59 | [`xorBy`](/lodash/lodash_xorby.htm) `_.xorBy([arrays], [iteratee=_.identity])` |
| 60 | [`xorWith`](/lodash/lodash_xorwith.htm) `_.xorWith([arrays], [comparator])` |
| 61 | [`zip`](/lodash/lodash_zip.htm) `_.zip([arrays])` |
| 62 | [`zipObject`](/lodash/lodash_zipobject.htm) `_.zipObject([props=[]], [values=[]])` |
| 63 | [`zipObjectDeep`](/lodash/lodash_zipobjectdeep.htm) `_.zipObjectDeep([props=[]], [values=[]])` |
| 64 | [`zipWith`](/lodash/lodash_zipwith.htm) `_.zipWith([arrays], [iteratee=_.identity])` |

# Lodash - 收藏

Lodash 有许多易于使用的方法，有助于处理集合。本章详细讨论它们。

Lodash 提供了各种方法来处理集合，如下所示 -

| 先生。 | 方法和语法 |
| --- | --- |
| 1 | [`countBy`](/lodash/lodash_countby.htm)`_.countBy(collection, [iteratee=_.identity])` |
| 2 | [`every`](/lodash/lodash_every.htm)`_.every(collection, [predicate=_.identity])` |
| 3 | [`filter`](/lodash/lodash_filter.htm)`_.filter(collection, [predicate=_.identity])` |
| 4 | [`find`](/lodash/lodash_find.htm)`_.find(collection, [predicate=_.identity], [fromIndex=0])` |
| 5 | [`findLast`](/lodash/lodash_findlast.htm)`_.findLast(collection, [predicate=_.identity], [fromIndex=collection.length-1])` |
| 6 | [`flatMap`](/lodash/lodash_flatmap.htm)`_.flatMap(collection, [iteratee=_.identity])` |
| 7 | [`flatMapDeep`](/lodash/lodash_flatmapdeep.htm)`_.flatMapDeep(collection, [iteratee=_.identity])` |
| 8 | [`flatMapDepth`](/lodash/lodash_flatmapdepth.htm)`_.flatMapDepth(collection, [iteratee=_.identity], [depth=1])` |
| 9 | [`forEach`](/lodash/lodash_foreach.htm)`_.forEach(collection, [iteratee=_.identity])` |
| 10 | [`forEachRight`](/lodash/lodash_foreachright.htm)`_.forEachRight(collection, [iteratee=_.identity])` |
| 11 | [`groupBy`](/lodash/lodash_groupby.htm)`_.groupBy(collection, [iteratee=_.identity])` |
| 12 | [`includes`](/lodash/lodash_includes.htm)`_.includes(collection, value, [fromIndex=0])` |
| 13 | [`invokeMap`](/lodash/lodash_invokemap.htm)`_.invokeMap(collection, path, [args])` |
| 14 | [`keyBy`](/lodash/lodash_keyby.htm)`_.keyBy(collection, [iteratee=_.identity])` |
| 15 | [`map`](/lodash/lodash_map.htm)`_.map(collection, [iteratee=_.identity])` |
| 16 | [`orderBy`](/lodash/lodash_orderby.htm)`_.orderBy(collection, [iteratees=[_.identity]], [orders])` |
| 17 | [`partition`](/lodash/lodash_partition.htm)`_.partition(collection, [predicate=_.identity])` |
| 18 | [`reduce`](/lodash/lodash_reduce.htm)`_.reduce(collection, [iteratee=_.identity], [accumulator])` |
| 19 | [`reduceRight`](/lodash/lodash_reduceright.htm)`_.reduceRight(collection, [iteratee=_.identity], [accumulator])` |
| 20 | [`reject`](/lodash/lodash_reject.htm)`_.reject(collection, [predicate=_.identity])` |
| 21 | [`sample`](/lodash/lodash_sample.htm)`_.sample(collection)` |
| 22 | [`sampleSize`](/lodash/lodash_samplesize.htm)`_.sampleSize(collection, [n=1])` |
| 23 | [`shuffle`](/lodash/lodash_shuffle.htm)`_.shuffle(collection)` |
| 24 | [`size`](/lodash/lodash_size.htm)`_.size(collection)` |
| 25 | [`some`](/lodash/lodash_some.htm)`_.some(collection, [predicate=_.identity])` |
| 26 | [`sortBy`](/lodash/lodash_sortby.htm)`_.sortBy(collection, [iteratees=[_.identity]])` |

# Lodash - 日期

Lodash 提供了 `now` 函数来获取当前时间（以毫秒为单位）。

## 句法

```
_.now()
```

获取自 Unix 纪元（1970 年 1 月 1 日 00:00:00 UTC）以来经过的毫秒数的时间戳。

## 输出

*   `(number)` - 返回时间戳。

## 例子

```
var _ = require('lodash');
var result = _.now();
console.log(result);
```

将上述程序保存在 `tester.js` 中。运行以下命令来执行该程序。

## 命令

```
>node tester.js
```

## 输出

```

```

# Lodash - 函数

Lodash 有许多易于使用的方法，有助于创建和处理函数。本章详细讨论它们。

Lodash 提供了各种方法来处理函数，如下所示 -

| 先生。 | 方法和语法 |
| --- | --- |
| 1 | [`ary`](/lodash/lodash_ary.htm)`_.ary(func, [n=func.length])` |
| 2 | [`before`](/lodash/lodash_before.htm)`_.before(n, func)` |
| 3 | [`bind`](/lodash/lodash_bind.htm)`_.bind(func, thisArg, [partials])` |
| 4 | [`bindKey`](/lodash/lodash_bindkey.htm)`_.bindKey(object, key, [partials])` |
| 5 | [`curry`](/lodash/lodash_curry.htm)`_.curry(func, [arity=func.length])` |
| 6 | [`curryRight`](/lodash/lodash_curryright.htm)`_.curryRight(func, [arity=func.length])` |
| 7 | [`delay`](/lodash/lodash_delay.htm)`_.delay(func, wait, [args])` |
| 8 | [`flip`](/lodash/lodash_flip.htm)`_.flip(func)` |
| 9 | [`memoize`](/lodash/lodash_memoize.htm)`_.memoize(func, [resolver])` |
| 10 | [`negate`](/lodash/lodash_negate.htm)`_.negate(predicate)` |
| 11 | [`once`](/lodash/lodash_once.htm)`_.once(func)` |
| 12 | [`overArgs`](/lodash/lodash_overargs.htm)`_.overArgs(func, [transforms=[_.identity]])` |
| 13 | [`partial`](/lodash/lodash_partial.htm)`_.partial(func, [partials])` |
| 14 | [`partialRight`](/lodash/lodash_partialright.htm)`_.partialRight(func, [partials])` |
| 15 | [`rearg`](/lodash/lodash_rearg.htm)`_.rearg(func, indexes)` |
| 16 | [`rest`](/lodash/lodash_rest.htm)`_.rest(func, [start=func.length-1])` |
| 17 | [`spread`](/lodash/lodash_spread.htm)`_.spread(func, [start=0])` |
| 18 | [`unary`](/lodash/lodash_unary.htm)`_.unary(func)` |
| 19 | [`wrap`](/lodash/lodash_wrap.htm)`_.wrap(value, [wrapper=identity])` |

# Lodash - 通用

Lodash 有许多易于使用的通用方法。本章详细讨论它们。

Lodash 提供了各种通用方法，如下所示 -

| 先生。 | 方法和语法 |
| --- | --- |
| 1 | [`castArray`](/lodash/lodash_castarray.htm)`_.castArray(value)` |
| 2 | [`clone`](/lodash/lodash_clone.htm)`_.clone(value)` |
| 3 | [`cloneDeep`](/lodash/lodash_clonedeep.htm)`_.cloneDeep(value)` |
| 4 | [`conformsTo`](/lodash/lodash_confirmto.htm)`_.conformsTo(object, source)` |
| 5 | [`eq`](/lodash/lodash_eq.htm)`_.eq(value, other)` |
| 6 | [`gt`](/lodash/lodash_gt.htm)`_.gt(value, other)` |
| 7 | [`gte`](/lodash/lodash_gte.htm)`_.gte(value, other)` |
| 8 | [`isArguments`](/lodash/lodash_isarguments.htm)`_.isArguments(value)` |
| 9 | [`isArray`](/lodash/lodash_isarray.htm)`_.isArray(value)` |
| 10 | [`isArrayBuffer`](/lodash/lodash_isarraybuffer.htm)`_.isArrayBuffer(value)` |
| 11 | [`isArrayLike`](/lodash/lodash_isarraylike.htm)`_.isArrayLike(value)` |
| 12 | [`isArrayLikeObject`](/lodash/lodash_isarraylikeobject.htm)`_.isArrayLikeObject(value)` |
| 13 | [`isBoolean`](/lodash/lodash_isboolean.htm)`_.isBoolean(value)` |
| 14 | [`isBuffer`](/lodash/lodash_isbuffer.htm)`_.isBuffer(value)` |
| 15 | [`isDate`](/lodash/lodash_isdate.htm)`_.isDate(value)` |
| 16 | [`isEmpty`](/lodash/lodash_isempty.htm)`_.isEmpty(value)` |
| 17 | [`isEqual`](/lodash/lodash_isequal.htm)`_.isEqual(value, other)` |
| 18 | [`isEqualWith`](/lodash/lodash_isequalwith.htm)`_.isEqualWith(value, other, [customizer])` |
| 19 | [`isError`](/lodash/lodash_iserror.htm)`_.isError(value)` |
| 20 | [`isFinite`](/lodash/lodash_isfinite.htm)`_.isFinite(value)` |
| 21 | [`isFunction`](/lodash/lodash_isfunction.htm)`_.isFunction(value)` |
| 22 | [`isInteger`](/lodash/lodash_isinteger.htm)`_.isInteger(value)` |
| 23 | [`isLength`](/lodash/lodash_islength.htm)`_.isLength(value)` |
| 24 | [`isMap`](/lodash/lodash_ismap.htm)`_.isMap(value)` |
| 25 | [`isMatch`](/lodash/lodash_ismatch.htm)`_.isMatch(object, source)` |
| 26 | [`isMatchWith`](/lodash/lodash_ismatchwith.htm)`_.isMatchWith(object, source, [customizer])` |
| 27 | [`isNaN`](/lodash/lodash_isnan.htm)`_.isNaN(value)` |
| 28 | [`isNative`](/lodash/lodash_isnative.htm)`_.isNative(value)` |
| 29 | [`isNil`](/lodash/lodash_isnil.htm)`_.isNil(value)` |
| 30 | [`isNull`](/lodash/lodash_isnull.htm)`_.isNull(value)` |
| 31 | [`isNumber`](/lodash/lodash_isnumber.htm)`_.isNumber(value)` |
| 32 | [`isObject`](/lodash/lodash_isobject.htm)`_.isObject(value)` |
| 33 | [`isObjectLike`](/lodash/lodash_isobjectlike.htm)`_.isObjectLike(value)` |
| 34 | [`isPlainObject`](/lodash/lodash_isplainobject.htm)`_.isPlainObject(value)` |
| 35 | [`isRegExp`](/lodash/lodash_isregexp.htm)`_.isRegExp(value)` |
| 36 | [`isSafeInteger`](/lodash/lodash_issafeinteger.htm)`_.isSafeInteger(value)` |
| 37 | [`isSet`](/lodash/lodash_isset.htm)`_.isSet(value)` |
| 38 | [`isString`](/lodash/lodash_isstring.htm)`_.isString(value)` |
| 39 | [`isSymbol`](/lodash/lodash_issymbol.htm)`_.isSymbol(value)` |
| 40 | [`isTypedArray`](/lodash/lodash_istypedarray.htm)`_.isTypedArray(value)` |
| 41 | [`isUndefined`](/lodash/lodash_isundefined.htm)`_.isUndefined(value)` |
| 42 | [`isWeakMap`](/lodash/lodash_isweakmap.htm)`_.isWeakMap(value)` |
| 43 | [`isWeakSet`](/lodash/lodash_isweakset.htm)`_.isWeakSet(value)` |
| 44 | [`lt`](/lodash/lodash_lt.htm)`_.lt(value, other)` |
| 45 | [`lte`](/lodash/lodash_lte.htm)`_.lte(value, other)` |
| 46 | [`toArray`](/lodash/lodash_toarray.htm)`_.toArray(value)` |
| 47 | [`toFinite`](/lodash/lodash_tofinite.htm)`_.toFinite(value)` |
| 48 | [`toInteger`](/lodash/lodash_tointeger.htm)`_.toInteger(value)` |
| 49 | [`toLength`](/lodash/lodash_tolength.htm)`_.toLength(value)` |
| 50 | [`toNumber`](/lodash/lodash_tonumber.htm)`_.toNumber(value)` |
| 51 | [`toPlainObject`](/lodash/lodash_toplainobject.htm)`_.toPlainObject(value)` |
| 52 | [`toSafeInteger`](/lodash/lodash_tosafeinteger.htm)`_.toSafeInteger(value)` |
| 53 | `_.toString(value)` |

# Lodash - 数学

Lodash 有许多易于使用的数学相关方法。本章详细讨论它们。

Lodash 提供了各种与数学相关的方法，如下所示 -

| 先生。 | 方法和语法 |
| --- | --- |
| 1 | [`add`](/lodash/lodash_add.htm)`_.add(augend, addend)` |
| 2 | [`ceil`](/lodash/lodash_ceil.htm)`_.ceil(number, [precision=0])` |
| 3 | [`divide`](/lodash/lodash_divide.htm)`_.divide(dividend, divisor)` |
| 4 | [`floor`](/lodash/lodash_floor.htm)`_.floor(number, [precision=0])` |
| 5 | [`max`](/lodash/lodash_max.htm)`_.max(array)` |
| 6 | [`maxBy`](/lodash/lodash_maxby.htm)`_.maxBy(array, [iteratee=_.identity])` |
| 7 | [`mean`](/lodash/lodash_mean.htm)`_.mean(array)` |
| 8 | [`meanBy`](/lodash/lodash_meanby.htm)`_.meanBy(array, [iteratee=_.identity])` |
| 9 | [`min`](/lodash/lodash_min.htm)`_.min(array)` |
| 10 | [`minBy`](/lodash/lodash_minby.htm)`_.minBy(array, [iteratee=_.identity])` |
| 11 | [`multiply`](/lodash/lodash_multiply.htm)`_.multiply(multiplier, multiplicand)` |
| 12 | [`round`](/lodash/lodash_round.htm)`_.round(number, [precision=0])` |
| 13 | [`subtract`](/lodash/lodash_subtract.htm)`_.subtract(minuend, subtrahend)` |
| 14 | [`sum`](/lodash/lodash_sum.htm)`_.sum(array)` |
| 15 | [`sumBy`](/lodash/lodash_sumby.htm)`_.sumBy(array, [iteratee=_.identity])` |

# Lodash - 数字

Lodash 有许多易于使用的与 Number 相关的方法。本章详细讨论它们。

Lodash 提供了各种与数字相关的方法，如下所示：

| 先生。 | 方法和语法 |
| --- | --- |
| 1 | [`_.clamp(数字, [下], 上)`](/lodash/lodash_clamp.htm) |
| 2 | [`_.inRange(数字, [开始=0], 结束)`](/lodash/lodash_inrange.htm) |
| 3 | [`_.random([下=0], [上=1], [浮动])`](/lodash/lodash_random.htm) |

# Lodash - 对象

Lodash 有许多易于使用的与对象相关的方法。本章详细讨论它们。

Lodash 提供了各种与对象相关的方法，如下所示：

| 先生。 | 方法和语法 |
| --- | --- |
| 1 | [`_.assign（对象，[来源]）`](/lodash/lodash_assign.htm) |
| 2 | [`_.assignIn(对象，[来源])`](/lodash/lodash_assignin.htm) |
| 3 | [`_.assignInWith(对象, 来源, [定制器])`](/lodash/lodash_assigninwith.htm) |
| 4 | [`_.assignWith(对象, 来源, [定制器])`](/lodash/lodash_assignwith.htm) |
| 5 | [`_.at(对象，[路径])`](/lodash/lodash_at.htm) |
| 6 | [`_.create(原型，[属性])`](/lodash/lodash_create.htm) |
| 7 | [`_.defaults(对象, [来源])`](/lodash/lodash_defaults.htm) |
| 8 | [`_.defaultsDeep(对象, [来源])`](/lodash/lodash_defaultsdeep.htm) |
| 9 | [`_.findKey(对象, [谓词=_.identity])`](/lodash/lodash_findkey.htm) |
| 10 | [`_.findLastKey(对象, [谓词=_.identity])`](/lodash/lodash_findlastkey.htm) |
| 11 | [`_.forIn(对象, [iteratee=_.identity])`](/lodash/lodash_forin.htm) |
| 12 | [`_.forInRight(对象, [iteratee=_.identity])`](/lodash/lodash_forinright.htm) |
| 13 | [`_.forOwn(对象, [iteratee=_.identity])`](/lodash/lodash_forown.htm) |
| 14 | [`_.forOwnRight(对象, [iteratee=_.identity])`](/lodash/lodash_forownright.htm) |
| 15 | [`_.functions（对象）`](/lodash/lodash_functions.htm) |
| 16 | [`_.functionsIn(对象)`](/lodash/lodash_functionsin.htm) |
| 17 | [`_.get(对象, 路径, [默认值])`](/lodash/lodash_get.htm) |
| 18 | [`_.has(对象，路径)`](/lodash/lodash_has.htm) |
| 19 | [`_.hasIn(对象，路径)`](/lodash/lodash_hasin.htm) |
| 20 | [`_.invert(对象)`](/lodash/lodash_invert.htm) |
| 21 | [`_.invertBy(对象, [iteratee=_.identity])`](/lodash/lodash_invertby.htm) |
| 22 | [`_.invoke（对象，路径，[args]）`](/lodash/lodash_invoke.htm) |
| 23 | [`_.keys(对象)`](/lodash/lodash_keys.htm) |
| 24 | [`_.keysIn(对象)`](/lodash/lodash_keysin.htm) |
| 25 | [`_.mapKeys(对象, [iteratee=_.identity])`](/lodash/lodash_mapkeys.htm) |
| 26 | [`_.mapValues(对象, [iteratee=_.identity])`](/lodash/lodash_mapvalues.htm) |
| 27 | [`_.merge(对象，[来源])`](/lodash/lodash_merge.htm) |
| 28 | [`_.mergeWith(对象、源、定制器)`](/lodash/lodash_mergewith.htm) |
| 29 | [`_.省略（对象，[路径]）`](/lodash/lodash_omit.htm) |
| 30 | [`_.omitBy(对象, [谓词=_.identity])`](/lodash/lodash_omitby.htm) |
| 31 | [`_.pick(对象，[路径])`](/lodash/lodash_pick.htm) |
| 32 | [`_.pickBy(对象, [谓词=_.identity])`](/lodash/lodash_pickby.htm) |
| 33 | [`_.结果（对象，路径，[默认值]）`](/lodash/lodash_result.htm) |
| 34 | [`_.set(对象、路径、值)`](/lodash/lodash_set.htm) |
| 35 | [`_.setWith(对象、路径、值、[定制器])`](/lodash/lodash_setwith.htm) |
| 36 | [`_.toPairs(对象)`](/lodash/lodash_topairs.htm) |
| 37 | [`_.toPairsIn(对象)`](/lodash/lodash_topairsin.htm) |
| 38 | [`_.transform(对象, [iteratee=_.identity], [累加器])`](/lodash/lodash_transform.htm) |
| 39 | [`_.unset(对象，路径)`](/lodash/lodash_unset.htm) |
| 40 | [`_.update(对象、路径、更新程序)`](/lodash/lodash_update.htm) |
| 41 | [`_.updateWith(对象、路径、更新程序、[定制程​​序])`](/lodash/lodash_updatewith.htm) |
| 42 | [`_.values(对象)`](/lodash/lodash_values.htm) |
| 43 | [`_.valuesIn(对象)`](/lodash/lodash_valuesin.htm) |

# Lodash - 序列

Lodash 有许多易于使用的 Sequence 相关方法。本章详细讨论它们。

Lodash 提供了各种与序列相关的方法，如下所示：

| 先生。 | 方法和语法 |
| --- | --- |
| 1 | [`_.链（值）`](/lodash/lodash_chain.htm) |
| 2 | [`_.tap(值, 拦截器)`](/lodash/lodash_tap.htm) |
| 3 | [`_.thru(值, 拦截器)`](/lodash/lodash_thru.htm) |
| 4 | [`_.prototype[Symbol.iterator]()`](/lodash/lodash_prototype_iterator.htm) |
| 5 | [`_.prototype.at([路径])`](/lodash/lodash_prototype_at.htm) |
| 6 | [`_.prototype.chain()`](/lodash/lodash_prototype_chain.htm) |
| 7 | [`_.prototype.commit()`](/lodash/lodash_prototype_commit.htm) |
| 8 | [`_.prototype.next()`](/lodash/lodash_prototype_next.htm) |
| 9 | [`_.prototype.plant(值)`](/lodash/lodash_prototype_plant.htm) |
| 10 | [`_.prototype.reverse()`](/lodash/lodash_prototype_reverse.htm) |
| 11 | [`_.prototype.value()`](/lodash/lodash_prototype_value.htm) |

# Lodash - 字符串

Lodash 有许多易于使用的字符串操作方法。本章详细讨论它们。

Lodash 提供了各种与字符串相关的方法，如下所示：

| 先生。 | 方法和语法 |
| --- | --- |
| 1 | [`_.camelCase([字符串=''])`](/lodash/lodash_camelcase.htm) |
| 2 | [`_.大写([字符串=''])`](/lodash/lodash_capitalize.htm) |
| 3 | [`_.去毛刺([字符串=''])`](/lodash/lodash_deburr.htm) |
| 4 | [`_.endsWith([string=''], [target], [position=string.length])`](/lodash/lodash_endswith.htm) |
| 5 | [`_.escape([字符串=''])`](/lodash/lodash_escape.htm) |
| 6 | [`_.escapeRegExp([字符串=''])`](/lodash/lodash_escaperegexp.htm) |
| 7 | [`_.kebabCase([字符串=''])`](/lodash/lodash_kebabcase.htm) |
| 8 | [`_.lowerCase([字符串=''])`](/lodash/lodash_lowercase.htm) |
| 9 | [`_.lowerFirst([字符串=''])`](/lodash/lodash_lowerfirst.htm) |
| 10 | [`_.pad([字符串=''],[长度=0],[字符=''])`](/lodash/lodash_pad.htm) |
| 11 | [`_.padEnd([字符串=''], [长度=0], [字符=' '])`](/lodash/lodash_padend.htm) |
| 12 | [`_.padStart([字符串=''], [长度=0], [字符=' '])`](/lodash/lodash_padstart.htm) |
| 13 | [`_.parseInt(字符串, [基数=10])`](/lodash/lodash_parseint.htm) |
| 14 | [`_.repeat([字符串=''], [n=1])`](/lodash/lodash_repeat.htm) |
| 15 | [`_.replace([string=''], 模式, 替换)`](/lodash/lodash_replace.htm) |
| 16 | [`_.snakeCase([字符串=''])`](/lodash/lodash_snakecase.htm) |
| 17 | [`_.split([字符串=''], 分隔符, [限制])`](/lodash/lodash_split.htm) |
| 18 | [`_.startCase([字符串=''])`](/lodash/lodash_startcase.htm) |
| 19 | [`_.startsWith([字符串=''], [目标], [位置=0])`](/lodash/lodash_startswith.htm) |
| 20 | [`_.template([字符串=''], [选项={}])`](/lodash/lodash_template.htm) |
| 21 | [`_.toLower([字符串=''])`](/lodash/lodash_tolower.htm) |
| 22 | [`_.toUpper([字符串=''])`](/lodash/lodash_toupper.htm) |
| 23 | [`_.trim([字符串=''], [字符=空白])`](/lodash/lodash_trim.htm) |
| 24 | [`_.trimEnd([字符串=''], [字符=空白])`](/lodash/lodash_trimend.htm) |
| 25 | [`_.trimStart([字符串=''], [字符=空白])`](/lodash/lodash_trimstart.htm) |
| 26 | [`_.truncate([字符串=''], [选项={}])`](/lodash/lodash_truncate.htm) |
| 27 | [`_.unescape([字符串=''])`](/lodash/lodash_unescape.htm) |
| 28 | [`_.upperCase([字符串=''])`](/lodash/lodash_uppercase.htm) |
| 29 | [`_.upperFirst([字符串=''])`](/lodash/lodash_upperfirst.htm) |
| 30 | [`_.words([字符串=''], [模式])`](/lodash/lodash_words.htm) |

# Lodash - 实用程序

Lodash 有许多易于使用的实用方法。本章详细讨论它们。

Lodash 提供了各种实用方法，如下所列：

| 序号 | 方法和语法 |
| :--- | :--- |
| 1 | [`_.cond(pairs)`](/lodash/lodash_cond.htm) |
| 2 | [`_.conforms(source)`](/lodash/lodash_conforms.htm) |
| 3 | [`_.constant(value)`](/lodash/lodash_constant.htm) |
| 4 | [`_.defaultTo(value, defaultValue)`](/lodash/lodash_defaultto.htm) |
| 5 | [`_.flow([funcs])`](/lodash/lodash_flow.htm) |
| 6 | [`_.flowRight([funcs])`](/lodash/lodash_flowright.htm) |
| 7 | [`_.identity(value)`](/lodash/lodash_identity.htm) |
| 8 | [`_.iteratee([func=_.identity])`](/lodash/lodash_iteratee.htm) |
| 9 | [`_.matches(source)`](/lodash/lodash_matches.htm) |
| 10 | [`_.matchesProperty(path, srcValue)`](/lodash/lodash_matchesproperty.htm) |
| 11 | [`_.method(path, [args])`](/lodash/lodash_method.htm) |
| 12 | [`_.methodOf(object, [args])`](/lodash/lodash_methodof.htm) |
| 13 | [`_.mixin([object=lodash], source, [options={}])`](/lodash/lodash_mixin.htm) |
| 14 | [`_.noConflict()`](/lodash/lodash_noconflict.htm) |
| 15 | [`_.noop()`](/lodash/lodash_noop.htm) |
| 16 | [`_.nthArg([n=0])`](/lodash/lodash_ntharg.htm) |
| 17 | [`_.over([iteratees=[_.identity]])`](/lodash/lodash_over.htm) |
| 18 | [`_.overEvery([predicates=[_.identity]])`](/lodash/lodash_oversome.htm) |
| 19 | [`_.overSome([predicates=[_.identity]])`](/lodash/lodash_oversome.htm) |
| 20 | [`_.property(path)`](/lodash/lodash_property.htm) |
| 21 | [`_.propertyOf(object)`](/lodash/lodash_propertyof.htm) |
| 22 | [`_.range([start=0], end, [step=1])`](/lodash/lodash_range.htm) |
| 23 | [`_.rangeRight([start=0], end, [step=1])`](/lodash/lodash_rangeright.htm) |
| 24 | [`_.runInContext([context=root])`](/lodash/lodash_runincontext.htm) |
| 25 | [`_.stubArray()`](/lodash/lodash_stubarray.htm) |
| 26 | [`_.stubFalse()`](/lodash/lodash_stubfalse.htm) |
| 27 | [`_.stubObject()`](/lodash/lodash_stubobject.htm) |
| 28 | [`_.stubString()`](/lodash/lodash_stubstring.htm) |
| 29 | [`_.stubTrue()`](/lodash/lodash_stubtrue.htm) |
| 30 | [`_.times(n, [iteratee=_.identity])`](/lodash/lodash_times.htm) |
| 31 | [`_.toPath(value)`](/lodash/lodash_topath.htm) |
| 32 | [`_.uniqueId([prefix=''])`](/lodash/lodash_uniqueid.htm) |

## Lodash - 属性

本章详细讨论 lodash 属性。

| 序号 | 属性和语法 |
| :--- | :--- |
| 1 | `_.VERSION` - (string): 语义版本号。 |
| 2 | `_.templateSettings` - (object): 默认情况下，lodash 使用的模板分隔符类似于嵌入式 Ruby (ERB) 以及 ES2015 模板字符串中的分隔符。更改以下模板设置以使用替代分隔符。 |
| 3 | `_.templateSettings.escape` - (RegExp): 用于检测要进行 HTML 转义的数据属性值。 |
| 4 | `_.templateSettings.evaluate` - (RegExp): 用于检测要评估的代码。 |
| 5 | `_.templateSettings.imports` - (object): 用于将变量导入到已编译的模板中。 |
| 6 | `_.templateSettings.interpolate` - (RegExp): 用于检测要注入的数据属性值。 |
| 7 | `_.templateSettings.variable` - (string): 用于引用模板文本中的数据对象。 |

## Lodash - 方法

本章详细讨论 lodash 方法。

| 序号 | 方法和语法 |
| :--- | :--- |
| 1 | `_.VERSION` - (string): 语义版本号。 |
| 2 | `_.templateSettings` - (object): 默认情况下，lodash 使用的模板分隔符类似于嵌入式 Ruby (ERB) 以及 ES2015 模板字符串中的分隔符。更改以下模板设置以使用替代分隔符。 |
| 3 | `_.templateSettings.escape` - (RegExp): 用于检测要进行 HTML 转义的数据属性值。 |
| 4 | `_.templateSettings.evaluate` - (RegExp): 用于检测要评估的代码。 |
| 5 | `_.templateSettings.imports` - (object): 用于将变量导入到已编译的模板中。 |
| 6 | `_.templateSettings.interpolate` - (RegExp): 用于检测要注入的数据属性值。 |
| 7 | `_.templateSettings.variable` - (string): 用于引用模板文本中的数据对象。 |