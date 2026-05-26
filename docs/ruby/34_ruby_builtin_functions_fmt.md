# Ruby - 内置函数

## 内置函数列表

由于`Kernel`模块包含在`Object`类中，因此它的方法在 Ruby 程序中随处可用。可以在没有接收器的情况下调用它们（函数形式）。因此，它们通常被称为函数。

| 序号 | 方法与说明 |
| :--- | :--- |
| 1 | `abort` 终止程序。如果引发异常（即`$!`不为`nil`），则会显示其错误消息。 |
| 2 | `Array(obj)` 使用`to_ary`或`to_a`将`obj`转换为数组后返回`obj`。 |
| 3 | `at_exit {...}` 注册一个块以便在程序退出时执行。与`END`语句类似，但`END`语句只注册该块一次。 |
| 4 | `autoload(class_name, file)` 注册一个类的类名，以便在第一次使用时从`file`中加载。`class_name`可以是字符串或符号。 |
| 5 | `binding` 返回当前变量和方法绑定。返回的`Binding`对象可以作为其第二个参数传递给`eval`方法。 |
| 6 | `block_given?` 如果使用`block`调用该方法，则返回`true`。 |
| 7 | `callcc{|c|...}` 将`Continuation`对象`c`传递给块并执行该块。`callcc`可用于全局退出或循环构造。 |
| 8 | `caller([n])` Returns the current execution stack in an array of the strings in the form `file:line`. If `n` is specified, returns stack entries from nth level on down. |
| 9 | `catch(tag) {...}` Catches a nonlocal exit by a `throw` called during the execution of its block. |
| 10 | `chomp([rs = $/])` Returns the value of variable `$_` with the ending newline removed, assigning the result back to `$_`. The value of the newline string can be specified with `rs`. |
| 11 | `chomp!([rs = $/])` Removes newline from `$_`, modifying the string in place. |
| 12 | `chop` Returns the value of `$_` with its last character (one byte) removed, assigning the result back to `$_`. |
| 13 | `chop!` Removes the last character from `$_`, modifying the string in place. |
| 14 | `eval(str[, scope[, file, line]])` Executes `str` as Ruby code. The binding in which to perform the evaluation may be specified with `scope`. The filename and line number of the code to be compiled may be specified using `file` and `line`. |
| 15 | `exec(cmd[, arg...])` Replaces the current process by running the command `cmd`. If multiple arguments are specified, the command is executed with no shell expansion. |
| 16 | `exit([result = 0])` Exits program, with `result` as the status code returned. |
| 17 | `exit!([result = 0])` Kills the program bypassing exit handling such as `ensure`, etc. |
| 18 | `fail(...)` See `raise(...)` |
| 19 | `Float(obj)` Returns `obj` after converting it to a float. Numeric objects are converted directly; `nil` is converted to `0.0`; strings are converted considering `0x`, `0b` radix prefix. The rest are converted using `obj.to_f`. |
| 20 | `fork` `fork {...}` Creates a child process. `nil` is returned in the child process and the child process' ID (integer) is returned in the parent process. If a block is specified, it's run in the child process. |
| 21 | `format(fmt[, arg...])` See `sprintf`. |
| 22 | `gets([rs = $/])` Reads the filename specified in the command line or one line from standard input. The record separator string can be specified explicitly with `rs`. |
| 23 | `global_variables` Returns an array of global variable names. |
| 24 | `gsub(x, y)` `gsub(x) {...}` Replaces all strings matching `x` in `$_` with `y`. If a block is specified, matched strings are replaced with the result of the block. The modified result is assigned to `$_`. |
| 25 | `gsub!(x, y)` `gsub!(x) {...}` Performs the same substitution as `gsub`, except the string is changed in place. |
| 26 | `Integer(obj)` Returns `obj` after converting it to an integer. Numeric objects are converted directly; `nil` is converted to `0`; strings are converted considering `0x`, `0b` radix prefix. The rest are converted using `obj.to_i`. |
| 27 | `lambda{|x|...}` `proc{|x|...}` `lambda` `proc` Converts a block into a `Proc` object. If no block is specified, the block associated with the calling method is converted. |
| 28 | `load(file[, private = false])` Loads a Ruby program from `file`. Unlike `require`, it doesn't load extension libraries. If `private` is `true`, the program is loaded into an anonymous module, thus protecting the namespace of the calling program. |
| 29 | `local_variables` Returns an array of local variable names. |
| 30 | `loop {...}` Repeats a block of code. |
| 31 | `open(path[, mode = "r"])` `open(path[, mode = "r"]){|f|...}` Opens a `file`. If a block is specified, the block is executed with the opened stream passed as an argument. The file is closed automatically when the block exits. |

If `path` begins with a pipe `|`, the following string is run as a command, and the stream associated with that process is returned.
| 32 | `p(obj)` Displays `obj` using its inspect method (often used for debugging). |
| 33 | `print([arg...])` Prints `arg` to `$defout`. If no arguments are specified, the value of `$_` is printed. |
| 34 | `printf(fmt[, arg...])` Formats `arg` according to `fmt` using `sprintf` and prints the result to `$defout`. For formatting specifications, see `sprintf` for detail. |
| 35 | `proc {|x|...}` `proc` See `lamda`. |
| 36 | `putc(c)` Prints one character to the default output (`$defout`). |
| 37 | `puts([str])` Prints string to the default output (`$defout`). If the string doesn't end with a newline, a newline is appended to the string. |
| 38 | `raise(...)` `fail(...)` Raises an exception. Assumes `RuntimeError` if no exception class is specified. Calling `raise` without arguments in a `rescue` clause re-raises the exception. Doing so outside a rescue clause raises a message-less `RuntimeError`. `fail` is an obsolete name for `raise`. |
| 39 | `rand([max = 0])` Generates a pseudo-random number greater than or equal to 0 and less than `max`. If `max` is either not specified or is set to 0, a random number is returned as a floating-point number greater than or equal to 0 and less than 1. `srand` may be used to initialize pseudo-random stream. |
| 40 | `readline([rs = $/])` Equivalent to `gets` except it raises an `EOFError` exception on reading EOF. |
| 41 | `readlines([rs = $/])` Returns an array of strings holding either the filenames specified as command-line arguments or the contents of standard input. |
| 42 | `require(lib)` Loads the library (including extension libraries) `lib` when it's first called. `require` will not load the same library more than once. If no extension is specified in `lib`, `require` tries to add `.rb`, `.so`, etc., to it. |
| 43 | `scan(re)` `scan(re) {|x|...}` Equivalent to `$_.scan`. |
| 44 | `select(reads[, writes = nil[, excepts = nil[, timeout = nil]]])` Checks for changes in the status of three types of IO objects input, output, and exceptions which are passed as arrays of IO objects. `nil` is passed for arguments that don't need checking. A three-element array containing arrays of the IO objects for which there were changes in status is returned. `nil` is returned on timeout. |
| 45 | `set_trace_func(proc)` Sets a handler for tracing. `proc` may be a string or `proc` object. `set_trace_func` is used by the debugger and profiler. |
| 46 | `sleep([sec])` Suspends program execution for `sec` seconds. If `sec` isn't specified, the program is suspended forever. |
| 47 | `split([sep[, max]])` Equivalent to `$_.split`. |
| 48 | `sprintf(fmt[, arg...])` `format(fmt[, arg...])` Returns a string in which `arg` is formatted according to `fmt`. Formatting specifications are essentially the same as those for `sprintf` in the C programming language. Conversion specifiers (`%` followed by conversion field specifier) in `fmt` are replaced by formatted string of corresponding argument. A list of conversion filed is given below in next section. |
| 49 | `srand([seed])` Initializes an array of random numbers. If `seed` isn't specified, initialization is performed using the time and other system information for the seed. |
| 50 | `String(obj)` Returns `obj` after converting it to a string using `obj.to_s`. |
| 51 | `syscall(sys[, arg...])` Calls an operating system call function specified by number `sys`. The numbers and meaning of `sys` is system-dependant. |
| 52 | `system(cmd[, arg...])` Executes `cmd` as a call to the command line. If multiple arguments are specified, the command is run directly with no shell expansion. Returns `true` if the return status is 0 (success). |
| 53 | `sub(x, y)` `sub(x) {...}` Replaces the first string matching `x` in `$_` with `y`. If a block is specified, matched strings are replaced with the result of the block. The modified result is assigned to `$_`. |
| 54 | `sub!(x, y)` `sub!(x) {...}` Performs the same replacement as `sub`, except the string is changed in place. |
| 55 | `test(test, f1[, f2])` Performs various file tests specified by the character `test`. In order to improve readability, you should use `File` class methods (for example `File::readable?`) rather than this function. A list of arguments is given below in next section. |
| 56 | `throw(tag[, value = nil])` Jumps to the `catch` function waiting with the symbol or string `tag`. `value` is the return value to be used by `catch`. |
| 57 | `trace_var(var, cmd)` `trace_var(var) {...}` Sets tracing for a global variable. The variable name is specified as a symbol. `cmd` may be a string or `Proc` object. |
| 58 | `trap(sig, cmd)` `trap(sig) {...}` Sets a signal handler. `sig` may be a string (like `SIGUSR1`) or an integer. `SIG` may be omitted from signal name. Signal handler for `EXIT` signal or signal number 0 is invoked just before process termination. |
| 59 | `untrace_var(var[, cmd])` Removes tracing for a global variable. If `cmd` is specified, only that command is removed. |

## 数字函数

# 数字相关的内置函数

以下是与数字相关的内置函数列表。它们的使用方式如下：

[现场演示](http://tpcg.io/aYDX4A)

```ruby
#!/usr/bin/ruby

num = 12.40
puts num.floor      # 12
puts num + 10       # 22.40
puts num.integer?   # false  as num is a float.
```

这将产生以下结果：

```
22.4
false
```

| Sr.No. | Methods & Description |
| :--- | :--- |
| 1 | `n + num` `n - num` `n * num` `n / num` Performs arithmetic operations: addition, subtraction, multiplication, and division. |
| 2 | `n % num` Returns the modulus of `n`. |
| 3 | `n ** num` Exponentiation. |
| 4 | `n.abs` Returns the absolute value of `n`. |
| 5 | `n.ceil` Returns the smallest integer greater than or equal to `n`. |
| 6 | `n.coerce( num)` Returns an array containing `num` and `n` both possibly converted to a type that allows them to be operated on mutually. Used in automatic type conversion in numeric operators. |
| 7 | `n.divmod( num)` Returns an array containing the quotient and modulus from dividing `n` by `num`. |
| 8 | `n.floor` Returns the largest integer less than or equal to `n`. |
| 9 | `n.integer?` Returns `true` if `n` is an integer. |
| 10 | `n.modulo( num)` Returns the modulus obtained by dividing `n` by `num` and rounding the quotient with `floor`. |
| 11 | `n.nonzero?` Returns `n` if it isn't zero, otherwise `nil`. |
| 12 | `n.remainder( num)` Returns the remainder obtained by dividing `n` by `num` and removing decimals from the quotient. The result and `n` always have same sign. |
| 13 | `n.round` Returns `n` rounded to the nearest integer. |
| 14 | `n.truncate` Returns `n` as an integer with decimals removed. |
| 15 | `n.zero?` Returns zero if `n` is 0. |
| 16 | `n & num` `n | num` `n ^ num` Bitwise operations: AND, OR, XOR, and inversion. |
| 17 | `n << num` `n >> num` Bitwise left shift and right shift. |
| 18 | `n[num]` Returns the value of the `num`th bit from the least significant bit, which is `n[0]`. |
| 19 | `n.chr` Returns a string containing the character for the character code `n`. |
| 20 | `n.next` `n.succ` Returns the next integer following `n`. Equivalent to `n + 1`. |
| 21 | `n.size` Returns the number of bytes in the machine representation of `n`. |
| 22 | `n.step( upto, step) {|n| ...}` Iterates the block from `n` to `upto`, incrementing by `step` each time. |
| 23 | `n.times {|n| ...}` Iterates the block `n` times. |
| 24 | `n.to_f` Converts `n` into a floating point number. Float conversion may lose precision information. |
| 25 | `n.to_int` Returns `n` after converting into integer number. |

## 浮点函数

| Sr.No. | Methods & Description |
| :--- | :--- |
| 1 | `Float::induced_from(num)` Returns the result of converting `num` to a floating-point number. |
| 2 | `f.finite?` Returns `true` if `f` isn't infinite and `f.nan` is `false`. |
| 3 | `f.infinite?` Returns `1` if `f` is positive infinity, `-1` if negative infinity, or `nil` if anything else. |
| 4 | `f.nan?` Returns `true` if `f` isn't a valid IEEE floating point number. |

## 数学函数

| Sr.No. | Methods & Description |
| :--- | :--- |
| 1 | `atan2( x, y)` Calculates the arc tangent. |
| 2 | `cos( x)` Calculates the cosine of `x`. |
| 3 | `exp( x)` Calculates an exponential function (e raised to the power of `x`). |
| 4 | `frexp( x)` Returns a two-element array containing the nominalized fraction and exponent of `x`. |
| 5 | `ldexp( x, exp)` Returns the value of `x` times 2 to the power of `exp`. |
| 6 | `log( x)` Calculates the natural logarithm of `x`. |
| 7 | `log10( x)` Calculates the base 10 logarithm of `x`. |
| 8 | `sin( x)` Calculates the sine of `x`. |
| 9 | `sqrt( x)` Returns the square root of `x`. `x` must be positive. |
| 10 | `tan( x)` Calculates the tangent of `x`. |

## 转换字段说明符

函数 `sprintf( fmt[, arg...])` 和 `format( fmt[, arg...])` 返回一个字符串，其中 `arg` 根据 `fmt` 进行格式化。格式规范与 C 编程语言中 `sprintf` 的格式规范基本相同。`fmt` 中的转换说明符（`%` 后跟转换字段说明符）被相应参数的格式化字符串替换。

| Sr.No. | Specifier & Description |
| :--- | :--- |
| 1 | `b` Binary integer |
| 2 | `c` Single character |
| 3 | `d,i` Decimal integer |
| 4 | `e` Exponential notation (e.g., 2.44e6) |
| 5 | `E` Exponential notation (e.g., 2.44E6) |
| 6 | `f` Floating-point number (e.g., 2.44) |
| 7 | `g` use `%e` if exponent is less than -4, `%f` otherwise |
| 8 | `G` use `%E` if exponent is less than -4, `%f` otherwise |
| 9 | `o` Octal integer |
| 10 | `s` String or any object converted using `to_s` |
| 11 | `u` Unsigned decimal integer |
| 12 | `x` Hexadecimal integer (e.g., 39ff) |
| 13 | `X` Hexadecimal integer (e.g., 39FF) |

以下是使用示例：

[现场演示](http://tpcg.io/q4HcGY)

```ruby
#!/usr/bin/ruby

str = sprintf("%s\n", "abc")   # => "abc\n" (simplest form)
puts str

str = sprintf("d=%d", 42)      # => "d=42" (decimal output)
puts str

str = sprintf("%04x", 255)     # => "00ff" (width 4, zero padded)
puts str

str = sprintf("%8s", "hello")  # => " hello" (space padded)
puts str

str = sprintf("%.2s", "hello") # => "he" (trimmed by precision)
puts str
```

这将产生以下结果：

```
abc
d = 42
00ff
   hello
he
```

## 测试函数参数

函数 `test( test, f1[, f2])` 执行字符 `test` 指定的以下文件测试之一。为了提高可读性，您应该使用 `File` 类方法（例如 `File::read?`）而不是此函数。

| Sr.No. | Argument & Description |
| :--- | :--- |
| 1 | `?r` Is `f1` readable by the effective uid of caller? |
| 2 | `?w` Is `f1` writable by the effective uid of caller? |
| 3 | `?x` Is `f1` executable by the effective uid of caller? |
| 4 | `?o` Is `f1` owned by the effective uid of caller? |
| 5 | `?R` Is `f1` readable by the real uid of caller? |
| 6 | `?W` Is `f1` writable by the real uid of caller? |
| 7 | `?X` Is `f1` executable by the real uid of caller? |
| 8 | `?O` Is `f1` owned by the real uid of caller? |
| 9 | `?e` Does `f1` exist? |
| 10 | `?z` Does `f1` have zero length? |
| 11 | `?s` File size of `f1` (nil if 0) |
| 12 | `?f` Is `f1` a regular file? |
| 13 | `?d` Is `f1` a directory? |
| 14 | `?l` Is `f1` a symbolic link? |
| 15 | `?p` Is `f1` a named pipe (FIFO)? |
| 16 | `?S` Is `f1` a socket? |
| 17 | `?b` Is `f1` a block device? |
| 18 | `?c` Is `f1` a character device? |
| 19 | `?u` Does `f1` have the setuid bit set? |
| 20 | `?g` Does `f1` have the setgid bit set? |
| 21 | `?k` Does `f1` have the sticky bit set? |
| 22 | `?M` Last modification time for `f1`. |
| 23 | `?A` Last access time for `f1`. |
| 24 | `?C` Last inode change time for `f1`. |

| Sr.No. | Argument & Description |
| :--- | :--- |
| 1 | `?=` Are modification times of `f1` and `f2` equal? |
| 2 | `?>` Is the modification time of `f1` more recent than `f2`? |
| 3 | `?<` Is the modification time of `f1` older than `f2`? |
| 4 | `?-` Is `f1` a hard link to `f2`? |

以下是使用示例。假设 `main.rb` 存在且具有读、写和非执行权限：

[现场演示](http://tpcg.io/LFmEKF)

```ruby
#!/usr/bin/ruby

puts test(?r, "main.rb" )   # => true
puts test(?w, "main.rb" )   # => true
puts test(?x, "main.rb" )   # => false
```

这将产生以下结果：

```
true
true
false
```