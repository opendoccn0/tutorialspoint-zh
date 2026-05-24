# Ruby - 字符串

* * *

Ruby 中的 String 对象保存并操作一个或多个字节的任意序列，通常表示代表人类语言的字符。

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

表达式替换是一种使用 #{ 和 } 将任何 Ruby 表达式的值嵌入到字符串中的方法 -

[*现场演示*](http://tpcg.io/9FbDec) *```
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

使用一般分隔字符串，您可以在一对匹配的任意分隔符内创建字符串，例如 !、(、{、< 等，前面带有百分号字符 (%)。Q、q 和 x 具有特殊含义.一般分隔字符串可以是 -

```
%{Ruby is fun.}  equivalent to "Ruby is fun."
%Q{ Ruby is fun. } equivalent to " Ruby is fun. "
%q[Ruby is fun.]  equivalent to a single-quoted string
%x!ls! equivalent to back tick command output `ls`

```

## 逃脱角色

 ****注意**- 在双引号字符串中，转义字符被解释；在单引号字符串中，会保留转义字符。

| 反斜杠表示法 | 十六进制字符 | 描述 |
| \A | 0x07 | 响铃或警报 |
| \b | 0x08 | 退格键 |
| \cx |   | 控制-x |
| \Cx |   | 控制-x |
| \e | 0x1b | 逃脱 |
| \F | 0x0c | 换页 |
| \M-\Cx |   | 元控制-x |
| \n | 0x0a | 新队 |
| \nnn |   | 八进制表示法，其中 n 的范围为 0.7 |
| \r | 0x0d | 回车符 |
| \s | 0x20 | 空间 |
| \t | 0x09 | 标签 |
| \v | 0x0b | 垂直标签 |
| \X |   | 字符x |
| \xnn |   | 十六进制表示法，其中 n 的范围为 0.9、af 或 AF |**  **## 字符编码

Ruby 的默认字符集是 ASCII，其字符可以用单个字节表示。如果您使用 UTF-8 或其他现代字符集，则字符可能以一到四个字节表示。

您可以在程序开头使用 $KCODE 更改字符集，如下所示 -

```
$KCODE = 'u'

```

 **| 先生。 | 代码及说明 |
| 1 | **A**ASCII（与无相同）。这是默认设置。 |
| 2 | **e**欧盟委员会。 |
| 3 | **n**无（与 ASCII 相同）。 |
| 4 | **你**UTF-8。 |**  **## 字符串内置方法

我们需要有一个 String 对象的实例来调用 String 方法。以下是创建 String 对象实例的方法 -

```
new [String.new(str = "")]

```

*这将返回一个新的字符串对象，其中包含str*的副本。现在，使用*str*对象，我们都可以使用任何可用的实例方法。例如 -

[*现场演示*](http://tpcg.io/S94n0t) *```
#!/usr/bin/ruby

myStr = String.new("THIS IS TEST")
foo = myStr.downcase

puts "#{foo}"

```

这将产生以下结果 -

```
this is test

```

 **| 先生。 | 方法与说明 |
| 1 | **字符串 % 参数**Formats a string using a format specification. arg must be an array if it contains more than one substitution. For information on the format specification, see sprintf under "Kernel Module." |
| 2 | **str * integer**Returns a new string containing integer times str. In other words, str is repeated integer imes. |
| 3 | **str + other_str**Concatenates other_str to str. |
| 4 | **str << obj**Concatenates an object to str. If the object is a Fixnum in the range 0.255, it is converted to a character. Compare it with concat. |
| 5 | **str <=> other_str**Compares str with other_str, returning -1 (less than), 0 (equal), or 1 (greater than). The comparison is case-sensitive. |
| 6 | **str == obj**Tests str and obj for equality. If obj is not a String, returns false; returns true if str <=> obj returns 0. |
| 7 | **str =~ obj**Matches str against a regular expression pattern obj. Returns the position where the match starts; otherwise, false. |
| 8 | **str.capitalize**Capitalizes a string. |
| 9 | **str.capitalize!**Same as capitalize, but changes are made in place. |
| 10 | **str.casecmp**Makes a case-insensitive comparison of strings. |
| 11 | **str.center**Centers a string. |
| 12 | **str.chomp**Removes the record separator ($/), usually \n, from the end of a string. If no record separator exists, does nothing. |
| 13 | **str.chomp!**Same as chomp, but changes are made in place. |
| 14 | **str.chop**Removes the last character in str. |
| 15 | **str.chop!**Same as chop, but changes are made in place. |
| 16 | **str.concat(other_str)**Concatenates other_str to str. |
| 17 | **str.count(str, ...)**Counts one or more sets of characters. If there is more than one set of characters, counts the intersection of those sets |
| 18 | **str.crypt(other_str)**Applies a one-way cryptographic hash to str. The argument is the salt string, which should be two characters long, each character in the range a.z, A.Z, 0.9, . or /. |
| 19 | **str.delete(other_str, ...)**Returns a copy of str with all characters in the intersection of its arguments deleted. |
| 20 | **str.delete!(other_str, ...)**Same as delete, but changes are made in place. |
| 21 | **str.downcase**Returns a copy of str with all uppercase letters replaced with lowercase. |
| 22 | **str.downcase!**Same as downcase, but changes are made in place. |
| 23 | **str.dump**Returns a version of str with all nonprinting characters replaced by \nnn notation and all special characters escaped. |
| 24 | **str.each(separator = $/) { &#124;substr&#124; block }**Splits str using argument as the record separator ($/ by default), passing each substring to the supplied block. |
| 25 | **str.each_byte { &#124;fixnum&#124; block }**Passes each byte from str to the block, returning each byte as a decimal representation of the byte. |
| 26 | **str.each_line(separator=$/) { &#124;substr&#124; block }**Splits str using argument as the record separator ($/ by default), passing each substring to the supplied block. |
| 27 | **str.empty?**Returns true if str is empty (has a zero length). |
| 28 | **str.eql?(other)**Two strings are equal if they have the same length and content. |
| 29 | **str.gsub(pattern, replacement) [or]****str.gsub(pattern) { &#124;match&#124; block }**Returns a copy of str with all occurrences of pattern replaced with either replacement or the value of the block. The pattern will typically be a Regexp; if it is a String then no regular expression metacharacters will be interpreted (that is, /\d/ will match a digit, but '\d' will match a backslash followed by a 'd') |
| 30 | **str[fixnum] [or] str[fixnum,fixnum] [or] str[range] [or] str[regexp] [or] str[regexp, fixnum] [or] str[other_str]**References str, using the following arguments: one Fixnum, returns a character code at fixnum; two Fixnums, returns a substring starting at an offset (first fixnum) to length (second fixnum); range, returns a substring in the range; regexp returns portion of matched string; regexp with fixnum, returns matched data at fixnum; other_str returns substring matching other_str. A negative Fixnum starts at end of string with -1. |
| 31 | **str[fixnum] = fixnum [or] str[fixnum] = new_str [or] str[fixnum, fixnum] = new_str [or] str[range] = aString [or] str[regexp] = new_str [or] str[regexp, fixnum] = new_str [or] str[other_str] = new_str ]**Replace (assign) all or part of a string. Synonym of slice!. |
| 32 | **str.gsub!(pattern, replacement) [or] str.gsub!(pattern) { &#124;match&#124;block }**Performs the substitutions of String#gsub in place, returning str, or nil if no substitutions were performed. |
| 33 | **str.hash**Returns a hash based on the string's length and content. |
| 34 | **str.hex**Treats leading characters from str as a string of hexadecimal digits (with an optional sign and an optional 0x) and returns the corresponding number. Zero is returned on error. |
| 35 | **str.include? other_str [or] str.include? fixnum**Returns true if str contains the given string or character. |
| 36 | **str.index(substring [, offset]) [or]****str.index(fixnum [, offset]) [or]****str.index(regexp [, offset])**Returns the index of the first occurrence of the given substring, character (fixnum), or pattern (regexp) in str. Returns nil if not found. If the second parameter is present, it specifies the position in the string to begin the search. |
| 37 | **str.insert(index, other_str)**Inserts other_str before the character at the given index, modifying str. Negative indices count from the end of the string, and insert after the given character. The intent is to insert a string so that it starts at the given index. |
| 38 | **str.inspect**Returns a printable version of str, with special characters escaped. |
| 39 | **str.intern [or] str.to_sym**Returns the Symbol corresponding to str, creating the symbol if it did not previously exist. |
| 40 | **str.length**Returns the length of str. Compare size. |
| 41 | **str.ljust(integer, padstr = ' ')**If integer is greater than the length of str, returns a new String of length integer with str left-justified and padded with padstr; otherwise, returns str. |
| 42 | **str.lstrip**Returns a copy of str with leading whitespace removed. |
| 43 | **str.lstrip!**Removes leading whitespace from str, returning nil if no change was made. |
| 44 | **str.match(pattern)**Converts pattern to a Regexp (if it isn't already one), then invokes its match method on str. |
| 45 | **str.oct**Treats leading characters of str as a string of octal digits (with an optional sign) and returns the corresponding number. Returns 0 if the conversion fails. |
| 46 | **str.replace(other_str)**Replaces the contents and taintedness of str with the corresponding values in other_str. |
| 47 | **str.reverse**Returns a new string with the characters from str in reverse order. |
| 48 | **str.reverse!**Reverses str in place. |
| 49 | **str.rindex(substring [, fixnum]) [or]****str.rindex(fixnum [, fixnum]) [or]****str.rindex(regexp [, fixnum])**Returns the index of the last occurrence of the given substring, character (fixnum), or pattern (regexp) in str. Returns nil if not found. If the second parameter is present, it specifies the position in the string to end the search.characters beyond this point won't be considered. |
| 50. | **str.rjust(integer, padstr = ' ')**If integer is greater than the length of str, returns a new String of length integer with str right-justified and padded with padstr; otherwise, returns str. |
| 51 | **str.rstrip**Returns a copy of str with trailing whitespace removed. |
| 52 | **str.rstrip!**Removes trailing whitespace from str, returning nil if no change was made. |
| 53 | **str.scan(pattern) [or]****str.scan(pattern) { &#124;match, ...&#124; block }**Both forms iterate through str, matching the pattern (which may be a Regexp or a String). For each match, a result is generated and either added to the result array or passed to the block. If the pattern contains no groups, each individual result consists of the matched string, $&. If the pattern contains groups, each individual result is itself an array containing one entry per group. |
| 54 | **str.slice(fixnum) [or] str.slice(fixnum, fixnum) [or]****str.slice(range) [or] str.slice(regexp) [or]****str.slice(regexp, fixnum) [or] str.slice(other_str)****See str[fixnum], etc.****str.slice!(fixnum) [or] str.slice!(fixnum, fixnum) [or]****str.slice!(range) [or] str.slice!(regexp) [or]****str.slice!(other_str)**Deletes the specified portion from str, and returns the portion deleted. The forms that take a Fixnum will raise an IndexError if the value is out of range; the Range form will raise a RangeError, and the Regexp and String forms will silently ignore the assignment. |
| 55 | **str.split(pattern = $, [limit])**Divides str into substrings based on a delimiter, returning an array of these substrings.If *pattern* is a String, then its contents are used as the delimiter when splitting str. If pattern is a single space, str is split on whitespace, with leading whitespace and runs of contiguous whitespace characters ignored.If *pattern* is a Regexp, str is divided where the pattern matches. Whenever the pattern matches a zero-length string, str is split into individual characters.If *pattern* is omitted, the value of $; is used. If $; is nil (which is the default), str is split on whitespace as if ` ` were specified.If the *limit* parameter is omitted, trailing null fields are suppressed. If limit is a positive number, at most that number of fields will be returned (if limit is 1, the entire string is returned as the only entry in an array). If negative, there is no limit to the number of fields returned, and trailing null fields are not suppressed. |
| 56 | **str.squeeze([other_str]*)**Builds a set of characters from the other_str parameter(s) using the procedure described for String#count. Returns a new string where runs of the same character that occur in this set are replaced by a single character. If no arguments are given, all runs of identical characters are replaced by a single character. |
| 57 | **str.squeeze!([other_str]*)**Squeezes str in place, returning either str, or nil if no changes were made. |
| 58 | **str.strip**Returns a copy of str with leading and trailing whitespace removed. |
| 59 | **str.strip!**Removes leading and trailing whitespace from str. Returns nil if str was not altered. |
| 60 | **str.sub(pattern, replacement) [or]****str.sub(pattern) { &#124;match&#124; block }**Returns a copy of str with the first occurrence of pattern replaced with either replacement or the value of the block. The pattern will typically be a Regexp; if it is a String then no regular expression metacharacters will be interpreted. |
| 61 | **str.sub!(pattern, replacement) [or]****str.sub!(pattern) { &#124;match&#124; block }**Performs the substitutions of String#sub in place, returning str, or nil if no substitutions were performed. |
| 62 | **str.succ [or] str.next**Returns the successor to str. |
| 63 | **str.succ! [or] str.next!**Equivalent to String#succ, but modifies the receiver in place. |
| 64 | **str.sum(n = 16)**Returns a basic n-bit checksum of the characters in str, where n is the optional Fixnum parameter, defaulting to 16\. The result is simply the sum of the binary value of each character in str modulo 2n - 1\. This is not a particularly good checksum. |
| 65 | **str.swapcase**Returns a copy of str with uppercase alphabetic characters converted to lowercase and lowercase characters converted to uppercase. |
| 66 | **str.swapcase!**Equivalent to String#swapcase, but modifies the receiver in place, returning str, or nil if no changes were made. |
| 67 | **str.to_f**>Returns the result of interpreting leading characters in str as a floating-point number. Extraneous characters past the end of a valid number are ignored. If there is not a valid number at the start of str, 0.0 is returned. This method never raises an exception. |
| 68 | **str.to_i(base = 10)**Returns the result of interpreting leading characters in str as an integer base (base 2, 8, 10, or 16). Extraneous characters past the end of a valid number are ignored. If there is not a valid number at the start of str, 0 is returned. This method never raises an exception. |
| 69 | **str.to_s [or] str.to_str**Returns the receiver. |
| 70 | **str.tr(from_str, to_str)**Returns a copy of str with the characters in from_str replaced by the corresponding characters in to_str. If to_str is shorter than from_str, it is padded with its last character. Both strings may use the c1.c2 notation to denote ranges of characters, and from_str may start with a ^, which denotes all characters except those listed. |
| 71 | **str.tr!(from_str, to_str)**Translates str in place, using the same rules as String#tr. Returns str, or nil if no changes were made. |
| 72 | **str.tr_s(from_str, to_str)**Processes a copy of str as described under String#tr, then removes duplicate characters in regions that were affected by the translation. |
| 73 | **str.tr_s!(from_str, to_str)**Performs String#tr_s processing on str in place, returning str, or nil if no changes were made. |
| 74 | **str.unpack(format)**>Decodes str (which may contain binary data) according to the format string, returning an array of each value extracted. The format string consists of a sequence of single-character directives, summarized in Table 18\. Each directive may be followed by a number, indicating the number of times to repeat with this directive. An asterisk (*) will use up all remaining elements. The directives sSiIlL may each be followed by an underscore (_) to use the underlying platform's native size for the specified type; otherwise, it uses a platform-independent consistent size. Spaces are ignored in the format string. |
| 75 | **str.upcase**Returns a copy of str with all lowercase letters replaced with their uppercase counterparts. The operation is locale insensitive. Only characters a to z are affected. |
| 76 | **str.upcase!**Changes the contents of str to uppercase, returning nil if no changes are made. |
| 77 | **str.upto(other_str) { &#124;s&#124; block }**Iterates through successive values, starting at str and ending at other_str inclusive, passing each value in turn to the block. The String#succ method is used to generate each value. |**  **## 字符串解包指令

 **| Directive | Returns | Description |
| A | String | With trailing nulls and spaces removed. |
| a | String | String. |
| B | String | Extracts bits from each character (most significant bit first). |
| b | String | Extracts bits from each character (least significant bit first). |
| C | Fixnum | Extracts a character as an unsigned integer. |
| c | Fixnum | Extracts a character as an integer. |
| D, d | Float | Treats sizeof(double) characters as a native double. |
| E | Float | Treats sizeof(double) characters as a double in littleendian byte order. |
| e | Float | Treats sizeof(float) characters as a float in littleendian byte order. |
| F, f | Float | Treats sizeof(float) characters as a native float. |
| G | Float | Treats sizeof(double) characters as a double in network byte order. |
| g | String | Treats sizeof(float) characters as a float in network byte order. |
| H | String | Extracts hex nibbles from each character (most significant bit first) |
| h | String | Extracts hex nibbles from each character (least significant bit first). |
| I | Integer | Treats sizeof(int) (modified by _) successive characters as an unsigned native integer. |
| i | Integer | Treats sizeof(int) (modified by _) successive characters as a signed native integer. |
| L | Integer | Treats four (modified by _) successive characters as an unsigned native long integer. |
| l | Integer | Treats four (modified by _) successive characters as a signed native long integer. |
| M | String | Quoted-printable. |
| m | String | Base64-encoded. |
| N | Integer | Treats four characters as an unsigned long in network byte order. |
| n | Fixnum | Treats two characters as an unsigned short in network byte order. |
| P | String | Treats sizeof(char *) characters as a pointer, and return \emph{len} characters from the referenced location. |
| p | String | Treats sizeof(char *) characters as a pointer to a null-terminated string. |
| Q | Integer | Treats eight characters as an unsigned quad word (64 bits). |
| q | Integer | Treats eight characters as a signed quad word (64 bits). |
| S | Fixnum | Treats two (different if _ used) successive characters as an unsigned short in native byte order. |
| s | Fixnum | Treats two (different if _ used) successive characters as a signed short in native byte order. |
| U | Integer | UTF-8 characters as unsigned integers. |
| u | String | UU-encoded. |
| V | Fixnum | Treats four characters as an unsigned long in little-endian byte order. |
| v | Fixnum | Treats two characters as an unsigned short in little-endian byte order. |
| w | Integer | BER-compressed integer. |
| X |   | Skips backward one character. |
| x |   | Skips forward one character. |
| Z | String | With trailing nulls removed up to first null with *. |
| @ |   | Skips to the offset given by the length argument. |**  **### 例子

尝试以下示例来解压各种数据。

```
"abc \0\0abc \0\0".unpack('A6Z6')   #=> ["abc", "abc "]
"abc \0\0".unpack('a3a3')           #=> ["abc", " \000\000"]
"abc \0abc \0".unpack('Z*Z*')       #=> ["abc ", "abc "]
"aa".unpack('b8B8')                 #=> ["10000110", "01100001"]
"aaa".unpack('h2H2c')               #=> ["16", "61", 97]
"\xfe\xff\xfe\xff".unpack('sS')     #=> [-2, 65534]
"now = 20is".unpack('M*')           #=> ["now is"]
"whole".unpack('xax2aX2aX1aX2a')    #=> ["h", "e", "l", "l", "o"]

```**********