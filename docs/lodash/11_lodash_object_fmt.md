# Lodash - 对象

Lodash 有许多易于使用的与对象相关的方法。本章详细讨论它们。

Lodash 提供了各种与对象相关的方法，如下所示：

| 先生。 | 方法和语法 |
| --- | --- |
| 1 | [分配](`/lodash/lodash_assign.htm`) `_.assign（对象，[来源]）` |
| 2 | [分配输入](`/lodash/lodash_assignin.htm`) `_.assignIn(对象，[来源])` |
| 3 | [分配内含](`/lodash/lodash_assigninwith.htm`) `_.assignInWith(对象, 来源, [定制器])` |
| 4 | [分配给](`/lodash/lodash_assignwith.htm`) `_.assignWith(对象, 来源, [定制器])` |
| 5 | [在](`/lodash/lodash_at.htm`) `_.at(对象，[路径])` |
| 6 | [创造](`/lodash/lodash_create.htm`) `_.create(原型，[属性])` |
| 7 | [默认值](`/lodash/lodash_defaults.htm`) `_.defaults(对象, [来源])` |
| 8 | [默认深](`/lodash/lodash_defaultsdeep.htm`) `_.defaultsDeep(对象, [来源])` |
| 9 | [查找密钥](`/lodash/lodash_findkey.htm`) `_.findKey(对象, [谓词=_.identity])` |
| 10 | [查找最后一个键](`/lodash/lodash_findlastkey.htm`) `_.findLastKey(对象, [谓词=_.identity])` |
| 11 | [为因](`/lodash/lodash_forin.htm`) `_.forIn(对象, [iteratee=_.identity])` |
| 12 | [为右](`/lodash/lodash_forinright.htm`) `_.forInRight(对象, [iteratee=_.identity])` |
| 13 | [为自己](`/lodash/lodash_forown.htm`) `_.forOwn(对象, [iteratee=_.identity])` |
| 14 | [为拥有权](`/lodash/lodash_forownright.htm`) `_.forOwnRight(对象, [iteratee=_.identity])` |
| 15 | [功能](`/lodash/lodash_functions.htm`) `_.functions（对象）` |
| 16 | [函数中](`/lodash/lodash_functionsin.htm`) `_.functionsIn(对象)` |
| 17 号 | [得到](`/lodash/lodash_get.htm`) `_.get(对象, 路径, [默认值])` |
| 18 | [有](`/lodash/lodash_has.htm`) `_.has(对象，路径)` |
| 19 | [已输入](`/lodash/lodash_hasin.htm`) `_.hasIn(对象，路径)` |
| 20 | [倒置](`/lodash/lodash_invert.htm`) `_.invert(对象)` |
| 21 | [反转](`/lodash/lodash_invertby.htm`) `_.invertBy(对象, [iteratee=_.identity])` |
| 22 | [调用](`/lodash/lodash_invoke.htm`) `_.invoke（对象，路径，[args]）` |
| 23 | [键](`/lodash/lodash_keys.htm`) `_.keys(对象)` |
| 24 | [键入](`/lodash/lodash_keysin.htm`) `_.keysIn(对象)` |
| 25 | [地图键](`/lodash/lodash_mapkeys.htm`) `_.mapKeys(对象, [iteratee=_.identity])` |
| 26 | [地图值](`/lodash/lodash_mapvalues.htm`) `_.mapValues(对象, [iteratee=_.identity])` |
| 27 | [合并](`/lodash/lodash_merge.htm`) `_.merge(对象，[来源])` |
| 28 | [合并](`/lodash/lodash_mergewith.htm`) `_.mergeWith(对象、源、定制器)` |
| 29 | [忽略](`/lodash/lodash_omit.htm`) `_.省略（对象，[路径]）` |
| 30 | [省略者](`/lodash/lodash_omitby.htm`) `_.omitBy(对象, [谓词=_.identity])` |
| 31 | [挑选](`/lodash/lodash_pick.htm`) `_.pick(对象，[路径])` |
| 32 | [挑选依据](`/lodash/lodash_pickby.htm`) `_.pickBy(对象, [谓词=_.identity])` |
| 33 | [结果](`/lodash/lodash_result.htm`) `_.结果（对象，路径，[默认值]）` |
| 34 | [放](`/lodash/lodash_set.htm`) `_.set(对象、路径、值)` |
| 35 | [设置为](`/lodash/lodash_setwith.htm`) `_.setWith(对象、路径、值、[定制器])` |
| 36 | [配对](`/lodash/lodash_topairs.htm`) `_.toPairs(对象)` |
| 37 | [配对输入](`/lodash/lodash_topairsin.htm`) `_.toPairsIn(对象)` |
| 38 | [转换](`/lodash/lodash_transform.htm`) `_.transform(对象, [iteratee=_.identity], [累加器])` |
| 39 | [未设置](`/lodash/lodash_unset.htm`) `_.unset(对象，路径)` |
| 40 | [更新](`/lodash/lodash_update.htm`) `_.update(对象、路径、更新程序)` |
| 41 | [更新方式](`/lodash/lodash_updatewith.htm`) `_.updateWith(对象、路径、更新程序、[定制程​​序])` |
| 42 | [价值观](`/lodash/lodash_values.htm`) `_.values(对象)` |
| 43 | [值输入](`/lodash/lodash_valuesin.htm`) `_.valuesIn(对象)` |