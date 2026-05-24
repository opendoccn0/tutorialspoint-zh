# Lodash - 快速指南

* * *

# Lodash - 概述

Lodash 是一个流行的基于 javascript 的库，它提供了 200 多个函数来促进 Web 开发。它提供了辅助函数，如映射、过滤器、调用以及函数绑定、JavaScript 模板、深度相等检查、创建索引等。Lodash 可以直接在浏览器中使用，也可以与 Node.js 一起使用。

使用 JavaScript 处理对象可能非常具有挑战性，特别是当您需要对它们进行大量操作时。Lodash 具有许多功能，可以简化您处理对象的工作。

Lodash 是一个开源项目，您可以轻松地为库做出贡献并以插件的形式添加功能，并使其在 GitHub 和 Node.js 中可用。

## 特征

让我们详细了解 Lodash 提供的所有重要功能 -

### 收藏

Lodash 为集合提供了各种函数，例如 every、map、reduce，用于对集合的每个项目应用操作。它提供了像 groupBy、countBy、max、min 这样的方法来处理集合并简化大量任务。

### 数组

Lodash 为数组提供了各种函数，例如迭代和处理数组，如first、initial、lastIndexOf、intersection、difference 等。

### 功能

Lodash提供了bind、delay、before、after等功能。

### 对象

Lodash 提供了操作对象、映射对象和比较对象的函数。例如，键、值、extends、extendsOwn、isEqual、isEmpty 等。

### 公用事业

Lodash 提供了各种实用方法，例如 noConflict、random、iteratee、escape 等。

### 链接

Lodash 提供了链接方法，例如 chain、value。

在后续章节中，我们将介绍 Lodash 的重要功能

# Lodash - 环境设置

在本章中，您将详细了解如何在本地计算机上设置 Lodash 的工作环境。在开始使用 Lodash 之前，您需要有权访问该库。您可以通过以下任何方法访问其文件 -

## 方法一：在浏览器中使用Lodash文件

在这种方法中，我们需要从其官方网站获取 Lodash 文件，并直接在浏览器中使用它。

### 步骤1

第一步，访问 Lodash 的官方网站[https://lodash.com/](https://lodash.com/)。

请注意，有一个可用的下载选项，它为您提供最新的 lodash.min.js 文件[CDN 副本](https://www.jsdelivr.com/projects/lodash)。单击链接并选择 lodash.min.js 的最新链接。

### 第2步

现在，在**script**标签中包含**lodash.min.js**并开始使用 Lodash。为此，您可以使用下面给出的代码 -

 **```
<script type = "text/JavaScript" 
   src = "https://cdn.jsdelivr.net/npm/lodash@4.17.20/lodash.min.js">
</script>

```

这里给出一个工作示例及其输出，以便更好地理解 -

### 例子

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

### 输出

[/lodash/src/lodash_inside_script_tag.htm](/lodash/src/lodash_inside_script_tag.htm)

## 方法2：使用Node.js

如果您选择此方法，请确保您的系统上安装了**Node.js**和**npm**。您可以使用以下命令来安装 Lodash -

```
npm install lodash

```

Lodash 安装成功后，您可以观察到以下输出 -

```
+ lodash@4.17.20
added 1 package from 2 contributors and audited 1 package in 2.54s
found 0 vulnerabilities

```

现在，要测试 Lodash 是否可以与 Node.js 一起正常工作，请创建文件 tester.js 并向其中添加以下代码 -

```
var _ = require('lodash');
var numbers = [1, 2, 3, 4];
var listOfNumbers = '';
_.each(numbers, function(x) { listOfNumbers += x + ' ' });
console.log(listOfNumbers);

```

将上述程序保存在**tester.js**中。以下命令用于编译和执行该程序。

### 命令

```
\>node tester.js

```

### 输出

```
1 2 3 4

```

# Lodash - 数组

Lodash 有许多易于使用的方法，有助于处理数组。本章详细讨论它们。

Lodash 提供了各种处理数组的方法，如下所示：

| 先生。 | 方法和语法 |
| 1 | [块](/lodash/lodash_chunk.htm)_.chunk(数组，[大小=1]) |
| 2 | [袖珍的](/lodash/lodash_compact.htm)_.紧凑（数组） |
| 3 | [连接](/lodash/lodash_concat.htm)_.concat(数组，[值]) |
| 4 | [不同之处](/lodash/lodash_difference.htm)_.difference(数组, [值]) |
| 5 | [差异由](/lodash/lodash_differenceby.htm)_.differenceBy(数组，[值]，[iteratee=_.identity]) |
| 6 | [差异与](/lodash/lodash_differencewith.htm)_.differenceWith(数组，[值]，[比较器]) |
| 7 | [降低](/lodash/lodash_drop.htm)_.drop(数组，[n=1]) |
| 8 | [向右下降](/lodash/lodash_dropright.htm)_.dropRight(数组，[n=1]) |
| 9 | [向右下降](/lodash/lodash_droprightwhile.htm)_.dropRightWhile(数组，[谓词=_.identity]) |
| 10 | [下降时](/lodash/lodash_dropwhile.htm)_.dropWhile(数组，[谓词=_.identity]) |
| 11 | [充满](/lodash/lodash_fill.htm)_.fill(数组，值，[开始=0]，[结束=数组.长度]) |
| 12 | [查找索引](/lodash/lodash_findindex.htm)_.findIndex(数组，[谓词=_.identity]，[fromIndex=0]) |
| 13 | [查找最后一个索引](/lodash/lodash_findlastindex.htm)_.findLastIndex(array, [predicate=_.identity], [fromIndex=array.length-1]) |
| 14 | [压扁](/lodash/lodash_flatten.htm)_.展平（数组） |
| 15 | [压平深](/lodash/lodash_flattendeep.htm)_.flattenDeep(数组) |
| 16 | [展平深度](/lodash/lodash_flattendepth.htm)_.flattenDepth(数组，[深度=1]) |
| 17 号 | [来自对](/lodash/lodash_frompairs.htm)_.fromPairs(对) |
| 18 | [头](/lodash/lodash_head.htm)_.head(数组) |
| 19 | [指数](/lodash/lodash_indexof.htm)_.indexOf(数组，值，[fromIndex=0]) |
| 20 | [最初的](/lodash/lodash_initial.htm)_.initial(数组) |
| 21 | [路口](/lodash/lodash_intersection.htm)_.intersection([数组]) |
| 22 | [交叉点](/lodash/lodash_intersectionby.htm)_.intersectionBy([数组], [iteratee=_.identity]) |
| 23 | [与交集](/lodash/lodash_intersectionwith.htm)_.intersectionWith([数组], [比较器]) |
| 24 | [加入](/lodash/lodash_join.htm)_.join(数组, [分隔符=',']) |
| 25 | [最后的](/lodash/lodash_last.htm)_.last(数组) |
| 26 | [最后一个索引](/lodash/lodash_lastindexof.htm)_.lastIndexOf(数组，值，[fromIndex=array.length-1]) |
| 27 | [第n个](/lodash/lodash_nth.htm)_.nth(数组, [n=0]) |
| 28 | [拉](/lodash/lodash_pull.htm)_.pull(数组，[值]) |
| 29 | [拉全部](/lodash/lodash_pullall.htm)_.pullAll(数组，值) |
| 30 | [全部拉取](/lodash/lodash_pullallby.htm)_.pullAllBy(数组，值，[iteratee=_.identity]) |
| 31 | [全部拉动](/lodash/lodash_pullallwith.htm)_.pullAllWith(数组，值，[比较器]) |
| 32 | [拉动](/lodash/lodash_pullat.htm)_.pullAt(数组, [索引]) |
| 33 | [消除](/lodash/lodash_remove.htm)_.remove(数组，[谓词=_.identity]) |
| 34 | [撤销](/lodash/lodash_reverse.htm)_.reverse(数组) |
| 35 | [片](/lodash/lodash_slice.htm)_.slice(数组, [start=0], [end=array.length]) |
| 36 | [排序索引](/lodash/lodash_sortedindex.htm)_.sortedIndex（数组，值） |
| 37 | [排序索引依据](/lodash/lodash_sortedindexby.htm)_.sortedIndexBy(数组，值，[iteratee=_.identity]) |
| 38 | [排序索引](/lodash/lodash_sortedindexof.htm)_.sortedIndexOf(数组，值) |
| 39 | [排序后的索引](/lodash/lodash_sortedlastindex.htm)_.sortedLastIndex（数组，值） |
| 40 | [最后索引排序依据](/lodash/lodash_sortedlastindexby.htm)_.sortedLastIndexBy(数组，值，[iteratee=_.identity]) |
| 41 | [最后排序的索引](/lodash/lodash_sortedlastindexof.htm)_.sortedLastIndexOf(数组，值) |
| 42 | [排序唯一性](/lodash/lodash_sorteduniq.htm)_.sortedUniq(数组) |
| 43 | [排序唯一依据](/lodash/lodash_sorteduniqby.htm)_.sortedUniqBy(数组, [iteratee]) |
| 44 | [尾巴](/lodash/lodash_tail.htm)_.tail(数组) |
| 45 | [拿](/lodash/lodash_take.htm)_.take(数组，[n=1]) |
| 46 | [右转](/lodash/lodash_takeright.htm)_.takeRight(数组，[n=1]) |
| 47 | [向右走](/lodash/lodash_takerightwhile.htm)_.takeRightWhile(数组，[谓词=_.identity]) |
| 48 | [采取同时](/lodash/lodash_takewhile.htm)_.takeWhile(数组，[谓词=_.identity]) |
| 49 | [联盟](/lodash/lodash_union.htm)_.union([数组]) |
| 50 | [联合者](/lodash/lodash_unionby.htm)_.unionBy([数组], [iteratee=_.identity]) |
| 51 | [并与](/lodash/lodash_unionwith.htm)_.unionWith([数组], [比较器]) |
| 52 | [独特的](/lodash/lodash_uniq.htm)_.uniq(数组) |
| 53 | [唯一性](/lodash/lodash_uniqby.htm)_.uniqBy(数组, [iteratee=_.identity]) |
| 54 | [独特的](/lodash/lodash_uniqwith.htm)_.uniqWith(数组，[比较器]) |
| 55 | [解压](/lodash/lodash_unzip.htm)_.unzip(数组) |
| 56 | [解压缩](/lodash/lodash_unzipwith.htm)_.unzipWith(数组, [iteratee=_.identity]) |
| 57 | [没有](/lodash/lodash_without.htm)_.without(数组, [值]) |
| 58 | [异或](/lodash/lodash_xor.htm)_.xor([数组]) |
| 59 | [异或](/lodash/lodash_xorby.htm)_.xorBy([数组], [iteratee=_.identity]) |
| 60 | [异或与](/lodash/lodash_xorwith.htm)_.xorWith([数组], [比较器]) |
| 61 | [压缩](/lodash/lodash_zip.htm)_.zip([数组]) |
| 62 | [zip对象](/lodash/lodash_zipobject.htm)_.zipObject([属性=[]],[值=[]]) |
| 63 | [zip对象深](/lodash/lodash_zipobjectdeep.htm)_.zipObjectDeep([props=[]], [values=[]]) |
| 64 | [zipWith](/lodash/lodash_zipwith.htm)_.zipWith([数组], [iteratee=_.identity]) |

# Lodash - 收藏

Lodash 有许多易于使用的方法，有助于处理集合。本章详细讨论它们。

Lodash 提供了各种方法来处理集合，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [计数依据](/lodash/lodash_countby.htm)_.countBy(集合, [iteratee=_.identity]) |
| 2 | [每一个](/lodash/lodash_every.htm)_.every(集合, [谓词=_.identity]) |
| 3 | [筛选](/lodash/lodash_filter.htm)_.filter(集合, [谓词=_.identity]) |
| 4 | [寻找](/lodash/lodash_find.htm)_.find(集合, [谓词=_.identity], [fromIndex=0]) |
| 5 | [查找最后一个](/lodash/lodash_findlast.htm)_.findLast(集合, [谓词=_.identity], [fromIndex=collection.length-1]) |
| 6 | [平面地图](/lodash/lodash_flatmap.htm)_.flatMap(集合, [iteratee=_.identity]) |
| 7 | [平面地图深](/lodash/lodash_flatmapdeep.htm)_.flatMapDeep(集合, [iteratee=_.identity]) |
| 8 | [平面地图深度](/lodash/lodash_flatmapdepth.htm)_.flatMapDepth(集合, [iteratee=_.identity], [深度=1]) |
| 9 | [对于每个](/lodash/lodash_foreach.htm)_.forEach(集合, [iteratee=_.identity]) |
| 10 | [为每个权利](/lodash/lodash_foreachright.htm)_.forEachRight(集合, [iteratee=_.identity]) |
| 11 | [通过...分组](/lodash/lodash_groupby.htm)_.groupBy(集合, [iteratee=_.identity]) |
| 12 | [包括](/lodash/lodash_includes.htm)_.includes(集合, 值, [fromIndex=0]) |
| 13 | [调用映射](/lodash/lodash_invokemap.htm)_.invokeMap(集合、路径、[args]) |
| 14 | [密钥依据](/lodash/lodash_keyby.htm)_.keyBy(集合, [iteratee=_.identity]) |
| 15 | [地图](/lodash/lodash_map.htm)_.map(集合, [iteratee=_.identity]) |
| 16 | [排序依据](/lodash/lodash_orderby.htm)_.orderBy(集合, [iteratees=[_.identity]], [订单]) |
| 17 号 | [分割](/lodash/lodash_partition.htm)_.partition(集合, [谓词=_.identity]) |
| 18 | [减少](/lodash/lodash_reduce.htm)_.reduce(集合, [iteratee=_.identity], [累加器]) |
| 19 | [减少右](/lodash/lodash_reduceright.htm)_.reduceRight(集合, [iteratee=_.identity], [累加器]) |
| 20 | [拒绝](/lodash/lodash_reject.htm)_.reject(集合, [谓词=_.identity]) |
| 21 | [样本](/lodash/lodash_sample.htm)_。样品采集） |
| 22 | [样本大小](/lodash/lodash_samplesize.htm)_.sampleSize(集合，[n=1]) |
| 23 | [随机播放](/lodash/lodash_shuffle.htm)_.shuffle(集合) |
| 24 | [尺寸](/lodash/lodash_size.htm)_.size(集合) |
| 25 | [一些](/lodash/lodash_some.htm)_.some(集合, [谓词=_.identity]) |
| 26 | [排序方式](/lodash/lodash_sortby.htm)_.sortBy(集合, [iteratees=[_.identity]]) |

# Lodash - 日期

Lodash 提供了 now 函数来获取当前时间（以毫秒为单位）。

## 句法

```
_.now()

```

获取自 Unix 纪元（1970 年 1 月 1 日 00:00:00 UTC）以来经过的毫秒数的时间戳。

## 输出

*   **(number)** - 返回时间戳。

## 例子

```
var _ = require('lodash');
var result = _.now();
console.log(result);

```

将上述程序保存在**tester.js**中。运行以下命令来执行该程序。

## 命令

```
\>node tester.js

```

## 输出

```
1601614929848

```

# Lodash - 函数

Lodash 有许多易于使用的方法，有助于创建和处理函数。本章详细讨论它们。

Lodash 提供了各种方法来处理函数，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [阿里](/lodash/lodash_ary.htm)_.ary(func, [n=func.length]) |
| 2 | [前](/lodash/lodash_before.htm)_.before(n, 函数) |
| 3 | [绑定](/lodash/lodash_bind.htm)_.bind(func, thisArg, [部分]) |
| 4 | [绑定密钥](/lodash/lodash_bindkey.htm)_.bindKey(对象, 键, [部分]) |
| 5 | [咖喱](/lodash/lodash_curry.htm)_.curry(func, [arity=func.length]) |
| 6 | [咖喱右](/lodash/lodash_curryright.htm)_.curryRight(func, [arity=func.length]) |
| 7 | [延迟](/lodash/lodash_delay.htm)_.delay(func, 等待, [args]) |
| 8 | [翻动](/lodash/lodash_flip.htm)_.flip(函数) |
| 9 | [记忆](/lodash/lodash_memoize.htm)_.memoize(func, [解析器]) |
| 10 | [否定](/lodash/lodash_negate.htm)_.negate(谓词) |
| 11 | [一次](/lodash/lodash_once.htm)_.once(函数) |
| 12 | [过度参数](/lodash/lodash_overargs.htm)_.overArgs(func, [变换=[_.identity]]) |
| 13 | [部分的](/lodash/lodash_partial.htm)_.partial(func, [部分]) |
| 14 | [部分右](/lodash/lodash_partialright.htm)_.partialRight(func, [部分]) |
| 15 | [重新调整](/lodash/lodash_rearg.htm)_.rearg(函数，索引) |
| 16 | [休息](/lodash/lodash_rest.htm)_.rest(func, [start=func.length-1]) |
| 17 号 | [传播](/lodash/lodash_spread.htm)_.spread(func, [开始=0]) |
| 18 | [一元](/lodash/lodash_unary.htm)_.一元(func) |
| 19 | [裹](/lodash/lodash_wrap.htm)_.wrap(值, [包装=身份]) |

# 洛达什-朗

Lodash 有许多易于使用的通用方法。本章详细讨论它们。

Lodash 提供了各种通用方法，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [强制转换数组](/lodash/lodash_castarray.htm)_.castArray(值) |
| 2 | [克隆](/lodash/lodash_clone.htm)_.克隆（值） |
| 3 | [克隆深](/lodash/lodash_clonedeep.htm)_.cloneDeep(值) |
| 4 | [符合](/lodash/lodash_confirmto.htm)_.conformsTo(对象，源) |
| 5 | [情商](/lodash/lodash_eq.htm)_.eq(值,其他) |
| 6 | [GT](/lodash/lodash_gt.htm)_.gt(值，其他) |
| 7 | [通用电气](/lodash/lodash_gte.htm)_.gte（值，其他） |
| 8 | [isArguments](/lodash/lodash_isarguments.htm)_.isArguments(值) |
| 9 | [是数组](/lodash/lodash_isarray.htm)_.isArray(值) |
| 10 | [是数组缓冲区](/lodash/lodash_isarraybuffer.htm)_.isArrayBuffer(值) |
| 11 | [类似于数组](/lodash/lodash_isarraylike.htm)_.isArrayLike(值) |
| 12 | [类似数组的对象](/lodash/lodash_isarraylikeobject.htm)_.isArrayLikeObject(值) |
| 13 | [是布尔值](/lodash/lodash_isboolean.htm)_.isBoolean(值) |
| 14 | [是缓冲区](/lodash/lodash_isbuffer.htm)_.isBuffer(值) |
| 15 | [是日期](/lodash/lodash_isdate.htm)_.isDate(值) |
| 16 | [是空的](/lodash/lodash_isempty.htm)_.isEmpty(值) |
| 17 号 | [是平等的](/lodash/lodash_isequal.htm)_.isEqual(值,其他) |
| 18 | [等于](/lodash/lodash_isequalwith.htm)_.isEqualWith(值, 其他, [定制器]) |
| 19 | [错误](/lodash/lodash_iserror.htm)_.isError(值) |
| 20 | [是有限的](/lodash/lodash_isfinite.htm)_.isFinite(值) |
| 21 | [是函数](/lodash/lodash_isfunction.htm)_.isFunction(值) |
| 22 | [是整数](/lodash/lodash_isinteger.htm)_.isInteger(值) |
| 23 | [长度](/lodash/lodash_islength.htm)_.isLength(值) |
| 24 | [是地图](/lodash/lodash_ismap.htm)_.isMap(值) |
| 25 | [是否匹配](/lodash/lodash_ismatch.htm)_.isMatch(对象，源) |
| 26 | [与匹配](/lodash/lodash_ismatchwith.htm)_.isMatchWith(对象, 源, [定制器]) |
| 27 | [为 NaN](/lodash/lodash_isnan.htm)_.isNaN(值) |
| 28 | [是本地人](/lodash/lodash_isnative.htm)_.isNative(值) |
| 29 | [是零](/lodash/lodash_isnil.htm)_.isNil(值) |
| 30 | [一片空白](/lodash/lodash_isnull.htm)_.isNull(值) |
| 31 | [是编号](/lodash/lodash_isnumber.htm)_.isNumber(值) |
| 32 | [是对象](/lodash/lodash_isobject.htm)_.isObject(值) |
| 33 | [是类似对象](/lodash/lodash_isobjectlike.htm)_.isObjectLike(值) |
| 34 | [是普通对象](/lodash/lodash_isplainobject.htm)_.isPlainObject(值) |
| 35 | [是正则表达式](/lodash/lodash_isregexp.htm)_.isRegExp(值) |
| 36 | [是安全整数](/lodash/lodash_issafeinteger.htm)_.isSafeInteger(值) |
| 37 | [已设置](/lodash/lodash_isset.htm)_.isSet(值) |
| 38 | [是字符串](/lodash/lodash_isstring.htm)_.isString(值) |
| 39 | [是符号](/lodash/lodash_issymbol.htm)_.isSymbol(值) |
| 40 | [类型化数组](/lodash/lodash_istypedarray.htm)_.isTypedArray(值) |
| 41 | [未定义](/lodash/lodash_isundefined.htm)_.isUndefined(值) |
| 42 | [是弱映射](/lodash/lodash_isweakmap.htm)_.isWeakMap(值) |
| 43 | [是弱集](/lodash/lodash_isweakset.htm)_.isWeakSet(值) |
| 44 | [其](/lodash/lodash_lt.htm)_.lt(值，其他) |
| 45 | [LTE](/lodash/lodash_lte.htm)_.lte(值，其他) |
| 46 | [到数组](/lodash/lodash_toarray.htm)_.toArray(值) |
| 47 | [至有限](/lodash/lodash_tofinite.htm)_.toFinite(值) |
| 48 | [为整数](/lodash/lodash_tointeger.htm)_.toInteger(值) |
| 49 | [至长度](/lodash/lodash_tolength.htm)_.toLength(值) |
| 50 | [至号码](/lodash/lodash_tonumber.htm)_.toNumber(值) |
| 51 | [到普通对象](/lodash/lodash_toplainobject.htm)_.toPlainObject(值) |
| 52 | [安全整数](/lodash/lodash_tosafeinteger.htm)_.toSafeInteger(值) |
| 53 | _.toString(值) |

# Lodash - 数学

Lodash 有许多易于使用的数学相关方法。本章详细讨论它们。

Lodash 提供了各种与数学相关的方法，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [添加](/lodash/lodash_add.htm)_.add(被加数, 加数) |
| 2 | [天花板](/lodash/lodash_ceil.htm)_.ceil(数字, [精度=0]) |
| 3 | [划分](/lodash/lodash_divide.htm)_.divide(被除数，除数) |
| 4 | [地面](/lodash/lodash_floor.htm)_.floor(数字, [精度=0]) |
| 5 | [最大限度](/lodash/lodash_max.htm)_.max(数组) |
| 6 | [最大比](/lodash/lodash_maxby.htm)_.maxBy(数组, [iteratee=_.identity]) |
| 7 | [意思是](/lodash/lodash_mean.htm)_.mean(数组) |
| 8 | [意味着](/lodash/lodash_meanby.htm)_.meanBy(数组, [iteratee=_.identity]) |
| 9 | [分钟](/lodash/lodash_min.htm)_.min(数组) |
| 10 | [分钟](/lodash/lodash_minby.htm)_.minBy(数组, [iteratee=_.identity]) |
| 11 | [乘](/lodash/lodash_multiply.htm)_.multiply(乘数，被乘数) |
| 12 | [圆形的](/lodash/lodash_round.htm)_.round(数字, [精度=0]) |
| 13 | [减去](/lodash/lodash_subtract.htm)_.subtract(被减数, 减数) |
| 14 | [和](/lodash/lodash_sum.htm)_.sum(数组) |
| 15 | [总和](/lodash/lodash_sumby.htm)_.sumBy(数组, [iteratee=_.identity]) |

# Lodash - 数字

Lodash 有许多易于使用的与 Number 相关的方法。本章详细讨论它们。

Lodash 提供了各种与数字相关的方法，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [夹钳](/lodash/lodash_clamp.htm)_.clamp(数字, [下], 上) |
| 2 | [在范围内](/lodash/lodash_inrange.htm)_.inRange(数字, [开始=0], 结束) |
| 3 | [随机的](/lodash/lodash_random.htm)_.random([下=0], [上=1], [浮动]) |

# Lodash - 对象

Lodash 有许多易于使用的与对象相关的方法。本章详细讨论它们。

Lodash 提供了各种与对象相关的方法，如下所示：

| 先生。 | 方法和语法 |
| 1 | [分配](/lodash/lodash_assign.htm)_.分配（对象，[来源]） |
| 2 | [分配输入](/lodash/lodash_assignin.htm)_.assignIn(对象，[来源]) |
| 3 | [分配内含](/lodash/lodash_assigninwith.htm)_.assignInWith(对象, 来源, [定制器]) |
| 4 | [分配给](/lodash/lodash_assignwith.htm)_.assignWith(对象, 来源, [定制器]) |
| 5 | [在](/lodash/lodash_at.htm)_.at(对象，[路径]) |
| 6 | [创造](/lodash/lodash_create.htm)_.create(原型，[属性]) |
| 7 | [默认值](/lodash/lodash_defaults.htm)_.defaults(对象, [来源]) |
| 8 | [默认深](/lodash/lodash_defaultsdeep.htm)_.defaultsDeep(对象, [来源]) |
| 9 | [查找密钥](/lodash/lodash_findkey.htm)_.findKey(对象, [谓词=_.identity]) |
| 10 | [查找最后一个键](/lodash/lodash_findlastkey.htm)_.findLastKey(对象, [谓词=_.identity]) |
| 11 | [为因](/lodash/lodash_forin.htm)_.forIn(对象, [iteratee=_.identity]) |
| 12 | [为右](/lodash/lodash_forinright.htm)_.forInRight(对象, [iteratee=_.identity]) |
| 13 | [为自己](/lodash/lodash_forown.htm)_.forOwn(对象, [iteratee=_.identity]) |
| 14 | [为拥有权](/lodash/lodash_forownright.htm)_.forOwnRight(对象, [iteratee=_.identity]) |
| 15 | [功能](/lodash/lodash_functions.htm)_.函数（对象） |
| 16 | [函数中](/lodash/lodash_functionsin.htm)_.functionsIn(对象) |
| 17 号 | [得到](/lodash/lodash_get.htm)_.get(对象, 路径, [默认值]) |
| 18 | [有](/lodash/lodash_has.htm)_.has(对象，路径) |
| 19 | [已输入](/lodash/lodash_hasin.htm)_.hasIn(对象，路径) |
| 20 | [倒置](/lodash/lodash_invert.htm)_.invert(对象) |
| 21 | [反转](/lodash/lodash_invertby.htm)_.invertBy(对象, [iteratee=_.identity]) |
| 22 | [调用](/lodash/lodash_invoke.htm)_.invoke（对象，路径，[args]） |
| 23 | [键](/lodash/lodash_keys.htm)_.keys(对象) |
| 24 | [键入](/lodash/lodash_keysin.htm)_.keysIn(对象) |
| 25 | [地图键](/lodash/lodash_mapkeys.htm)_.mapKeys(对象, [iteratee=_.identity]) |
| 26 | [地图值](/lodash/lodash_mapvalues.htm)_.mapValues(对象, [iteratee=_.identity]) |
| 27 | [合并](/lodash/lodash_merge.htm)_.merge(对象，[来源]) |
| 28 | [合并](/lodash/lodash_mergewith.htm)_.mergeWith(对象、源、定制器) |
| 29 | [忽略](/lodash/lodash_omit.htm)_.省略（对象，[路径]） |
| 30 | [省略者](/lodash/lodash_omitby.htm)_.omitBy(对象, [谓词=_.identity]) |
| 31 | [挑选](/lodash/lodash_pick.htm)_.pick(对象，[路径]) |
| 32 | [挑选依据](/lodash/lodash_pickby.htm)_.pickBy(对象, [谓词=_.identity]) |
| 33 | [结果](/lodash/lodash_result.htm)_.结果（对象，路径，[默认值]） |
| 34 | [放](/lodash/lodash_set.htm)_.set(对象、路径、值) |
| 35 | [设置为](/lodash/lodash_setwith.htm)_.setWith(对象、路径、值、[定制器]) |
| 36 | [配对](/lodash/lodash_topairs.htm)_.toPairs(对象) |
| 37 | [配对输入](/lodash/lodash_topairsin.htm)_.toPairsIn(对象) |
| 38 | [转换](/lodash/lodash_transform.htm)_.transform(对象, [iteratee=_.identity], [累加器]) |
| 39 | [未设置](/lodash/lodash_unset.htm)_.unset(对象，路径) |
| 40 | [更新](/lodash/lodash_update.htm)_.update(对象、路径、更新程序) |
| 41 | [更新方式](/lodash/lodash_updatewith.htm)_.updateWith(对象、路径、更新程序、[定制程​​序]) |
| 42 | [价值观](/lodash/lodash_values.htm)_.values(对象) |
| 43 | [值输入](/lodash/lodash_valuesin.htm)_.valuesIn(对象) |

# Lodash - 序列

Lodash 有许多易于使用的 Sequence 相关方法。本章详细讨论它们。

Lodash 提供了各种与序列相关的方法，如下所示 -

| 先生。 | 方法和语法 |
| 1 | [链](/lodash/lodash_chain.htm)_.链（值） |
| 2 | [轻敲](/lodash/lodash_tap.htm)_.tap(值, 拦截器) |
| 3 | [通过](/lodash/lodash_thru.htm)_.thru(值, 拦截器) |
| 4 | [原型[符号.迭代器]](/lodash/lodash_prototype_iterator.htm)_.prototype[Symbol.iterator]() |
| 5 | [原型.at](/lodash/lodash_prototype_at.htm)_.prototype.at([路径]) |
| 6 | [原型链](/lodash/lodash_prototype_chain.htm)_.prototype.chain() |
| 7 | [原型.提交](/lodash/lodash_prototype_commit.htm)_.prototype.commit() |
| 8 | [原型.next](/lodash/lodash_prototype_next.htm)_.prototype.next() |
| 9 | [原型植物](/lodash/lodash_prototype_plant.htm)_.prototype.plant(值) |
| 10 | [原型.反向](/lodash/lodash_prototype_reverse.htm)_.prototype.reverse() |
| 11 | [原型值](/lodash/lodash_prototype_value.htm)_.prototype.value() |

# Lodash - 字符串

Lodash 有许多易于使用的字符串操作方法。本章详细讨论它们。

Lodash 提供了各种与字符串相关的方法，如下所示：

| 先生。 | 方法和语法 |
| 1 | [Camel香烟盒](/lodash/lodash_camelcase.htm)_.camelCase([字符串='']) |
| 2 | [大写](/lodash/lodash_capitalize.htm)_.大写([字符串='']) |
| 3 | [去毛刺](/lodash/lodash_deburr.htm)_.去毛刺([字符串='']) |
| 4 | [以。。结束](/lodash/lodash_endswith.htm)_.endsWith([string=''], [target], [position=string.length]) |
| 5 | [逃脱](/lodash/lodash_escape.htm)_.escape([字符串='']) |
| 6 | [转义正则表达式](/lodash/lodash_escaperegexp.htm)_.escapeRegExp([字符串='']) |
| 7 | [烤肉串盒](/lodash/lodash_kebabcase.htm)_.kebabCase([字符串='']) |
| 8 | [小写](/lodash/lodash_lowercase.htm)_.lowerCase([字符串='']) |
| 9 | [低优先级](/lodash/lodash_lowerfirst.htm)_.lowerFirst([字符串='']) |
| 10 | [软垫](/lodash/lodash_pad.htm)_.pad([字符串=''],[长度=0],[字符='']) |
| 11 | [垫端](/lodash/lodash_padend.htm)_.padEnd([字符串=''], [长度=0], [字符=' ']) |
| 12 | [开始键](/lodash/lodash_padstart.htm)_.padStart([字符串=''], [长度=0], [字符=' ']) |
| 13 | [解析整型](/lodash/lodash_parseint.htm)_.parseInt(字符串, [基数=10]) |
| 14 | [重复](/lodash/lodash_repeat.htm)_.repeat([字符串=''], [n=1]) |
| 15 | [代替](/lodash/lodash_replace.htm)_.replace([string=''], 模式, 替换) |
| 16 | [蛇箱](/lodash/lodash_snakecase.htm)_.snakeCase([字符串='']) |
| 17 号 | [溢出的](/lodash/lodash_split.htm)_.split([字符串=''], 分隔符, [限制]) |
| 18 | [起始案例](/lodash/lodash_startcase.htm)_.startCase([字符串='']) |
| 19 | [以。。开始](/lodash/lodash_startswith.htm)_.startsWith([字符串=''], [目标], [位置=0]) |
| 20 | [模板](/lodash/lodash_template.htm)_.template([字符串=''], [选项={}]) |
| 21 | [降低](/lodash/lodash_tolower.htm)_.toLower([字符串='']) |
| 22 | [到上层](/lodash/lodash_toupper.htm)_.toUpper([字符串='']) |
| 23 | [修剪](/lodash/lodash_trim.htm)_.trim([字符串=''], [字符=空白]) |
| 24 | [修剪结束](/lodash/lodash_trimend.htm)_.trimEnd([字符串=''], [字符=空白]) |
| 25 | [修剪开始](/lodash/lodash_trimstart.htm)_.trimStart([字符串=''], [字符=空白]) |
| 26 | [截短](/lodash/lodash_truncate.htm)_.truncate([字符串=''], [选项={}]) |
| 27 | [逃脱](/lodash/lodash_unescape.htm)_.unescape([字符串='']) |
| 28 | [大写](/lodash/lodash_uppercase.htm)_.upperCase([字符串='']) |
| 29 | [上层第一](/lodash/lodash_upperfirst.htm)_.upperFirst([字符串='']) |
| 30 | [字](/lodash/lodash_words.htm)_.words([字符串=''], [模式]) |

# Lodash - 实用程序

Lodash 有许多易于使用的实用方法。本章详细讨论它们。

Lodash 提供了各种实用方法，如下所列 -

| 先生。 | 方法和语法 |
| 1 | [条件](/lodash/lodash_cond.htm)_.cond(对) |
| 2 | [符合](/lodash/lodash_conforms.htm)_.符合（来源） |
| 3 | [持续的](/lodash/lodash_constant.htm)_.常量（值） |
| 4 | [默认到](/lodash/lodash_defaultto.htm)_.defaultTo(值, 默认值) |
| 5 | [流动](/lodash/lodash_flow.htm)_.flow([函数]) |
| 6 | [流权](/lodash/lodash_flowright.htm)_.flowRight([函数]) |
| 7 | [身份](/lodash/lodash_identity.htm)_.身份（值） |
| 8 | [迭代者](/lodash/lodash_iteratee.htm)_.iteratee([func=_.identity]) |
| 9 | [火柴](/lodash/lodash_matches.htm)_.matches(来源) |
| 10 | [匹配属性](/lodash/lodash_matchesproperty.htm)_.matchesProperty(路径, srcValue) |
| 11 | [方法](/lodash/lodash_method.htm)_.method(路径, [args]) |
| 12 | [的方法](/lodash/lodash_methodof.htm)_.methodOf(对象, [args]) |
| 13 | [混合](/lodash/lodash_mixin.htm)_.mixin([object=lodash], 源, [options={}]) |
| 14 | [无冲突](/lodash/lodash_noconflict.htm)_.noConflict() |
| 15 | [努普](/lodash/lodash_noop.htm)_.noop() |
| 16 | [精氨酸](/lodash/lodash_ntharg.htm)_.nthArg([n=0]) |
| 17 号 | [超过](/lodash/lodash_over.htm)_.over([iteratees=[_.identity]]) |
| 18 | [超过每个](/lodash/lodash_overevery.htm)_.overEvery([谓词=[_.identity]]) |
| 19 | [超过一些](/lodash/lodash_oversome.htm)_.overSome([谓词=[_.identity]]) |
| 20 | [财产](/lodash/lodash_property.htm)_.属性（路径） |
| 21 | [属性](/lodash/lodash_propertyof.htm)_.propertyOf(对象) |
| 22 | [范围](/lodash/lodash_range.htm)_.range([开始=0],结束,[步骤=1]) |
| 23 | [范围右](/lodash/lodash_rangeright.htm)_.rangeRight([开始=0],结束,[步骤=1]) |
| 24 | [在上下文中运行](/lodash/lodash_runincontext.htm)_.runInContext([上下文=根]) |
| 25 | [存根数组](/lodash/lodash_stubarray.htm)_.stubArray() |
| 26 | [存根False](/lodash/lodash_stubfalse.htm)_.stubFalse() |
| 27 | [存根对象](/lodash/lodash_stubobject.htm)_.stubObject() |
| 28 | [存根字符串](/lodash/lodash_stubstring.htm)_.stubString() |
| 29 | [存根真](/lodash/lodash_stubtrue.htm)_.stubTrue() |
| 30 | [次](/lodash/lodash_times.htm)_.times(n, [iteratee=_.identity]) |
| 31 | [路径](/lodash/lodash_topath.htm)_.toPath(值) |
| 32 | [唯一身份](/lodash/lodash_uniqueid.htm)_.uniqueId([前缀='']) |

# Lodash - 属性

本章详细讨论 lodash 属性。

| 先生。 | 方法和语法 |
| 1 | **_.VERSION** - （字符串）：语义版本号。 |
| 2 | **_.templateSettings** - （对象）：默认情况下，lodash 使用的模板分隔符类似于嵌入式 Ruby (ERB) 以及 ES2015 模板字符串中的分隔符。更改以下模板设置以使用替代分隔符。 |
| 3 | **_.templateSettings.escape** - (RegExp)：用于检测要进行 HTML 转义的数据属性值。 |
| 4 | **_.templateSettings.evaluate** - (RegExp)：用于检测要评估的代码。 |
| 5 | **_.templateSettings.imports** - （对象）：用于将变量导入到已编译的模板中。 |
| 6 | **_.templateSettings.interpolate** - (RegExp)：用于检测要注入的数据属性值。 |
| 7 | **_.templateSettings.variable** - （字符串）：用于引用模板文本中的数据对象。 |

# Lodash - 方法

本章详细讨论 lodash 属性。

| 先生。 | 方法和语法 |
| 1 | **_.VERSION** - （字符串）：语义版本号。 |
| 2 | **_.templateSettings** - （对象）：默认情况下，lodash 使用的模板分隔符类似于嵌入式 Ruby (ERB) 以及 ES2015 模板字符串中的分隔符。更改以下模板设置以使用替代分隔符。 |
| 3 | **_.templateSettings.escape** - (RegExp)：用于检测要进行 HTML 转义的数据属性值。 |
| 4 | **_.templateSettings.evaluate** - (RegExp)：用于检测要评估的代码。 |
| 5 | **_.templateSettings.imports** - （对象）：用于将变量导入到已编译的模板中。 |
| 6 | **_.templateSettings.interpolate** - (RegExp)：用于检测要注入的数据属性值。 |
| 7 | **_.templateSettings.variable** - （字符串）：用于引用模板文本中的数据对象。 |**