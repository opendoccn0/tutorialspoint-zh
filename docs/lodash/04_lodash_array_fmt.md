# Lodash - 数组

Lodash 有许多易于使用的方法，有助于处理数组。本章详细讨论它们。

## Lodash 提供了各种处理数组的方法，如下所示：

| 序号 | 方法和语法 |
| :--- | :--- |
| 1 | [`_.chunk(array, [size=1])`](/lodash/lodash_chunk.htm) |
| 2 | [`_.compact(array)`](/lodash/lodash_compact.htm) |
| 3 | [`_.concat(array, [values])`](/lodash/lodash_concat.htm) |
| 4 | [`_.difference(array, [values])`](/lodash/lodash_difference.htm) |
| 5 | [`_.differenceBy(array, [values], [iteratee=_.identity])`](/lodash/lodash_differenceby.htm) |
| 6 | [`_.differenceWith(array, [values], [comparator])`](/lodash/lodash_differencewith.htm) |
| 7 | [`_.drop(array, [n=1])`](/lodash/lodash_drop.htm) |
| 8 | [`_.dropRight(array, [n=1])`](/lodash/lodash_dropright.htm) |
| 9 | [`_.dropRightWhile(array, [predicate=_.identity])`](/lodash/lodash_droprightwhile.htm) |
| 10 | [`_.dropWhile(array, [predicate=_.identity])`](/lodash/lodash_dropwhile.htm) |
| 11 | [`_.fill(array, value, [start=0], [end=array.length])`](/lodash/lodash_fill.htm) |
| 12 | [`_.findIndex(array, [predicate=_.identity], [fromIndex=0])`](/lodash/lodash_findindex.htm) |
| 13 | [`_.findLastIndex(array, [predicate=_.identity], [fromIndex=array.length-1])`](/lodash/lodash_findlastindex.htm) |
| 14 | [`_.flatten(array)`](/lodash/lodash_flatten.htm) |
| 15 | [`_.flattenDeep(array)`](/lodash/lodash_flattendeep.htm) |
| 16 | [`_.flattenDepth(array, [depth=1])`](/lodash/lodash_flattendepth.htm) |
| 17 | [`_.fromPairs(pairs)`](/lodash/lodash_frompairs.htm) |
| 18 | [`_.head(array)`](/lodash/lodash_head.htm) |
| 19 | [`_.indexOf(array, value, [fromIndex=0])`](/lodash/lodash_indexof.htm) |
| 20 | [`_.initial(array)`](/lodash/lodash_initial.htm) |
| 21 | [`_.intersection([arrays])`](/lodash/lodash_intersection.htm) |
| 22 | [`_.intersectionBy([arrays], [iteratee=_.identity])`](/lodash/lodash_intersectionby.htm) |
| 23 | [`_.intersectionWith([arrays], [comparator])`](/lodash/lodash_intersectionwith.htm) |
| 24 | [`_.join(array, [separator=','])`](/lodash/lodash_join.htm) |
| 25 | [`_.last(array)`](/lodash/lodash_last.htm) |
| 26 | [`_.lastIndexOf(array, value, [fromIndex=array.length-1])`](/lodash/lodash_lastindexof.htm) |
| 27 | [`_.nth(array, [n=0])`](/lodash/lodash_nth.htm) |
| 28 | [`_.pull(array, [values])`](/lodash/lodash_pull.htm) |
| 29 | [`_.pullAll(array, values)`](/lodash/lodash_pullall.htm) |
| 30 | [`_.pullAllBy(array, values, [iteratee=_.identity])`](/lodash/lodash_pullallby.htm) |
| 31 | [`_.pullAllWith(array, values, [comparator])`](/lodash/lodash_pullallwith.htm) |
| 32 | [`_.pullAt(array, [indexes])`](/lodash/lodash_pullat.htm) |
| 33 | [`_.remove(array, [predicate=_.identity])`](/lodash/lodash_remove.htm) |
| 34 | [`_.reverse(array)`](/lodash/lodash_reverse.htm) |
| 35 | [`_.slice(array, [start=0], [end=array.length])`](/lodash/lodash_slice.htm) |
| 36 | [`_.sortedIndex(array, value)`](/lodash/lodash_sortedindex.htm) |
| 37 | [`_.sortedIndexBy(array, value, [iteratee=_.identity])`](/lodash/lodash_sortedindexby.htm) |
| 38 | [`_.sortedIndexOf(array, value)`](/lodash/lodash_sortedindexof.htm) |
| 39 | [`_.sortedLastIndex(array, value)`](/lodash/lodash_sortedlastindex.htm) |
| 40 | [`_.sortedLastIndexBy(array, value, [iteratee=_.identity])`](/lodash/lodash_sortedlastindexby.htm) |
| 41 | [`_.sortedLastIndexOf(array, value)`](/lodash/lodash_sortedlastindexof.htm) |
| 42 | [`_.sortedUniq(array)`](/lodash/lodash_sorteduniq.htm) |
| 43 | [`_.sortedUniqBy(array, [iteratee])`](/lodash/lodash_sorteduniqby.htm) |
| 44 | [`_.tail(array)`](/lodash/lodash_tail.htm) |
| 45 | [`_.take(array, [n=1])`](/lodash/lodash_take.htm) |
| 46 | [`_.takeRight(array, [n=1])`](/lodash/lodash_takeright.htm) |
| 47 | [`_.takeRightWhile(array, [predicate=_.identity])`](/lodash/lodash_takerightwhile.htm) |
| 48 | [`_.takeWhile(array, [predicate=_.identity])`](/lodash/lodash_takewhile.htm) |
| 49 | [`_.union([arrays])`](/lodash/lodash_union.htm) |
| 50 | [`_.unionBy([arrays], [iteratee=_.identity])`](/lodash/lodash_unionby.htm) |
| 51 | [`_.unionWith([arrays], [comparator])`](/lodash/lodash_unionwith.htm) |
| 52 | [`_.uniq(array)`](/lodash/lodash_uniq.htm) |
| 53 | [`_.uniqBy(array, [iteratee=_.identity])`](/lodash/lodash_uniqby.htm) |
| 54 | [`_.uniqWith(array, [comparator])`](/lodash/lodash_uniqwith.htm) |
| 55 | [`_.unzip(array)`](/lodash/lodash_unzip.htm) |
| 56 | [`_.unzipWith(array, [iteratee=_.identity])`](/lodash/lodash_unzipwith.htm) |
| 57 | [`_.without(array, [values])`](/lodash/lodash_without.htm) |
| 58 | [`_.xor([arrays])`](/lodash/lodash_xor.htm) |
| 59 | [`_.xorBy([arrays], [iteratee=_.identity])`](/lodash/lodash_xorby.htm) |
| 60 | [`_.xorWith([arrays], [comparator])`](/lodash/lodash_xorwith.htm) |
| 61 | [`_.zip([arrays])`](/lodash/lodash_zip.htm) |
| 62 | [`_.zipObject([props=[]], [values=[]])`](/lodash/lodash_zipobject.htm) |
| 63 | [`_.zipObjectDeep([props=[]], [values=[]])`](/lodash/lodash_zipobjectdeep.htm) |
| 64 | [`_.zipWith([arrays], [iteratee=_.identity])`](/lodash/lodash_zipwith.htm) |