# Ruby - 哈希

哈希是键值对的集合，如下所示：`"employee"=>"salary"`。它类似于数组，不同之处在于索引是通过任何对象类型的任意键而不是整数索引完成的。

通过键或值遍历哈希的顺序可能看起来是任意的，并且通常不符合插入顺序。如果您尝试使用不存在的键访问哈希，该方法将返回`nil`。

## 创建哈希

与数组一样，有多种方法可以创建哈希值。您可以使用`new`类方法创建一个空哈希：

```ruby
months = Hash.new
```

您还可以使用`new`创建一个具有默认值的哈希值，否则就是`nil`：

```ruby
months = Hash.new( "month" )

or

months = Hash.new "month"
```

当您访问哈希中具有默认值的任何键时，如果该键或值不存在，则访问哈希将返回默认值。

[现场演示](http://tpcg.io/9YiCGz)

```ruby
#!/usr/bin/ruby

months = Hash.new( "month" )

puts "#{months[0]}"
puts "#{months[72]}"
```

这将产生以下结果：

```
month
month
```

[现场演示](http://tpcg.io/3WNXbF)

```ruby
#!/usr/bin/ruby

H = Hash["a" => 100, "b" => 200]

puts "#{H['a']}"
puts "#{H['b']}"
```

这将产生以下结果：

```
100
200
```

您可以使用任何 Ruby 对象作为键或值，甚至是数组，因此以下示例是有效的：

```ruby
[1,"jan"] => "January"
```

## 哈希内置方法

我们需要有一个`Hash`对象的实例来调用`Hash`方法。正如我们所看到的，以下是创建`Hash`对象实例的方法：

```ruby
Hash[[key =>|, value]* ] or

Hash.new [or] Hash.new(obj) [or]
Hash.new { |hash, key| block }
```

这将返回一个用给定对象填充的新哈希。现在使用创建的对象，我们可以调用任何可用的实例方法。例如：

[现场演示](http://tpcg.io/N3WiAX)

```ruby
#!/usr/bin/ruby

$, = ", "
months = Hash.new( "month" )
months = {"1" => "January", "2" => "February"}

keys = months.keys
puts "#{keys}"
```

这将产生以下结果：

```
["1", "2"]
```

以下是公共哈希方法（假设`hash`是一个数组对象）：

| 序号 | 方法与说明 |
| :--- | :--- |
| 1 | `hash == other_hash`<br>根据两个哈希是否具有相同数量的键值对以及键值对是否与每个哈希中的相应对匹配来测试两个哈希是否相等。 |
| 2 | `hash[key]`<br>使用键引用散列中的值。如果未找到该键，则返回默认值。 |
| 3 | `hash[key] = value`<br>将`value`给出的值与`key`给出的键相关联。 |
| 4 | `hash.clear`<br>从哈希中删除所有键值对。 |
| 5 | `hash.default(key = nil)`<br>返回`hash`的默认值，如果`default=`未设置则返回`nil`。（如果`hash`中不存在该键，`[]`返回默认值。） |
| 6 | `hash.default = obj`<br>设置`hash`的默认值。 |
| 7 | `hash.default_proc`<br>如果哈希是由块创建的，则返回块。 |
| 8 | `hash.delete(key) [或]`<br>`hash.delete(key) { |key| block }`<br>按`key`从`hash`中删除键值对。如果使用块，则在未找到对时返回块的结果。比较`delete_if`。 |
| 9 | `hash.delete_if { |key, value| block }`<br>对于块评估为`true`的每一对，从`hash`中删除一个键值对。 |
| 10 | `hash.each { |key, value| block }`<br>迭代`hash`，为每个键调用一次块，并将键值作为二元素数组传递。 |
| 11 | `hash.each_key { |key| block }`<br>迭代`hash`，为每个键调用一次块，并将`key`作为参数传递。 |
| 12 | `hash.each_pair { |key, value| block }`<br>迭代`hash`，为每个`key`调用一次块，并将`key`和`value`作为参数传递。 |
| 13 | `hash.each_value { |value| block }`<br>迭代`hash`，为每个`key`调用一次块，并将`value`作为参数传递。 |
| 14 | `hash.empty?`<br>测试`hash`是否为空（不包含键值对），返回`true`或`false`。 |
| 15 | `hash.fetch(key [, default] ) [或]`<br>`hash.fetch(key) { | key| block }`<br>返回给定`key`的`hash`值。如果找不到`key`，并且没有其他参数，则会引发`IndexError`异常；如果给出`default`，则返回；如果指定了可选块，则返回其结果。 |
| 16 | `hash.has_key?(key) [或] hash.include?(key) [或]`<br>`hash.key?(key) [或] hash.member?(key)`<br>测试给定的`key`是否存在于哈希中，返回`true`或`false`。 |
| 17 | `hash.has_value?(value)`<br>测试`hash`是否包含给定`value`。 |
| 18 | `hash.index(value)`<br>返回哈希中给定`value`的`key`，如果没有找到匹配值则返回`nil`。 |
| 19 | `hash.indexes(keys)`<br>返回一个由给定键的值组成的新数组。将为未找到的键插入默认值。此方法已被弃用。使用`select`。 |
| 20 | `hash.indices(keys)`<br>返回一个由给定键的值组成的新数组。将为未找到的键插入默认值。此方法已被弃用。使用`select`。 |
| 21 | `hash.inspect`<br>返回哈希的漂亮打印字符串版本。 |
| 22 | `hash.invert`<br>创建一个新的`hash`，反转`hash`中的`key`和`value`；也就是说，在新的哈希中，`hash`中的键变成值，值变成键。 |
| 23 | `hash.keys`<br>使用`hash`中的键创建一个新数组。 |
| 24 | `hash.length`<br>以整数形式返回`hash`的大小或长度。 |
| 25 | `hash.merge(other_hash) [或]`<br>`hash.merge(other_hash) { |key, oldval, newval| block }`<br>返回一个包含`hash`和`other_hash`内容的新哈希，用`other_hash`中的重复键覆盖`hash`中的对。 |
| 26 | `hash.merge!(other_hash) [或]`<br>`hash.merge!(other_hash) { |key, oldval, newval| block }`<br>与`merge`相同，但更改是就地完成的。 |
| 27 | `hash.rehash`<br>根据每个`key`的当前值重建`hash`。如果值在插入后发生了变化，则此方法会重新索引`hash`。 |
| 28 | `hash.reject { |key, value| block }`<br>为块评估为`true`的每一对创建一个新的`hash`。 |
| 29 | `hash.reject! { |key, value| block }`<br>与`reject`相同，但进行了适当的更改。 |
| 30 | `hash.replace(other_hash)`<br>将`hash`的内容替换为`other_hash`的内容。 |
| 31 | `hash.select { |key, value| block }`<br>返回一个新数组，该数组由块返回`true`的`hash`中的键值对组成。 |
| 32 | `hash.shift`<br>从`hash`中删除键值对，并将其作为二元素数组返回。 |
| 33 | `hash.size`<br>以整数形式返回`hash`的`size`或长度。 |
| 34 | `hash.sort`<br>将`hash`转换为包含键值对数组的二维数组，然后将其作为数组进行排序。 |
| 35 | `hash.store(key, value)`<br>在`hash`中存储键值对。 |
| 36 | `hash.to_a`<br>从哈希创建二维数组。每个键/值对都被转换为一个数组，所有这些数组都存储在一个包含数组中。 |
| 37 | `hash.to_hash`<br>返回`hash`（自身）。 |
| 38 | `hash.to_s`<br>将`hash`转换为数组，然后将该数组转换为字符串。 |
| 39 | `hash.update(other_hash) [或]`<br>`hash.update(other_hash) {|key, oldval, newval| block}`<br>返回一个包含`hash`和`other_hash`内容的新哈希，用`other_hash`中的重复键覆盖`hash`中的对。 |
| 40 | `hash.value?(value)`<br>测试`hash`是否包含给定`value`。 |
| 41 | `hash.values`<br>返回一个包含`hash`的所有值的新数组。 |
| 42 | `hash.values_at(obj, ...)`<br>返回一个新数组，其中包含与给定键关联的`hash`值。 |