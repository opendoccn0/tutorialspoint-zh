# C++ 库 - <算法>

## 算法简介

算法库提供了多种可用于多种目的的函数，例如搜索、排序、计数、操作等。这些函数对元素范围进行操作，范围定义为 `[first, last)`。

## <算法> 中的函数

下面是 `<algorithm>` 标头中所有方法的列表。

### 会员功能

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | [`算法::adjacent_find()`](/cpp_standard_library/cpp_algorithm_adjacent_find.htm) 查找两个连续相同元素的第一次出现，如果相同元素连续存在，则返回指向第一个元素的迭代器，否则返回指向最后一个元素的迭代器。 |
| 2 | [`算法::adjacent_find()`](/cpp_standard_library/cpp_algorithm_adjacent_find_pred.htm) 查找两个连续相同元素的第一次出现，如果相同元素连续存在，则返回指向第一个元素的迭代器，否则返回指向最后一个元素的迭代器。 |
| 3 | [`算法::all_of()`](/cpp_standard_library/cpp_algorithm_all_of.htm) 如果 `谓词` 对 `first` 到 `last` 范围内的所有元素返回 `true`，则返回 `true`。 |
| 4 | [`算法::any_of()`](/cpp_standard_library/cpp_algorithm_any_of.htm) 如果 `谓词` 对于 `first` 到 `last` 范围内的任何元素返回 `true`，则返回 `true`。 |
| 5 | [`算法::binary_search()`](/cpp_standard_library/cpp_algorithm_binary_search_default.htm) 测试值是否存在于排序序列中。 |
| 6 | [`算法::binary_search()`](/cpp_standard_library/cpp_algorithm_binary_search_custom.htm) 测试值是否存在于排序序列中。 |
| 7 | [`算法::copy()`](/cpp_standard_library/cpp_algorithm_copy.htm) 将一系列元素复制到新位置。 |
| 8 | [`算法::copy_backward()`](/cpp_standard_library/cpp_algorithm_copy_backward.htm) 按向后顺序将一系列元素复制到新位置。 |
| 9 | [`算法::copy_if()`](/cpp_standard_library/cpp_algorithm_copy_if.htm) 如果谓词返回 `true` 值，则将一系列元素复制到新位置。 |
| 10 | [`算法::copy_n()`](/cpp_standard_library/cpp_algorithm_copy_n.htm) 将前 `n` 个数字复制到新位置。 |
| 11 | [`算法::count()`](/cpp_standard_library/cpp_algorithm_count.htm) 返回范围内值的出现次数。 |
| 12 | [`算法::count_if()`](/cpp_standard_library/cpp_algorithm_count_if.htm) 返回满足条件的范围内值出现的次数。 |
| 13 | [`算法::equal()`](/cpp_standard_library/cpp_algorithm_equal_equality.htm) 测试两组元素是否相等。 |
| 14 | [`算法::equal()`](/cpp_standard_library/cpp_algorithm_equal_predicate.htm) 测试两组元素是否相等。 |
| 15 | [`算法::equal_range()`](/cpp_standard_library/cpp_algorithm_equal_range_default.htm) 返回与特定键匹配的元素范围。 |
| 16 | [`算法::equal_range()`](/cpp_standard_library/cpp_algorithm_equal_range_custom.htm) 返回与特定键匹配的元素范围。 |
| 17 | [`算法::fill()`](/cpp_standard_library/cpp_algorithm_fill.htm) 为一系列元素分配特定值。 |
| 18 | [`算法::fill_n()`](/cpp_standard_library/cpp_algorithm_fill_n_v1.htm) 将值分配给 `first` 指向的序列的前 `n` 个元素。 |
| 19 | [`算法::fill_n()`](/cpp_standard_library/cpp_algorithm_fill_n_v2.htm) 将值分配给 `first` 指向的序列的前 `n` 个元素。 |
| 20 | [`算法::find()`](/cpp_standard_library/cpp_algorithm_find.htm) 查找该元素的第一次出现。 |
| 21 | [`算法::find_end()`](/cpp_standard_library/cpp_algorithm_find_end.htm) 查找元素的最后一次出现。 |
| 22 | [`算法::find_end()`](/cpp_standard_library/cpp_algorithm_find_end_predicate.htm) 查找元素的最后一次出现。 |
| 23 | [`算法::find_first_of()`](/cpp_standard_library/cpp_algorithm_find_first_of_equality.htm) 返回一个迭代器，指向 `(first1, last1)` 范围内与 `first2, last2` 中的任何元素匹配的第一个元素。 |
| 24 | [`算法::find_first_of()`](/cpp_standard_library/cpp_algorithm_find_first_of_predicate.htm) 返回一个迭代器，指向 `(first1, last1)` 范围内与 `first2, last2` 中的任何元素匹配的第一个元素。 |
| 25 | [`算法::find_if()`](/cpp_standard_library/cpp_algorithm_find_if.htm) 查找满足条件的元素的第一次出现。 |
| 26 | [`算法::find_if_not()`](/cpp_standard_library/cpp_algorithm_find_if_not.htm) 查找满足条件的元素的最后一次出现。 |
| 27 | [`算法::for_each()`](/cpp_standard_library/cpp_algorithm_for_each.htm) 将提供的函数应用于范围的每个元素。 |
| 28 | [`算法::generate()`](/cpp_standard_library/cpp_algorithm_generate.htm) 将连续调用 `gen` 返回的值分配给 `first` 到 `last` 范围内的元素。 |
| 29 | [`算法::generate_n()`](/cpp_standard_library/cpp_algorithm_generate_n_v1.htm) 将连续调用 `gen` 返回的值分配给 `first` 指向的序列的前 `n` 个元素。 |
| 30 | [`算法::generate_n()`](/cpp_standard_library/cpp_algorithm_generate_n_v2.htm) 将连续调用 `gen` 返回的值分配给 `first` 指向的序列的前 `n` 个元素。 |
| 31 | [`算法::includes()`](/cpp_standard_library/cpp_algorithm_includes_v1.htm) 测试第一组是否是另一组的子集。 |
| 32 | [`算法::includes()`](/cpp_standard_library/cpp_algorithm_includes_v2.htm) 测试第一组是否是另一组的子集。 |
| 33 | [`算法::inplace_merge()`](/cpp_standard_library/cpp_algorithm_inplace_merge_v1.htm) 就地合并两个已排序的序列。 |
| 34 | [`算法::inplace_merge()`](/cpp_standard_library/cpp_algorithm_inplace_merge_v2.htm) 就地合并两个已排序的序列。 |
| 35 | [`算法::is_heap()`](/cpp_standard_library/cpp_algorithm_is_heap_v1.htm) 测试给定序列是否是最大堆。 |
| 36 | [`算法::is_heap()`](/cpp_standard_library/cpp_algorithm_is_heap_v2.htm) 测试给定序列是否是最大堆。 |
| 37 | [`算法::is_heap_until()`](/cpp_standard_library/cpp_algorithm_is_heap_until_v1.htm) 查找序列中违反最大堆条件的第一个元素。 |
| 38 | [`算法::is_heap_until()`](/cpp_standard_library/cpp_algorithm_is_heap_until_v2.htm) 查找序列中违反最大堆条件的第一个元素。 |
| 39 | [`算法::is_partitioned()`](/cpp_standard_library/cpp_algorithm_is_partitioned.htm) 测试范围是否已分区。 |
| 40 | [`算法::is_permutation()`](/cpp_standard_library/cpp_algorithm_is_permutation_v1.htm) 测试一个序列是否是其他序列的排列。 |
| 41 | [`算法::is_permutation()`](/cpp_standard_library/cpp_algorithm_is_permutation_v2.htm) 测试一个序列是否是其他序列的排列。 |
| 42 | [`算法::is_sorted()`](/cpp_standard_library/cpp_algorithm_is_sorted_v1.htm) 测试范围是否已排序。 |
| 43 | [`算法::is_sorted()`](/cpp_standard_library/cpp_algorithm_is_sorted_v2.htm) 测试范围是否已排序。 |
| 44 | [`算法::is_sorted_until()`](/cpp_standard_library/cpp_algorithm_is_sorted_until_v1.htm) 从序列中查找第一个未排序的元素。 |
| 45 | [`算法::is_sorted_until()`](/cpp_standard_library/cpp_algorithm_is_sorted_until_v2.htm) 从序列中查找第一个未排序的元素。 |
| 46 | [`算法::iter_swap()`](/cpp_standard_library/cpp_algorithm_iter_swap.htm) 交换两个迭代器指向的对象的值。 |
| 47 | [`算法::lexicographical_compare()`](/cpp_standard_library/cpp_algorithm_lexicographical_compare_v1.htm) 测试一个范围按字典顺序是否小于另一个范围。 |
| 48 | [`算法::lexicographical_compare()`](/cpp_standard_library/cpp_algorithm_lexicographical_compare_v2.htm) 测试一个范围按字典顺序是否小于另一个范围。 |
| 49 | [`算法::lower_bound()`](/cpp_standard_library/cpp_algorithm_lower_bound_v1.htm) 查找不小于给定值的第一个元素。 |
| 50 | [`算法::lower_bound()`](/cpp_standard_library/cpp_algorithm_lower_bound_v2.htm) 查找不小于给定值的第一个元素。 |