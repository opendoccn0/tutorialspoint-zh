# Ruby - 文件 I/O

Ruby 提供了一整套在 `Kernel` 模块中实现的 I/O 相关方法。所有 I/O 方法均派生自 `IO` 类。

`IO` 类提供了所有基本方法，例如 `read`、`write`、`gets`、`puts`、`readline`、`getc` 和 `printf`。

本章将涵盖 Ruby 中可用的所有基本 I/O 函数。更多功能请参考 Ruby Class `IO`。

## puts 语句

在前面的章节中，您已经为变量赋值，然后使用 `puts` 语句打印输出。

`puts` 语句指示程序显示存储在变量中的值。这将在其写入的每一行的末尾添加一个新行。

### 例子

[现场演示](http://tpcg.io/F0FDkP)
```ruby
#!/usr/bin/ruby

val1 = "This is variable one"
val2 = "This is variable two"
puts val1
puts val2
```

这将产生以下结果 -
```
This is variable one
This is variable two
```

## gets 语句

`gets` 语句可用于从称为 `STDIN` 的标准屏幕获取用户的任何输入。

### 例子

以下代码展示了如何使用 `gets` 语句。这段代码将提示用户输入一个值，该值将存储在变量 `val` 中，最后将打印在 `STDOUT` 上。

```ruby
#!/usr/bin/ruby

puts "Enter a value :"
val = gets
puts val
```

这将产生以下结果 -
```
Enter a value :
This is entered value
This is entered value
```

## putc 声明

与将整个字符串输出到屏幕上的 `puts` 语句不同，`putc` 语句可用于一次输出一个字符。

### 例子

以下代码的输出只是字符 H -
[现场演示](http://tpcg.io/640Hai)
```ruby
#!/usr/bin/ruby

str = "Hello Ruby!"
putc str
```

这将产生以下结果 -
```
H
```

## print 声明

`print` 语句与 `puts` 语句类似。唯一的区别是，`puts` 语句在打印内容后转到下一行，而 `print` 语句则将光标定位在同一行。

### 例子

[现场演示](http://tpcg.io/1i7dbn)
```ruby
#!/usr/bin/ruby

print "Hello World"
print "Good Morning"
```

这将产生以下结果 -
```
Hello WorldGood Morning
```

## 打开和关闭文件

到目前为止，您一直在读取和写入标准输入和输出。现在，我们将了解如何使用实际的数据文件。

## File.new 方法

您可以根据模式字符串使用 `File.new` 方法创建一个 `File` 对象，用于读取、写入或两者。最后，您可以使用 `File.close` 方法关闭该文件。

### 句法
```ruby
aFile = File.new("filename", "mode")
   # ... process the file
aFile.close
```

## File.open 方法

您可以使用 `File.open` 方法创建一个新的文件对象并将该文件对象分配给一个文件。但是，`File.open` 和 `File.new` 方法之间有一个区别。不同之处在于 `File.open` 方法可以与块关联，而使用 `File.new` 方法则不能执行相同操作。

```ruby
File.open("filename", "mode") do |aFile|
   # ... process the file
end
```

| 序号 | 模式和说明 |
| :--- | :--- |
| 1 | **r** 只读模式。文件指针位于文件的开头。这是默认模式。 |
| 2 | **r+** 读写模式。文件指针将位于文件的开头。 |
| 3 | **w** 只写模式。如果文件存在则覆盖该文件。如果该文件不存在，则创建一个新文件进行写入。 |
| 4 | **w+** 读写模式。如果文件存在，则覆盖现有文件。如果该文件不存在，则创建一个新文件进行读写。 |
| 5 | **a** 只写模式。如果文件存在，则文件指针位于文件末尾。也就是说，该文件处于追加模式。如果该文件不存在，则会创建一个新文件进行写入。 |
| 6 | **a+** 读写模式。如果文件存在，则文件指针位于文件末尾。文件以追加模式打开。如果该文件不存在，则会创建一个新文件以供读写。 |

## 读写文件

我们用于“简单”I/O 的相同方法可用于所有文件对象。因此，`gets` 从标准输入读取一行，`aFile.gets` 从文件对象 `aFile` 读取一行。

然而，I/O 对象提供了一组额外的访问方法来让我们的生活更轻松。

## sysread 方法

您可以使用 `sysread` 方法来读取文件的内容。使用 `sysread` 方法时，您可以以任何模式打开文件。例如 -

以下是输入文本文件 -
```
This is a simple text file for testing purpose.
```

现在让我们尝试读取这个文件 -
```ruby
#!/usr/bin/ruby

aFile = File.new("input.txt", "r")
if aFile
   content = aFile.sysread(20)
   puts content
else
   puts "Unable to open file!"
end
```

该语句将输出文件的前 20 个字符。文件指针现在将放置在文件中的第 21 个字符处。

## syswrite 方法

您可以使用 `syswrite` 方法将内容写入文件。使用 `syswrite` 方法时，需要以写入模式打开文件。例如 -
```ruby
#!/usr/bin/ruby

aFile = File.new("input.txt", "r+")
if aFile
   aFile.syswrite("ABCDEF")
else
   puts "Unable to open file!"
end
```

该语句会将“ABCDEF”写入文件中。

## each_byte 方法

该方法属于 `File` 类。方法 `each_byte` 总是与一个块相关联。考虑以下代码示例 -
```ruby
#!/usr/bin/ruby

aFile = File.new("input.txt", "r+")
if aFile
   aFile.syswrite("ABCDEF")
   aFile.each_byte {|ch| putc ch; putc ?. }
else
   puts "Unable to open file!"
end
```

字符被一一传递给变量 `ch`，然后显示在屏幕上，如下所示 -
```
s. .a. .s.i.m.p.l.e. .t.e.x.t. .f.i.l.e. .f.o.r. .t.e.s.t.i.n.g. .p.u.r.p.o.s.e...
.
.
```

## IO.readlines 方法

`File` 类是 `IO` 类的子类。`IO` 类也有一些方法，可以用来操作文件。

`IO` 类方法之一是 `IO.readlines`。该方法逐行返回文件的内容。以下代码显示了 `IO.readlines` 方法的使用-
```ruby
#!/usr/bin/ruby

arr = IO.readlines("input.txt")
puts arr[0]
puts arr[1]
```

在此代码中，变量 `arr` 是一个数组。文件 `input.txt` 的每一行都将是数组 `arr` 中的一个元素。因此，`arr[0]` 将包含文件的第一行，而 `arr[1]` 将包含文件的第二行。

## IO.foreach 方法

此方法还逐行返回输出。`foreach` 方法和 `readlines` 方法之间的区别在于 `foreach` 方法与块关联。但是，与 `readlines` 方法不同，`foreach` 方法不返回数组。例如 -
```ruby
#!/usr/bin/ruby

IO.foreach("input.txt"){|block| puts block}
```

这段代码将文件 `input.txt` 的内容逐行传递给变量 `block`，然后输出将显示在屏幕上。

## 重命名和删除文件

您可以使用 Ruby 的 `rename` 和 `delete` 方法以编程方式重命名和删除文件。

以下是重命名现有文件 `test1.txt` 的示例-
```ruby
#!/usr/bin/ruby

# Rename a file from test1.txt to test2.txt
File.rename( "test1.txt", "test2.txt" )
```

以下是删除现有文件 `test2.txt` 的示例-
```ruby
#!/usr/bin/ruby

# Delete file test2.txt
File.delete("test2.txt")
```

## 文件模式和所有权

使用带有掩码的 `chmod` 方法来更改文件的模式或权限/访问列表 -

以下是将现有文件 `test.txt` 的模式更改为掩码值的示例-
```ruby
#!/usr/bin/ruby

file = File.new( "test.txt", "w" )
file.chmod( 0755 )
```

| 序号 | 掩码及描述 |
| :--- | :--- |
| 1 | **0700** 所有者的 rwx 掩码 |
| 2 | **0400** r 代表所有者 |
| 3 | **0200** w 代表所有者 |
| 4 | **0100** x 代表所有者 |
| 5 | **0070** 组的 rwx 掩码 |
| 6 | **0040** r 代表组 |
| 7 | **0020** w 代表组 |
| 8 | **0010** x 代表组 |
| 9 | **0007** 其他的 rwx 掩码 |
| 10 | **0004** r 代表其他 |
| 11 | **0002** w 代表其他 |
| 12 | **0001** x 代表其他 |
| 13 | **4000** 执行时设置用户 ID |
| 14 | **2000** 执行时设置组ID |
| 15 | **1000** 即使在使用后也保存交换的文本 |

## 文件查询

以下命令在打开文件之前测试文件是否存在 -
```ruby
#!/usr/bin/ruby

File.open("file.rb") if File::exists?( "file.rb" )
```

以下命令查询该文件是否真的是一个文件 -
```ruby
#!/usr/bin/ruby

# This returns either true or false
File.file?( "text.txt" )
```

以下命令查找给定的文件名是否是目录 -
```ruby
#!/usr/bin/ruby

# a directory
File::directory?( "/usr/local/bin" ) # => true

# a file
File::directory?( "file.rb" ) # => false
```

以下命令查找文件是否可读、可写或可执行 -
```ruby
#!/usr/bin/ruby

File.readable?( "test.txt" )   # => true
File.writable?( "test.txt" )   # => true
File.executable?( "test.txt" ) # => false
```

以下命令查找文件大小是否为零 -
```ruby
#!/usr/bin/ruby

File.zero?( "test.txt" )      # => true
```

以下命令返回文件的大小 -
```ruby
#!/usr/bin/ruby

File.size?( "text.txt" )     # => 1002
```

以下命令可用于查找文件类型 -
```ruby
#!/usr/bin/ruby

File::ftype( "test.txt" )     # => file
```

`ftype` 方法通过返回以下之一来标识文件的类型：`file`、`directory`、`characterSpecial`、`blockSpecial`、`fifo`、`link`、`socket` 或 `unknown`。

以下命令可用于查找文件的创建、修改或上次访问时间 -
```ruby
#!/usr/bin/ruby

File::ctime( "test.txt" ) # => Fri May 09 10:06:37 -0700 2008
File::mtime( "text.txt" ) # => Fri May 09 10:44:44 -0700 2008
File::atime( "text.txt" ) # => Fri May 09 10:45:01 -0700 2008
```

## Ruby 中的目录

所有文件都包含在不同的目录中，Ruby 处理这些文件也没有问题。`File` 类处理文件，而目录则使用 `Dir` 类处理。

## 浏览目录

要更改 Ruby 程序中的目录，请使用 `Dir.chdir`，如下所示。此示例将当前目录更改为 `/usr/bin`。
```ruby
Dir.chdir("/usr/bin")
```

您可以使用 `Dir.pwd` 找出当前目录是什么-
```ruby
puts Dir.pwd # This will return something like /usr/bin
```

您可以使用 `Dir.entries` 获取特定目录中的文件和目录列表-
```ruby
puts Dir.entries("/usr/bin").join(' ')
```

`Dir.entries` 返回一个数组，其中包含指定目录中的所有条目。`Dir.foreach` 提供相同的功能 -
```ruby
Dir.foreach("/usr/bin") do |entry|
   puts entry
end
```

获取目录列表的一种更简洁的方法是使用 `Dir` 的类数组方法 -
```ruby
Dir["/usr/bin/*"]
```

## 创建目录

`Dir.mkdir` 可用于创建目录-
```ruby
Dir.mkdir("mynewdir")
```

您还可以使用 `mkdir` 设置新目录（不是已经存在的目录）的权限 -
```ruby
Dir.mkdir( "mynewdir", 755 )
```

**注意** - 掩码 755 将权限所有者、组、世界 [任何人] 设置为 rwxr-xr-x，其中 r = 读取、w = 写入、x = 执行。

## 删除目录

`Dir.delete` 可用于删除目录。`Dir.unlink` 和 `Dir.rmdir` 执行完全相同的功能，并且是为了方便而提供的。
```ruby
Dir.delete("testdir")
```

## 创建文件和临时目录

临时文件是在程序执行期间可能短暂创建的文件，但不是永久的信息存储。

`Dir.tmpdir` 提供当前系统上临时目录的路径，尽管该方法默认不可用。要使 `Dir.tmpdir` 可用，必须使用 `require 'tmpdir'`。

您可以将 `Dir.tmpdir` 与 `File.join` 一起使用来创建与平台无关的临时文件 -
```ruby
require 'tmpdir'
   tempfilename = File.join(Dir.tmpdir, "tingtong")
   tempfile = File.new(tempfilename, "w")
   tempfile.puts "This is a temporary file"
   tempfile.close
   File.delete(tempfilename)
```

此代码创建一个临时文件，向其中写入数据，然后将其删除。Ruby 的标准库还包括一个名为 `Tempfile` 的库，它可以为您创建临时文件 -
```ruby
require 'tempfile'
   f = Tempfile.new('tingtong')
   f.puts "Hello"
   puts f.path
   f.close
```

## 内置功能

以下是用于处理文件和目录的 ruby 内置函数 -

*   [File 类和方法](/ruby/ruby_file_methods.htm)
*   [Dir 类和方法](/ruby/ruby_dir_methods.htm)