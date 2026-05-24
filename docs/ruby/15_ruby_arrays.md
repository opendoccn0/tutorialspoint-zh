# Ruby - 数组

* * *

Ruby 数组是任何对象的有序、整数索引的集合。数组中的每个元素都与索引相关联并由索引引用。

数组索引从 0 开始，如 C 或 Java 中一样。假定相对于数组末尾的负索引 --- 即，索引 -1 表示数组的最后一个元素，-2 表示数组中倒数第二个元素，依此类推。

Ruby 数组可以保存 String、Integer、Fixnum、Hash、Symbol 等对象，甚至其他 Array 对象。Ruby 数组不像其他语言中的数组那么严格。Ruby 数组在向其中添加元素时会自动增长。

## 创建数组

创建或初始化数组的方法有很多种。一种方法是使用*新的*类方法 -

```
names = Array.new

```

您可以在创建数组时设置数组的大小 -

```
names = Array.new(20)

```

数组*名称*现在的大小或长度为 20 个元素。您可以使用 size 或 length 方法返回数组的大小 -

[*现场演示*](http://tpcg.io/yoJxqB) *```
#!/usr/bin/ruby

名称 = Array.new(20)
puts name.size # 这将返回 20
puts name.length # 这也返回 20

```

这将产生以下结果 -

```
20
20

```

您可以为数组中的每个元素分配一个值，如下所示 -

[*现场演示*](http://tpcg.io/2Dqg6L) *```
#!/usr/bin/ruby

names = Array.new(4, "mac")
puts "#{names}"

```

这将产生以下结果 -

```
["mac", "mac", "mac", "mac"]

```

您还可以使用带有 new 的块，用该块的计算结果填充每个元素 -

[*现场演示*](http://tpcg.io/FxDTpN) *```
#!/usr/bin/ruby

nums = Array.new(10) { |e| e = e * 2 }
puts "#{nums}"

```

这将产生以下结果 -

```
[0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

```

Array还有另一种方法，[]。它的工作原理是这样的 -

```
nums = Array.[](1, 2, 3, 4,5)

```

数组创建的另一种形式如下 -

```
nums = Array[1, 2, 3, 4,5]

```

*核心 Ruby 中可用的内核*模块有一个 Array 方法，该方法仅接受单个参数。在这里，该方法采用范围作为参数来创建数字数组 -

[*现场演示*](http://tpcg.io/himcfd) *```
#!/usr/bin/ruby

digits = Array(0..9)
puts "#{digits}"

```

这将产生以下结果 -

```
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

```

## 数组内置方法

我们需要有一个 Array 对象的实例来调用 Array 方法。正如我们所看到的，以下是创建 Array 对象实例的方法 -

```
Array.[](...) [or] Array[...] [or] [...]

```

这将返回一个填充有给定对象的新数组。现在，使用创建的对象，我们可以调用任何可用的实例方法。例如 -

[*现场演示*](http://tpcg.io/6lKx3J) *```
#!/usr/bin/ruby

digits = Array(0..9)
num = digits.at(6)
puts "#{num}"

```

这将产生以下结果 -

```
6

```

 **| 先生。 | 方法与说明 |
| 1 | **数组和其他数组**返回一个新数组，其中包含两个数组共有的元素，没有重复项。 |
| 2 | **数组 * int [或] 数组 * str**返回一个通过连接 self 的 int 副本构建的新数组。使用字符串参数，相当于 self.join(str)。 |
| 3 | **数组 + 其他数组**返回通过将两个数组连接在一起生成第三个数组而构建的新数组。 |
| 4 | **数组 - other_array**返回一个新数组，它是原始数组的副本，删除也出现在 other_array 中的任何项目。 |
| 5 | **数组 <=> other_array**将 str 与 other_str 进行比较，返回 -1（小于）、0（等于）或 1（大于）。比较区分大小写。 |
| 6 | **数组&#124; 其他数组**通过将 array 与 other_array 连接并删除重复项来返回一个新数组。 |
| 7 | **数组 << 对象**Pushes the given object onto the end of array. This expression returns the array itself, so several appends may be chained together. |
| 8 | **array <=> other_array**Returns an integer (-1, 0, or +1) if this array is less than, equal to, or greater than other_array. |
| 9 | **array == other_array**Two arrays are equal if they contain the same number of elements and if each element is equal to (according to Object.==) the corresponding element in the other array. |
| 10 | **array[index] [or] array[start, length] [or]****array[range] [or] array.slice(index) [or]****array.slice(start, length) [or] array.slice(range)**Returns the element at *index*, or returns a subarray starting at *start* and continuing for *length* elements, or returns a subarray specified by *range*. Negative indices count backward from the end of the array (-1 is the last element). Returns *nil* if the index (or starting index) is out of range. |
| 11 | **array[index] = obj [or]****array[start, length] = obj or an_array or nil [or]****array[range] = obj or an_array or nil**Sets the element at *index*, or replaces a subarray starting at *start* and continuing for *length* elements, or replaces a subarray specified by *range*. If indices are greater than the current capacity of the array, the array grows automatically. Negative indices will count backward from the end of the array. Inserts elements if *length* is zero. If *nil* is used in the second and third form, deletes elements from *self*. |
| 12 | **array.abbrev(pattern = nil)**Calculates the set of unambiguous abbreviations for the strings in *self*. If passed a pattern or a string, only the strings matching the pattern or starting with the string are considered. |
| 13 | **array.assoc(obj)**Searches through an array whose elements are also arrays comparing obj with the first element of each contained array using obj.==. Returns the first contained array that matches or *nil* if no match is found. |
| 14 | **array.at(index)**Returns the element at index. A negative index counts from the end of self. Returns nil if the index is out of range. |
| 15 | **array.clear**Removes all elements from array. |
| 16 | **array.collect { &#124;item&#124; block } [or]****array.map { &#124;item&#124; block }**Invokes block once for each element of *self*. Creates a new array containing the values returned by the block. |
| 17 | **array.collect! { &#124;item&#124; block } [or]****array.map! { &#124;item&#124; block }**Invokes *block* once for each element of *self*, replacing the element with the value returned by *block*. |
| 18 | **array.compact**Returns a copy of *self* with all *nil* elements removed. |
| 19 | **array.compact!**Removes *nil* elements from array. Returns *nil* if no changes were made. |
| 20 | **array.concat(other_array)**Appends the elements in other_array to *self*. |
| 21 | **array.delete(obj) [or]****array.delete(obj) { block }**Deletes items from *self* that are equal to *obj*. If the item is not found, returns *nil*. If the optional code *block* is given, returns the result of *block* if the item is not found. |
| 22 | **array.delete_at(index)**Deletes the element at the specified *index*, returning that element, or *nil* if the index is out of range. |
| 23 | **array.delete_if { &#124;item&#124; block }**Deletes every element of *self* for which *block* evaluates to true. |
| 24 | **array.each { &#124;item&#124; block }**Calls *block* once for each element in *self*, passing that element as a parameter. |
| 25 | **array.each_index { &#124;index&#124; block }**Same as Array#each, but passes the *index* of the element instead of the element itself. |
| 26 | **array.empty?**Returns true if the self array contains no elements. |
| 27 | **array.eql?(other)**Returns true if *array* and *other* are the same object, or are both arrays with the same content. |
| 28 | **array.fetch(index) [or]****array.fetch(index, default) [or]****array.fetch(index) { &#124;index&#124; block }**Tries to return the element at position *index*. If *index* lies outside the array, the first form throws an *IndexError* exception, the second form returns *default*, and the third form returns the value of invoking *block*, passing in *index*. Negative values of *index* count from the end of the array. |
| 29 | **array.fill(obj) [or]****array.fill(obj, start [, length]) [or]****array.fill(obj, range) [or]****array.fill { &#124;index&#124; block } [or]****array.fill(start [, length] ) { &#124;index&#124; block } [or]****array.fill(range) { &#124;index&#124; block }**The first three forms set the selected elements of *self* to *obj*. A start of *nil* is equivalent to zero. A length of *nil* is equivalent to *self.length*. The last three forms *fill* the array with the value of the block. The *block* is passed with the absolute index of each element to be filled. |
| 30 | **array.first [or]****array.first(n)**Returns the first element, or the first *n* elements, of the array. If the array is empty, the first form returns *nil*, and the second form returns an empty array. |
| 31 | **array.flatten**Returns a new array that is a one-dimensional flattening of this array (recursively). |
| 32 | **array.flatten!**Flattens *array* in place. Returns *nil* if no modifications were made. (array contains no subarrays.) |
| 33 | **array.frozen?**Returns true if *array* is frozen (or temporarily frozen while being sorted). |
| 34 | **array.hash**Computes a hash-code for array. Two arrays with the same content will have the same hash code. |
| 35 | **array.include?(obj)**Returns true if *obj* is present in *self*, false otherwise. |
| 36 | **array.index(obj)**Returns the *index* of the first object in *self* that is == to obj. Returns *nil* if no match is found. |
| 37 | **array.indexes(i1, i2, ... iN) [or]****array.indices(i1, i2, ... iN)**This methods is deprecated in latest version of Ruby so please use Array#values_at. |
| 38 | **array.indices(i1, i2, ... iN) [or]****array.indexes(i1, i2, ... iN)**This methods is deprecated in latest version of Ruby so please use Array#values_at. |
| 39 | **array.insert(index, obj...)**Inserts the given values before the element with the given *index* (which may be negative). |
| 40 | **array.inspect**Creates a printable version of array. |
| 41 | **array.join(sep = $,)**Returns a string created by converting each element of the array to a string, separated by *sep*. |
| 42 | **array.last [or] array.last(n)**Returns the last element(s) of *self*. If array is *empty*, the first form returns *nil*. |
| 43 | **array.length**Returns the number of elements in *self*. May be zero. |
| 44 | **array.map { &#124;item&#124; block } [or]****array.collect { &#124;item&#124; block }**Invokes *block* once for each element of *self*. Creates a *new* array containing the values returned by the block. |
| 45 | **array.map! { &#124;item&#124; block } [or]****array.collect! { &#124;item&#124; block }**Invokes *block* once for each element of *array*, replacing the element with the value returned by block. |
| 46 | **array.nitems**Returns the number of non-nil elements in *self*. May be zero. |
| 47 | **array.pack(aTemplateString)**Packs the contents of array into a binary sequence according to the directives in a TemplateString. Directives A, a, and Z may be followed by a count, which gives the width of the resulting field. The remaining directives also may take a count, indicating the number of array elements to convert. If the count is an asterisk (*), all remaining array elements will be converted. Any of the directives is still may be followed by an underscore (_) to use the underlying platform's native size for the specified type; otherwise, they use a platform independent size. Spaces are ignored in the template string. |
| 48 | **array.pop**Removes the last element from *array* and returns it, or *nil* if *array* is empty. |
| 49 | **array.push(obj, ...)**Pushes (appends) the given obj onto the end of this array. This expression returns the array itself, so several appends may be chained together. |
| 50 | **array.rassoc(key)**Searches through the array whose elements are also arrays. Compares *key* with the second element of each contained array using ==. Returns the first contained array that matches. |
| 51 | **array.reject { &#124;item&#124; block }**Returns a new array containing the items *array* for which the block is not *true*. |
| 52 | **array.reject! { &#124;item&#124; block }**Deletes elements from *array* for which the block evaluates to *true*, but returns *nil* if no changes were made. Equivalent to Array#delete_if. |
| 53 | **array.replace(other_array)**Replaces the contents of *array* with the contents of *other_array*, truncating or expanding if necessary. |
| 54 | **array.reverse**Returns a new array containing array's elements in reverse order. |
| 55 | **array.reverse!**Reverses *array* in place. |
| 56 | **array.reverse_each {&#124;item&#124; block }**Same as Array#each, but traverses *array* in reverse order. |
| 57 | **array.rindex(obj)**Returns the index of the last object in array == to obj. Returns *nil* if no match is found. |
| 58 | **array.select {&#124;item&#124; block }**Invokes the block passing in successive elements from array, returning an array containing those elements for which the block returns a *true* value. |
| 59 | **array.shift**Returns the first element of *self* and removes it (shifting all other elements down by one). Returns *nil* if the array is empty. |
| 60 | **array.size**Returns the length of *array* (number of elements). Alias for length. |
| 61 | **array.slice(index) [or] array.slice(start, length) [or]****array.slice(range) [or] array[index] [or]****array[start, length] [or] array[range]**Returns the element at *index*, or returns a subarray starting at *start* and continuing for *length* elements, or returns a subarray specified by *range*. Negative indices count backward from the end of the array (-1 is the last element). Returns *nil* if the *index* (or starting index) are out of range. |
| 62 | **array.slice!(index) [or] array.slice!(start, length) [or]****array.slice!(range)**Deletes the element(s) given by an *index* (optionally with a length) or by a *range*. Returns the deleted object, subarray, or *nil* if *index* is out of range. |
| 63 | **array.sort [or] array.sort { &#124; a,b &#124; block }**Returns a new array created by sorting self. |
| 64 | **array.sort! [or] array.sort! { &#124; a,b &#124; block }**Sorts self. |
| 65 | **array.to_a**Returns *self*. If called on a subclass of *Array*, converts the receiver to an Array object. |
| 66 | **array.to_ary**Returns self. |
| 67 | **array.to_s**Returns self.join. |
| 68 | **array.transpose**Assumes that self is an array of arrays and transposes the rows and columns. |
| 69 | **array.uniq**Returns a new array by removing duplicate values in *array*. |
| 70 | **array.uniq!**Removes duplicate elements from *self*. Returns *nil* if no changes are made (that is, no duplicates are found). |
| 71 | **array.unshift(obj, ...)**Prepends objects to the front of array, other elements up one. |
| 72 | **array.values_at(selector,...)**Returns an array containing the elements in self corresponding to the given *selector* (one or more). The selectors may be either integer indices or ranges. |
| 73 | **array.zip(arg, ...) [or]****array.zip(arg, ...){ &#124; arr &#124; block }**Converts any arguments to arrays, then merges elements of *array* with corresponding elements from each argument. |**  **## 数组包指令

 **| Sr.No. | Directive & Description |
| 1 | **@**Moves to absolute position. |
| 2 | **A**ASCII string (space padded, count is width). |
| 3 | **a**ASCII string (null padded, count is width). |
| 4 | **B**string (descending bit order). |
| 5 | **b**Bit string (ascending bit order). |
| 6 | **C**Unsigned char. |
| 7 | **c**Char. |
| 8 | **D, d**Double-precision float, native format. |
| 9 | **E**Double-precision float, little-endian byte order. |
| 10 | **e**Single-precision float, little-endian byte order. |
| 11 | **F, f**Single-precision float, native format. |
| 12 | **G**Double-precision float, network (big-endian) byte order. |
| 13 | **g**Single-precision float, network (big-endian) byte order. |
| 14 | **H**Hex string (high nibble first). |
| 15 | **h**Hex string (low nibble first). |
| 16 | **I**Unsigned integer. |
| 17 | **i**Integer. |
| 18 | **L**Unsigned long. |
| 19 | **l**Long. |
| 20 | **M**Quoted printable, MIME encoding (see RFC 2045). |
| 21 | **m**Base64-encoded string. |
| 22 | **N**Long, network (big-endian) byte order. |
| 23 | **n**Short, network (big-endian) byte order. |
| 24 | **P**Pointer to a structure (fixed-length string). |
| 25 | **p**Pointer to a null-terminated string. |
| 26 | **Q, q**64-bit number. |
| 27 | **S**Unsigned short. |
| 28 | **s**Short. |
| 29 | **U**UTF-8. |
| 30 | **u**UU-encoded string. |
| 31 | **V**Long, little-endian byte order. |
| 32 | **v**Short, little-endian byte order. |
| 33 | **w**BER-compressed integer \fnm. |
| 34 | **X**Back up a byte. |
| 35 | **x**Null byte. |
| 36 | **Z**Same as a, except that null is added with *. |**  **### 例子

尝试以下示例来打包各种数据。

[*现场演示*](http://tpcg.io/nqOZs6) *```
a = [ "a", "b", "c" ]
n = [ 65, 66, 67 ]
puts a.pack("A3A3A3")   #=> "a  b  c  "
puts a.pack("a3a3a3")   #=> "a\000\000b\000\000c\000\000"
puts n.pack("ccc")      #=> "ABC"

```

这将产生以下结果 -

```
a  b  c
abc
ABC

```**********