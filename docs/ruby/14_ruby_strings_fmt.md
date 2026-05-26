# Ruby - 字符串

Ruby 中的 `String` 对象保存并操作一个或多个字节的任意序列，通常表示代表人类语言的字符。

最简单的字符串文字用单引号（撇号字符）括起来。引号内的文本是字符串的值 -
```
'This is a simple Ruby string literal'
```

如果需要在单引号字符串文字中放置撇号，请在其前面添加反斜杠，以便 Ruby 解释器不会认为它终止了字符串 -
```
'Won\'t you read O\'Reilly\'s book?'
```

反斜杠还可以转义另一个反斜杠，因此第二个反斜杠本身不会被解释为转义字符。

以下是 Ruby 与字符串相关的功能。

## 表达替换

表达式替换是一种使用 `#{` 和 `}` 将任何 Ruby 表达式的值嵌入到字符串中的方法 -

[现场演示](http://tpcg.io/9FbDec)
```
#!/usr/bin/ruby

x, y, z = 12, 36, 72
puts "The value of x is #{ x }."
puts "The sum of x and y is #{ x + y }."
puts "The average was #{ (x + y + z)/3 }."
```

这将产生以下结果 -
```
The value of x is 12.
The sum of x and y is 48.
The average was 40.
```

## 通用分隔字符串

使用一般分隔字符串，您可以在一对匹配的任意分隔符内创建字符串，例如 `!`、`(`、`{`、`<` 等，前面带有百分号字符 (`%`)。`Q`、`q` 和 `x` 具有特殊含义.一般分隔字符串可以是 -
```
%{Ruby is fun.}  equivalent to "Ruby is fun."
%Q{ Ruby is fun. } equivalent to " Ruby is fun. "
%q[Ruby is fun.]  equivalent to a single-quoted string
%x!ls! equivalent to back tick command output `ls`
```

## 转义字符

**注意** - 在双引号字符串中，转义字符被解释；在单引号字符串中，会保留转义字符。

| 反斜杠表示法 | 十六进制字符 | 描述 |
| :--- | :--- | :--- |
| `\A` | `0x07` | 响铃或警报 |
| `\b` | `0x08` | 退格键 |
| `\cx` | | 控制-x |
| `\Cx` | | 控制-x |
| `\e` | `0x1b` | 逃脱 |
| `\F` | `0x0c` | 换页 |
| `\M-\Cx` | | 元控制-x |
| `\n` | `0x0a` | 新队 |
| `\nnn` | | 八进制表示法，其中 n 的范围为 0.7 |
| `\r` | `0x0d` | 回车符 |
| `\s` | `0x20` | 空间 |
| `\t` | `0x09` | 标签 |
| `\v` | `0x0b` | 垂直标签 |
| `\X` | | 字符x |
| `\xnn` | | 十六进制表示法，其中 n 的范围为 0.9、af 或 AF |

## 字符编码

Ruby 的默认字符集是 ASCII，其字符可以用单个字节表示。如果您使用 UTF-8 或其他现代字符集，则字符可能以一到四个字节表示。

您可以在程序开头使用 `$KCODE` 更改字符集，如下所示 -
```
$KCODE = 'u'
```

| 代码 | 说明 |
| :--- | :--- |
| `A` | ASCII（与无相同）。这是默认设置。 |
| `e` | 欧盟委员会。 |
| `n` | 无（与 ASCII 相同）。 |
| `u` | UTF-8。 |

## 字符串内置方法

我们需要有一个 `String` 对象的实例来调用 `String` 方法。以下是创建 `String` 对象实例的方法 -
```
new [String.new(str = "")]
```

这将返回一个新的字符串对象，其中包含 `str` 的副本。现在，使用 `str` 对象，我们都可以使用任何可用的实例方法。例如 -

[现场演示](http://tpcg.io/S94n0t)
```
#!/usr/bin/ruby

myStr = String.new("THIS IS TEST")
foo = myStr.downcase

puts "#{foo}"
```

这将产生以下结果 -
```
this is test
```

| 方法与说明 |
| :--- |
| `string % arg`<br>Formats a string using a format specification. arg must be an array if it contains more than one substitution. For information on the format specification, see sprintf under "Kernel Module." |
| `str * integer`<br>Returns a new string containing integer times str. In other words, str is repeated integer imes. |
| `str + other_str`<br>Concatenates other_str to str. |
| `str << obj`<br>Concatenates an object to str. If the object is a Fixnum in the range 0.255, it is converted to a character. Compare it with concat. |
| `str <=> other_str`<br>Compares str with other_str, returning -1 (less than), 0 (equal), or 1 (greater than). The comparison is case-sensitive. |
| `str == obj`<br>Tests str and obj for equality. If obj is not a String, returns false; returns true if str <=> obj returns 0. |
| `str =~ obj`<br>Matches str against a regular expression pattern obj. Returns the position where the match starts; otherwise, false. |
| `str.capitalize`<br>Capitalizes a string. |
| `str.capitalize!`<br>Same as capitalize, but changes are made in place. |
| `str.casecmp`<br>Makes a case-insensitive comparison of strings. |
| `str.center`<br>Centers a string. |
| `str.chomp`<br>Removes the record separator (`$/`), usually `\n`, from the end of a string. If no record separator exists, does nothing. |
| `str.chomp!`<br>Same as chomp, but changes are made in place. |
| `str.chop`<br>Removes the last character in str. |
| `str.chop!`<br>Same as chop, but changes are made in place. |
| `str.concat(other_str)`<br>Concatenates other_str to str. |
| `str.count(str, ...)`<br>Counts one or more sets of characters. If there is more than one set of characters, counts the intersection of those sets |
| `str.crypt(other_str)`<br>Applies a one-way cryptographic hash to str. The argument is the salt string, which should be two characters long, each character in the range a.z, A.Z, 0.9, . or /. |
| `str.delete(other_str, ...)`<br>Returns a copy of str with all characters in the intersection of its arguments deleted. |
| `str.delete!(other_str, ...)`<br>Same as delete, but changes are made in place. |
| `str.downcase`<br>Returns a copy of str with all uppercase letters replaced with lowercase. |
| `str.downcase!`<br>Same as downcase, but changes are made in place. |
| `str.dump`<br>Returns a version of str with all nonprinting characters replaced by \nnn notation and all special characters escaped. |
| `str.each(separator = $/) { |substr| block }`<br>Splits str using argument as the record separator (`$/` by default), passing each substring to the supplied block. |
| `str.each_byte { |fixnum| block }`<br>Passes each byte from str to the block, returning each byte as a decimal representation of the byte. |
| `str.each_line(separator=$/) { |substr| block }`<br>Splits str using argument as the record separator (`$/` by default), passing each substring to the supplied block. |
| `str.empty?`<br>Returns true if str is empty (has a zero length). |
| `str.eql?(other)`<br>Two strings are equal if they have the same length and content. |
| `str.gsub(pattern, replacement)` or `str.gsub(pattern) { |match| block }`<br>Returns a copy of str with all occurrences of pattern replaced with either replacement or the value of the block. The pattern will typically be a `Regexp`; if it is a `String` then no regular expression metacharacters will be interpreted (that is, `/\d/` will match a digit, but `'\d'` will match a backslash followed by a 'd') |

### 字符串方法参考

| 编号 | 方法与描述 |
| :--- | :--- |
| 30 | `str[fixnum]` 或 `str[fixnum,fixnum]` 或 `str[range]` 或 `str[regexp]` 或 `str[regexp, fixnum]` 或 `str[other_str]`<br>引用字符串 `str`，使用以下参数：一个 `Fixnum`，返回 `fixnum` 处的字符码；两个 `Fixnum`，返回从偏移量（第一个 `fixnum`）开始长度为（第二个 `fixnum`）的子字符串；`range`，返回该范围内的子字符串；`regexp` 返回匹配字符串的部分；`regexp` 与 `fixnum`，返回 `fixnum` 处的匹配数据；`other_str` 返回匹配 `other_str` 的子字符串。负的 `Fixnum` 从字符串末尾开始计数，`-1` 表示最后一个字符。 |
| 31 | `str[fixnum] = fixnum` 或 `str[fixnum] = new_str` 或 `str[fixnum, fixnum] = new_str` 或 `str[range] = aString` 或 `str[regexp] = new_str` 或 `str[regexp, fixnum] = new_str` 或 `str[other_str] = new_str`<br>替换（赋值）字符串的全部或部分。是 `slice!` 的同义词。 |
| 32 | `str.gsub!(pattern, replacement)` 或 `str.gsub!(pattern) { \|match\|block }`<br>原地执行 `String#gsub` 的替换操作，返回 `str`，如果没有执行任何替换则返回 `nil`。 |
| 33 | `str.hash`<br>基于字符串的长度和内容返回一个哈希值。 |
| 34 | `str.hex`<br>将 `str` 的起始字符视为十六进制数字字符串（可带可选的符号和 `0x` 前缀），并返回对应的数字。出错时返回 `0`。 |
| 35 | `str.include? other_str` 或 `str.include? fixnum`<br>如果 `str` 包含给定的字符串或字符，则返回 `true`。 |
| 36 | `str.index(substring [, offset])` 或 `str.index(fixnum [, offset])` 或 `str.index(regexp [, offset])`<br>返回给定子字符串、字符（`fixnum`）或模式（`regexp`）在 `str` 中第一次出现的索引。如果未找到则返回 `nil`。如果存在第二个参数，它指定在字符串中开始搜索的位置。 |
| 37 | `str.insert(index, other_str)`<br>在给定索引处的字符之前插入 `other_str`，修改 `str`。负索引从字符串末尾开始计数，并在给定字符之后插入。目的是插入一个字符串，使其起始于给定索引。 |
| 38 | `str.inspect`<br>返回 `str` 的可打印版本，其中特殊字符被转义。 |
| 39 | `str.intern` 或 `str.to_sym`<br>返回与 `str` 对应的符号（`Symbol`），如果该符号之前不存在则创建它。 |
| 40 | `str.length`<br>返回 `str` 的长度。可与 `size` 比较。 |
| 41 | `str.ljust(integer, padstr = ' ')`<br>如果 `integer` 大于 `str` 的长度，则返回一个长度为 `integer` 的新字符串，其中 `str` 左对齐并用 `padstr` 填充；否则，返回 `str`。 |
| 42 | `str.lstrip`<br>返回一个移除了前导空白的 `str` 副本。 |
| 43 | `str.lstrip!`<br>从 `str` 中移除前导空白，如果没有更改则返回 `nil`。 |
| 44 | `str.match(pattern)`<br>将 `pattern` 转换为 `Regexp`（如果它还不是），然后在其上调用 `match` 方法于 `str`。 |
| 45 | `str.oct`<br>将 `str` 的起始字符视为八进制数字字符串（可带可选的符号），并返回对应的数字。转换失败时返回 `0`。 |
| 46 | `str.replace(other_str)`<br>用 `other_str` 中的相应值替换 `str` 的内容和污染状态。 |
| 47 | `str.reverse`<br>返回一个字符顺序与 `str` 相反的新字符串。 |
| 48 | `str.reverse!`<br>原地反转 `str`。 |
| 49 | `str.rindex(substring [, fixnum])` 或 `str.rindex(fixnum [, fixnum])` 或 `str.rindex(regexp [, fixnum])`<br>返回给定子字符串、字符（`fixnum`）或模式（`regexp`）在 `str` 中最后一次出现的索引。如果未找到则返回 `nil`。如果存在第二个参数，它指定在字符串中结束搜索的位置，超出此点的字符将不被考虑。 |
| 50 | `str.rjust(integer, padstr = ' ')`<br>如果 `integer` 大于 `str` 的长度，则返回一个长度为 `integer` 的新字符串，其中 `str` 右对齐并用 `padstr` 填充；否则，返回 `str`。 |
| 51 | `str.rstrip`<br>返回一个移除了尾部空白的 `str` 副本。 |
| 52 | `str.rstrip!`<br>从 `str` 中移除尾部空白，如果没有更改则返回 `nil`。 |
| 53 | `str.scan(pattern)` 或 `str.scan(pattern) { \|match, ... \| block }`<br>两种形式都遍历 `str`，匹配模式（可以是 `Regexp` 或 `String`）。对于每个匹配，会生成一个结果，并添加到结果数组中或传递给代码块。如果模式不包含分组，每个单独的结果由匹配的字符串 `$&` 组成。如果模式包含分组，每个单独的结果本身是一个数组，每个分组对应一个条目。 |
| 54 | `str.slice(fixnum)` 或 `str.slice(fixnum, fixnum)` 或 `str.slice(range)` 或 `str.slice(regexp)` 或 `str.slice(regexp, fixnum)` 或 `str.slice(other_str)`<br>参见 `str[fixnum]` 等。<br>`str.slice!(fixnum)` 或 `str.slice!(fixnum, fixnum)` 或 `str.slice!(range)` 或 `str.slice!(regexp)` 或 `str.slice!(other_str)`<br>从 `str` 中删除指定部分，并返回删除的部分。接受 `Fixnum` 的形式如果值超出范围将引发 `IndexError`；`Range` 形式将引发 `RangeError`；`Regexp` 和 `String` 形式将静默忽略赋值。 |
| 55 | `str.split(pattern = $;, [limit])`<br>基于分隔符将 `str` 拆分为子字符串，返回这些子字符串的数组。<br>如果 `pattern` 是 `String`，则其内容用作拆分 `str` 的分隔符。如果 `pattern` 是单个空格，则 `str` 在空白处拆分，前导空白和连续空白字符组被忽略。<br>如果 `pattern` 是 `Regexp`，则在模式匹配处拆分 `str`。每当模式匹配零长度字符串时，`str` 被拆分为单个字符。<br>如果省略 `pattern`，则使用 `$;` 的值。如果 `$;` 是 `nil`（默认值），则 `str` 在空白处拆分，如同指定了 ` `。<br>如果省略 `limit` 参数，则尾部的空字段被抑制。如果 `limit` 是正数，则最多返回该数量的字段（如果 `limit` 是 `1`，整个字符串作为数组中的唯一条目返回）。如果为负数，则返回的字段数量没有限制，并且尾部的空字段不会被抑制。 |
| 56 | `str.squeeze([other_str]*)`<br>使用 `String#count` 中描述的过程从 `other_str` 参数构建一个字符集。返回一个新字符串，其中出现在此集合中的相同字符的连续运行被替换为单个字符。如果未给出参数，则所有相同字符的连续运行都被替换为单个字符。 |
| 57 | `str.squeeze!([other_str]*)`<br>原地压缩 `str`，返回 `str`，如果没有更改则返回 `nil`。 |
| 58 | `str.strip`<br>返回一个移除了前导和尾部空白的 `str` 副本。 |
| 59 | `str.strip!`<br>从 `str` 中移除前导和尾部空白。如果 `str` 未被更改则返回 `nil`。 |
| 60 | `str.sub(pattern, replacement)` 或 `str.sub(pattern) { \|match\| block }`<br>返回一个 `str` 的副本，其中 `pattern` 的第一次出现被替换为 `replacement` 或代码块的值。`pattern` 通常是 `Regexp`；如果是 `String`，则不会解释正则表达式元字符。 |
| 61 | `str.sub!(pattern, replacement)` 或 `str.sub!(pattern) { \|match\| block }`<br>原地执行 `String#sub` 的替换操作，返回 `str`，如果没有执行任何替换则返回 `nil`。 |
| 62 | `str.succ` 或 `str.next`<br>返回 `str` 的后继字符串。 |
| 63 | `str.succ!` 或 `str.next!`<br>等同于 `String#succ`，但原地修改接收者。 |
| 64 | `str.sum(n = 16)`<br>返回 `str` 中字符的基本 `n` 位校验和，其中 `n` 是可选的 `Fixnum` 参数，默认为 `16`。结果只是 `str` 中每个字符的二进制值之和模 `2^n - 1`。这不是一个特别好的校验和。 |
| 65 | `str.swapcase`<br>返回一个 `str` 的副本，其中大写字母字符转换为小写，小写字符转换为大写。 |
| 66 | `str.swapcase!`<br>原地执行 `swapcase` 的转换，如果没有更改则返回 `nil`。 |

**Equivalent to `String#swapcase`, but modifies the receiver in place, returning `str`, or `nil` if no changes were made.**
| 67 | **`str.to_f`** | Returns the result of interpreting leading characters in `str` as a floating-point number. Extraneous characters past the end of a valid number are ignored. If there is not a valid number at the start of `str`, `0.0` is returned. This method never raises an exception. |
| 68 | **`str.to_i(base = 10)`** | Returns the result of interpreting leading characters in `str` as an integer base (base 2, 8, 10, or 16). Extraneous characters past the end of a valid number are ignored. If there is not a valid number at the start of `str`, `0` is returned. This method never raises an exception. |
| 69 | **`str.to_s` [or] `str.to_str`** | Returns the receiver. |
| 70 | **`str.tr(from_str, to_str)`** | Returns a copy of `str` with the characters in `from_str` replaced by the corresponding characters in `to_str`. If `to_str` is shorter than `from_str`, it is padded with its last character. Both strings may use the `c1.c2` notation to denote ranges of characters, and `from_str` may start with a `^`, which denotes all characters except those listed. |
| 71 | **`str.tr!(from_str, to_str)`** | Translates `str` in place, using the same rules as `String#tr`. Returns `str`, or `nil` if no changes were made. |
| 72 | **`str.tr_s(from_str, to_str)`** | Processes a copy of `str` as described under `String#tr`, then removes duplicate characters in regions that were affected by the translation. |
| 73 | **`str.tr_s!(from_str, to_str)`** | Performs `String#tr_s` processing on `str` in place, returning `str`, or `nil` if no changes were made. |
| 74 | **`str.unpack(format)`** | Decodes `str` (which may contain binary data) according to the format string, returning an array of each value extracted. The format string consists of a sequence of single-character directives, summarized in Table 18. Each directive may be followed by a number, indicating the number of times to repeat with this directive. An asterisk (`*`) will use up all remaining elements. The directives `sSiIlL` may each be followed by an underscore (`_`) to use the underlying platform's native size for the specified type; otherwise, it uses a platform-independent consistent size. Spaces are ignored in the format string. |
| 75 | **`str.upcase`** | Returns a copy of `str` with all lowercase letters replaced with their uppercase counterparts. The operation is locale insensitive. Only characters `a` to `z` are affected. |
| 76 | **`str.upcase!`** | Changes the contents of `str` to uppercase, returning `nil` if no changes are made. |
| 77 | **`str.upto(other_str) { |s| block }`** | Iterates through successive values, starting at `str` and ending at `other_str` inclusive, passing each value in turn to the block. The `String#succ` method is used to generate each value. |

## 字符串解包指令

| Directive | Returns | Description |
| :--- | :--- | :--- |
| `A` | String | With trailing nulls and spaces removed. |
| `a` | String | String. |
| `B` | String | Extracts bits from each character (most significant bit first). |
| `b` | String | Extracts bits from each character (least significant bit first). |
| `C` | Fixnum | Extracts a character as an unsigned integer. |
| `c` | Fixnum | Extracts a character as an integer. |
| `D`, `d` | Float | Treats `sizeof(double)` characters as a native double. |
| `E` | Float | Treats `sizeof(double)` characters as a double in little-endian byte order. |
| `e` | Float | Treats `sizeof(float)` characters as a float in little-endian byte order. |
| `F`, `f` | Float | Treats `sizeof(float)` characters as a native float. |
| `G` | Float | Treats `sizeof(double)` characters as a double in network byte order. |
| `g` | String | Treats `sizeof(float)` characters as a float in network byte order. |
| `H` | String | Extracts hex nibbles from each character (most significant bit first). |
| `h` | String | Extracts hex nibbles from each character (least significant bit first). |
| `I` | Integer | Treats `sizeof(int)` (modified by `_`) successive characters as an unsigned native integer. |
| `i` | Integer | Treats `sizeof(int)` (modified by `_`) successive characters as a signed native integer. |
| `L` | Integer | Treats four (modified by `_`) successive characters as an unsigned native long integer. |
| `l` | Integer | Treats four (modified by `_`) successive characters as a signed native long integer. |
| `M` | String | Quoted-printable. |
| `m` | String | Base64-encoded. |
| `N` | Integer | Treats four characters as an unsigned long in network byte order. |
| `n` | Fixnum | Treats two characters as an unsigned short in network byte order. |
| `P` | String | Treats `sizeof(char *)` characters as a pointer, and return `len` characters from the referenced location. |
| `p` | String | Treats `sizeof(char *)` characters as a pointer to a null-terminated string. |
| `Q` | Integer | Treats eight characters as an unsigned quad word (64 bits). |
| `q` | Integer | Treats eight characters as a signed quad word (64 bits). |
| `S` | Fixnum | Treats two (different if `_` used) successive characters as an unsigned short in native byte order. |
| `s` | Fixnum | Treats two (different if `_` used) successive characters as a signed short in native byte order. |
| `U` | Integer | UTF-8 characters as unsigned integers. |
| `u` | String | UU-encoded. |
| `V` | Fixnum | Treats four characters as an unsigned long in little-endian byte order. |
| `v` | Fixnum | Treats two characters as an unsigned short in little-endian byte order. |
| `w` | Integer | BER-compressed integer. |
| `X` | | Skips backward one character. |
| `x` | | Skips forward one character. |
| `Z` | String | With trailing nulls removed up to first null with `*`. |
| `@` | | Skips to the offset given by the length argument. |

### 例子

尝试以下示例来解压各种数据。

```ruby
"abc \0\0abc \0\0".unpack('A6Z6')   #=> ["abc", "abc "]
"abc \0\0".unpack('a3a3')           #=> ["abc", " \000\000"]
"abc \0abc \0".unpack('Z*Z*')       #=> ["abc ", "abc "]
"aa".unpack('b8B8')                 #=> ["10000110", "01100001"]
"aaa".unpack('h2H2c')               #=> ["16", "61", 97]
"\xfe\xff\xfe\xff".unpack('sS')     #=> [-2, 65534]
"now = 20is".unpack('M*')           #=> ["now is"]
"whole".unpack('xax2aX2aX1aX2a')    #=> ["h", "e", "l", "l", "o"]
```