# Ruby - 数组

Ruby 数组是任何对象的有序、整数索引的集合。数组中的每个元素都与索引相关联并由索引引用。

数组索引从 0 开始，如 C 或 Java 中一样。假定相对于数组末尾的负索引 --- 即，索引 -1 表示数组的最后一个元素，-2 表示数组中倒数第二个元素，依此类推。

Ruby 数组可以保存 `String`、`Integer`、`Fixnum`、`Hash`、`Symbol` 等对象，甚至其他 `Array` 对象。Ruby 数组不像其他语言中的数组那么严格。Ruby 数组在向其中添加元素时会自动增长。

## 创建数组

创建或初始化数组的方法有很多种。一种方法是使用 `new` 类方法 -
```ruby
names = Array.new
```

您可以在创建数组时设置数组的大小 -
```ruby
names = Array.new(20)
```
数组 `names` 现在的大小或长度为 20 个元素。您可以使用 `size` 或 `length` 方法返回数组的大小 -

[现场演示](http://tpcg.io/yoJxqB)
```ruby
#!/usr/bin/ruby

names = Array.new(20)
puts names.size # 这将返回 20
puts names.length # 这也返回 20
```

这将产生以下结果 -
```
20
20
```

您可以为数组中的每个元素分配一个值，如下所示 -

[现场演示](http://tpcg.io/2Dqg6L)
```ruby
#!/usr/bin/ruby

names = Array.new(4, "mac")
puts "#{names}"
```

这将产生以下结果 -
```
["mac", "mac", "mac", "mac"]
```

您还可以使用带有 `new` 的块，用该块的计算结果填充每个元素 -

[现场演示](http://tpcg.io/FxDTpN)
```ruby
#!/usr/bin/ruby

nums = Array.new(10) { |e| e = e * 2 }
puts "#{nums}"
```

这将产生以下结果 -
```
[0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
```

`Array` 还有另一种方法，`[]`。它的工作原理是这样的 -
```ruby
nums = Array.[](1, 2, 3, 4, 5)
```

数组创建的另一种形式如下 -
```ruby
nums = Array[1, 2, 3, 4, 5]
```

核心 `Ruby` 中可用的 `Kernel` 模块有一个 `Array` 方法，该方法仅接受单个参数。在这里，该方法采用范围作为参数来创建数字数组 -

[现场演示](http://tpcg.io/himcfd)
```ruby
#!/usr/bin/ruby

digits = Array(0..9)
puts "#{digits}"
```

这将产生以下结果 -
```
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

## 数组内置方法

我们需要有一个 `Array` 对象的实例来调用 `Array` 方法。正如我们所看到的，以下是创建 `Array` 对象实例的方法 -
```ruby
Array.[](...) 或 Array[...] 或 [...]
```
这将返回一个填充有给定对象的新数组。现在，使用创建的对象，我们可以调用任何可用的实例方法。例如 -

[现场演示](http://tpcg.io/6lKx3J)
```ruby
#!/usr/bin/ruby

digits = Array(0..9)
num = digits.at(6)
puts "#{num}"
```

这将产生以下结果 -
```
6
```

| 序号 | 方法与说明 |
| :--- | :--- |
| 1 | `Array & other_array` 返回一个新数组，其中包含两个数组共有的元素，没有重复项。 |
| 2 | `Array * int` 或 `Array * str` 返回一个通过连接 `self` 的 `int` 副本构建的新数组。使用字符串参数，相当于 `self.join(str)`。 |
| 3 | `Array + other_array` 返回通过将两个数组连接在一起生成第三个数组而构建的新数组。 |
| 4 | `Array - other_array` 返回一个新数组，它是原始数组的副本，删除也出现在 `other_array` 中的任何项目。 |
| 5 | `Array <=> other_array` 将 `str` 与 `other_str` 进行比较，返回 -1（小于）、0（等于）或 1（大于）。比较区分大小写。 |
| 6 | `Array | other_array` 通过将 `array` 与 `other_array` 连接并删除重复项来返回一个新数组。 |
| 7 | `Array << object` Pushes the given object onto the end of array. This expression returns the array itself, so several appends may be chained together. |
| 8 | `array <=> other_array` Returns an integer (-1, 0, or +1) if this array is less than, equal to, or greater than `other_array`. |
| 9 | `array == other_array` Two arrays are equal if they contain the same number of elements and if each element is equal to (according to `Object.==`) the corresponding element in the other array. |
| 10 | `array[index]` 或 `array[start, length]` 或 `array[range]` 或 `array.slice(index)` 或 `array.slice(start, length)` 或 `array.slice(range)` Returns the element at `index`, or returns a subarray starting at `start` and continuing for `length` elements, or returns a subarray specified by `range`. Negative indices count backward from the end of the array (-1 is the last element). Returns `nil` if the index (or starting index) is out of range. |
| 11 | `array[index] = obj` 或 `array[start, length] = obj or an_array or nil` 或 `array[range] = obj or an_array or nil` Sets the element at `index`, or replaces a subarray starting at `start` and continuing for `length` elements, or replaces a subarray specified by `range`. If indices are greater than the current capacity of the array, the array grows automatically. Negative indices will count backward from the end of the array. Inserts elements if `length` is zero. If `nil` is used in the second and third form, deletes elements from `self`. |
| 12 | `array.abbrev(pattern = nil)` Calculates the set of unambiguous abbreviations for the strings in `self`. If passed a pattern or a string, only the strings matching the pattern or starting with the string are considered. |
| 13 | `array.assoc(obj)` Searches through an array whose elements are also arrays comparing `obj` with the first element of each contained array using `obj.==`. Returns the first contained array that matches or `nil` if no match is found. |
| 14 | `array.at(index)` Returns the element at `index`. A negative index counts from the end of `self`. Returns `nil` if the index is out of range. |
| 15 | `array.clear` Removes all elements from `array`. |
| 16 | `array.collect { |item| block }` 或 `array.map { |item| block }` Invokes `block` once for each element of `self`. Creates a new array containing the values returned by the block. |
| 17 | `array.collect! { |item| block }` 或 `array.map! { |item| block }` Invokes `block` once for each element of `self`, replacing the element with the value returned by `block`. |
| 18 | `array.compact` Returns a copy of `self` with all `nil` elements removed. |
| 19 | `array.compact!` Removes `nil` elements from `array`. Returns `nil` if no changes were made. |
| 20 | `array.concat(other_array)` Appends the elements in `other_array` to `self`. |
| 21 | `array.delete(obj)` 或 `array.delete(obj) { block }` Deletes items from `self` that are equal to `obj`. If the item is not found, returns `nil`. If the optional code `block` is given, returns the result of `block` if the item is not found. |
| 22 | `array.delete_at(index)` Deletes the element at the specified `index`, returning that element, or `nil` if the index is out of range. |
| 23 | `array.delete_if { |item| block }` Deletes every element of `self` for which `block` evaluates to true. |
| 24 | `array.each { |item| block }` Calls `block` once for each element in `self`, passing that element as a parameter. |
| 25 | `array.each_index` Calls `block` once for each index in `self`, passing that index as a parameter. |

# Ruby数组方法参考

## `each_index { |index| block }`
与 `Array#each` 相同，但传递的是元素的索引而非元素本身。

## `array.empty?`
如果 `self` 数组不包含任何元素，则返回 `true`。

## `array.eql?(other)`
如果 `array` 和 `other` 是同一个对象，或者是内容相同的两个数组，则返回 `true`。

## `array.fetch(index)` 或 `array.fetch(index, default)` 或 `array.fetch(index) { |index| block }`
尝试返回位于位置 `index` 的元素。如果 `index` 超出数组范围，第一种形式会抛出 `IndexError` 异常，第二种形式返回 `default`，第三种形式返回调用 `block`（传入 `index`）的值。`index` 的负值从数组末尾开始计数。

## `array.fill(obj)` 或 `array.fill(obj, start [, length])` 或 `array.fill(obj, range)` 或 `array.fill { |index| block }` 或 `array.fill(start [, length]) { |index| block }` 或 `array.fill(range) { |index| block }`
前三种形式将 `self` 的选定元素设置为 `obj`。`start` 为 `nil` 等同于零。`length` 为 `nil` 等同于 `self.length`。后三种形式用 `block` 的值填充数组。`block` 会接收到每个待填充元素的绝对索引。

## `array.first` 或 `array.first(n)`
返回数组的第一个元素，或前 `n` 个元素。如果数组为空，第一种形式返回 `nil`，第二种形式返回一个空数组。

## `array.flatten`
返回一个新数组，该数组是此数组的一维化（递归地）。

## `array.flatten!`
原地展平 `array`。如果没有进行任何修改，则返回 `nil`（即数组不包含子数组）。

## `array.frozen?`
如果 `array` 被冻结（或在排序时被临时冻结），则返回 `true`。

## `array.hash`
计算数组的哈希码。内容相同的两个数组将具有相同的哈希码。

## `array.include?(obj)`
如果 `obj` 存在于 `self` 中，则返回 `true`，否则返回 `false`。

## `array.index(obj)`
返回 `self` 中第一个与 `obj` 相等（`==`）的对象的索引。如果未找到匹配项，则返回 `nil`。

## `array.indexes(i1, i2, ... iN)` 或 `array.indices(i1, i2, ... iN)`
此方法在最新版本的 Ruby 中已弃用，请使用 `Array#values_at`。

## `array.indices(i1, i2, ... iN)` 或 `array.indexes(i1, i2, ... iN)`
此方法在最新版本的 Ruby 中已弃用，请使用 `Array#values_at`。

## `array.insert(index, obj...)`
在给定索引 `index`（可以是负数）的元素之前插入给定的值。

## `array.inspect`
创建 `array` 的可打印版本。

## `array.join(sep = $,)`
通过将数组的每个元素转换为字符串，并用 `sep` 分隔，返回一个创建的字符串。

## `array.last` 或 `array.last(n)`
返回 `self` 的最后一个或最后 `n` 个元素。如果数组为空，第一种形式返回 `nil`。

## `array.length`
返回 `self` 中的元素数量。可能为零。

## `array.map { |item| block }` 或 `array.collect { |item| block }`
为 `self` 的每个元素调用一次 `block`。创建一个包含 `block` 返回值的新数组。

## `array.map! { |item| block }` 或 `array.collect! { |item| block }`
为 `array` 的每个元素调用一次 `block`，并用 `block` 返回的值替换该元素。

## `array.nitems`
返回 `self` 中非 `nil` 元素的数量。可能为零。

## `array.pack(aTemplateString)`
根据模板字符串 `aTemplateString` 中的指令，将 `array` 的内容打包成二进制序列。指令 `A`、`a` 和 `Z` 后面可以跟一个计数，用于指定结果字段的宽度。其余指令也可以带一个计数，表示要转换的数组元素数量。

如果计数是星号（`*`），则所有剩余的数组元素都将被转换。任何指令后面仍可以跟一个下划线（`_`）以使用底层平台的原生大小来指定类型；否则，它们使用平台无关的大小。模板字符串中的空格会被忽略。

## `array.pop`
从 `array` 中移除最后一个元素并返回它，如果 `array` 为空则返回 `nil`。

## `array.push(obj, ...)`
将给定的 `obj` 推入（追加）到此数组的末尾。此表达式返回数组本身，因此可以链式进行多次追加。

## `array.rassoc(key)`
遍历元素也是数组的数组。使用 `==` 将 `key` 与每个内部数组的第二个元素进行比较。返回第一个匹配的内部数组。

## `array.reject { |item| block }`
返回一个新数组，包含 `array` 中那些 `block` 返回值不为 `true` 的元素。

## `array.reject! { |item| block }`
从 `array` 中删除那些 `block` 求值为 `true` 的元素，但如果未做任何更改则返回 `nil`。等同于 `Array#delete_if`。

## `array.replace(other_array)`
用 `other_array` 的内容替换 `array` 的内容，必要时进行截断或扩展。

## `array.reverse`
返回一个新数组，其中包含 `array` 的元素，顺序相反。

## `array.reverse!`
原地反转 `array`。

## `array.reverse_each { |item| block }`
与 `Array#each` 相同，但以相反的顺序遍历 `array`。

## `array.rindex(obj)`
返回数组中最后一个与 `obj` 相等（`==`）的对象的索引。如果未找到匹配项，则返回 `nil`。

## `array.select { |item| block }`
调用 `block`，依次传入 `array` 中的元素，返回一个包含那些 `block` 返回值为 `true` 的元素的数组。

## `array.shift`
返回 `self` 的第一个元素并将其移除（所有后续元素前移一位）。如果数组为空，则返回 `nil`。

## `array.size`
返回 `array` 的长度（元素数量）。是 `length` 的别名。

## `array.slice(index)` 或 `array.slice(start, length)` 或 `array.slice(range)` 或 `array[index]` 或 `array[start, length]` 或 `array[range]`
返回位于 `index` 的元素，或返回从 `start` 开始、长度为 `length` 的子数组，或返回由 `range` 指定的子数组。负索引从数组末尾开始计数（`-1` 是最后一个元素）。如果 `index`（或起始索引）超出范围，则返回 `nil`。

## `array.slice!(index)` 或 `array.slice!(start, length)` 或 `array.slice!(range)`
删除由 `index`（可选带长度）或 `range` 指定的元素。返回被删除的对象、子数组，如果 `index` 超出范围则返回 `nil`。

## `array.sort` 或 `array.sort { | a,b | block }`
返回一个通过排序 `self` 创建的新数组。

## `array.sort!` 或 `array.sort! { | a,b | block }`
对 `self` 进行排序。

## `array.to_a`
返回 `self`。如果在 `Array` 的子类上调用，会将接收者转换为 `Array` 对象。

## `array.to_ary`
返回 `self`。

## `array.to_s`
返回 `self.join`。

## `array.transpose`
假设 `self` 是一个数组的数组，并转置行和列。

## `array.uniq`
通过移除 `array` 中的重复值，返回一个新数组。

## `array.uniq!`
从 `self` 中移除重复元素。如果没有进行任何更改（即未找到重复项），则返回 `nil`。

## `array.unshift(obj, ...)`
将对象前置到 `array` 的开头，其他元素上移一位。

## `array.values_at(selector,...)`
返回一个数组，包含 `self` 中与给定的一个或多个 `selector` 对应的元素。选择器可以是整数索引或范围。

## `array.zip(arg, ...)` 或 `array.zip(arg, ...)`
将 `self` 的每个元素与来自每个参数数组的相应元素配对，返回一个新数组。如果参数少于 `self` 的长度，则 `nil` 值用于缺失的元素。如果参数多于 `self` 的长度，则 `nil` 值用于 `self` 的缺失元素。

## 数组包指令

| Sr.No. | Directive & Description |
| :--- | :--- |
| 1 | `@` Moves to absolute position. |
| 2 | `A` ASCII string (space padded, count is width). |
| 3 | `a` ASCII string (null padded, count is width). |
| 4 | `B` string (descending bit order). |
| 5 | `b` Bit string (ascending bit order). |
| 6 | `C` Unsigned char. |
| 7 | `c` Char. |
| 8 | `D, d` Double-precision float, native format. |
| 9 | `E` Double-precision float, little-endian byte order. |
| 10 | `e` Single-precision float, little-endian byte order. |
| 11 | `F, f` Single-precision float, native format. |
| 12 | `G` Double-precision float, network (big-endian) byte order. |
| 13 | `g` Single-precision float, network (big-endian) byte order. |
| 14 | `H` Hex string (high nibble first). |
| 15 | `h` Hex string (low nibble first). |
| 16 | `I` Unsigned integer. |
| 17 | `i` Integer. |
| 18 | `L` Unsigned long. |
| 19 | `l` Long. |
| 20 | `M` Quoted printable, MIME encoding (see RFC 2045). |
| 21 | `m` Base64-encoded string. |
| 22 | `N` Long, network (big-endian) byte order. |
| 23 | `n` Short, network (big-endian) byte order. |
| 24 | `P` Pointer to a structure (fixed-length string). |
| 25 | `p` Pointer to a null-terminated string. |
| 26 | `Q, q` 64-bit number. |
| 27 | `S` Unsigned short. |
| 28 | `s` Short. |
| 29 | `U` UTF-8. |
| 30 | `u` UU-encoded string. |
| 31 | `V` Long, little-endian byte order. |
| 32 | `v` Short, little-endian byte order. |
| 33 | `w` BER-compressed integer \fnm. |
| 34 | `X` Back up a byte. |
| 35 | `x` Null byte. |
| 36 | `Z` Same as `a`, except that null is added with *. |

### 例子

尝试以下示例来打包各种数据。

[*现场演示*](http://tpcg.io/nqOZs6)

```ruby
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
```