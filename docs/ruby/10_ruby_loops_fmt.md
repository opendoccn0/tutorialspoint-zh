# Ruby - 循环

Ruby 中的循环用于执行同一代码块指定的次数。本章详细介绍了 Ruby 支持的所有循环语句。

## Ruby while 语句

### 句法

```ruby
while conditional [do]
   code
end
```

当`条件`为真时执行`代码`。`while`循环的`条件`通过保留字 `do`、换行符、反斜杠 `\` 或分号 `;` 与代码`分隔`。

### 例子

[现场演示](http://tpcg.io/T8XjWF)

```ruby
#!/usr/bin/ruby

$i = 0
$num = 5

while $i < $num  do
   puts("Inside the loop i = #$i" )
   $i +=1
end
```

这将产生以下结果 -

```
Inside the loop i = 0
Inside the loop i = 1
Inside the loop i = 2
Inside the loop i = 3
Inside the loop i = 4
```

## Ruby while 修饰符

### 句法

```ruby
code while condition

OR

begin
  code
end while conditional
```

当`条件`为真时执行`代码`。

如果`while`修饰符跟在`begin`语句后面且没有`rescue`或`ensure`子句，则在评估条件之前执行一次`代码`。

### 例子

[现场演示](http://tpcg.io/weGWXV)

```ruby
#!/usr/bin/ruby

$i = 0
$num = 5
begin
   puts("Inside the loop i = #$i" )
   $i +=1
end while $i < $num
```

这将产生以下结果 -

```
Inside the loop i = 0
Inside the loop i = 1
Inside the loop i = 2
Inside the loop i = 3
Inside the loop i = 4
```

## Ruby until 声明

### 句法

```ruby
until conditional [do]
   code
end
```

当`条件`为 `false`时执行`代码`。`Until`语句的条件通过保留字`do`、换行符或分号与代码`分隔`。

### 例子

[现场演示](http://tpcg.io/Gzut2W)

```ruby
#!/usr/bin/ruby

$i = 0
$num = 5

until $i > $num  do
   puts("Inside the loop i = #$i" )
   $i +=1;
end
```

这将产生以下结果 -

```
Inside the loop i = 0
Inside the loop i = 1
Inside the loop i = 2
Inside the loop i = 3
Inside the loop i = 4
Inside the loop i = 5
```

## Ruby until 修饰符

### 句法

```ruby
code until conditional

OR

begin
   code
end until conditional
```

当`条件`为 `false`时执行`代码`。

如果在`begin`语句后面有一个`until`修饰符，但没有`rescue`或`ensure`子句，则在计算`条件`之前会执行一次`代码`。

### 例子

[现场演示](http://tpcg.io/WVpBez)

```ruby
#!/usr/bin/ruby

$i = 0
$num = 5
begin
   puts("Inside the loop i = #$i" )
   $i +=1;
end until $i > $num
```

这将产生以下结果 -

```
Inside the loop i = 0
Inside the loop i = 1
Inside the loop i = 2
Inside the loop i = 3
Inside the loop i = 4
Inside the loop i = 5
```

## Ruby for 语句

### 句法

```ruby
for variable [, variable ...] in expression [do]
   code
end
```

对`expression`中的每个元素执行一次`代码`。

### 例子

[现场演示](http://tpcg.io/rZqBys)

```ruby
#!/usr/bin/ruby

for i in 0..5
   puts "Value of local variable is #{i}"
end
```

在这里，我们定义了范围 `0..5`。`for i in 0..5` 的语句将允许`i`取 `0` 到 `5` 范围内的值（包括 `5`）。这将产生以下结果 -

```
Value of local variable is 0
Value of local variable is 1
Value of local variable is 2
Value of local variable is 3
Value of local variable is 4
Value of local variable is 5
```

`for ... in`循环几乎完全等同于以下内容 -

```ruby
(expression).each do |variable[, variable...]| code end
```

除了`for`循环不会为局部变量创建新的作用域之外。`for`循环的`表达式`通过保留字 `do`、换行符或分号与代码`分隔`。

### 例子

[现场演示](http://tpcg.io/sAFa0I)

```ruby
#!/usr/bin/ruby

(0..5).each do |i|
   puts "Value of local variable is #{i}"
end
```

这将产生以下结果 -

```
Value of local variable is 0
Value of local variable is 1
Value of local variable is 2
Value of local variable is 3
Value of local variable is 4
Value of local variable is 5
```

## Ruby break 语句

### 句法

```ruby
break
```

终止最内部的循环。如果在块内调用（方法返回 `nil`），则终止具有关联块的方法。

### 例子

[现场演示](http://tpcg.io/H3CfLc)

```ruby
#!/usr/bin/ruby

for i in 0..5
   if i > 2 then
      break
   end
   puts "Value of local variable is #{i}"
end
```

这将产生以下结果 -

```
Value of local variable is 0
Value of local variable is 1
Value of local variable is 2
```

## Ruby next 声明

### 句法

```ruby
next
```

跳转到最内部循环的下一次迭代。如果在块内调用（`yield`或调用返回 `nil`），则终止块的执行。

### 例子

[现场演示](http://tpcg.io/L2RUjl)

```ruby
#!/usr/bin/ruby

for i in 0..5
   if i < 2 then
      next
   end
   puts "Value of local variable is #{i}"
end
```

这将产生以下结果 -

```
Value of local variable is 2
Value of local variable is 3
Value of local variable is 4
Value of local variable is 5
```

## Ruby redo 语句

### 句法

```ruby
redo
```

重新启动最内部循环的迭代，而不检查循环条件。如果在块内调用，则重新启动`yield`或`call`。

### 例子

```ruby
#!/usr/bin/ruby

for i in 0..5
   if i < 2 then
      puts "Value of local variable is #{i}"
      redo
   end
end
```

这将产生以下结果并将进入无限循环 -

```
Value of local variable is 0
Value of local variable is 0
............................
```

## Ruby retry 语句

### 句法

```ruby
retry
```

如果`retry`出现在`begin`表达式的`rescue`子句中，则从`begin`主体的开头重新开始。

```ruby
begin
   do_something # exception raised
rescue
   # handles error
   retry  # restart from beginning
end
```

如果 `retry` 出现在迭代器、块或`for`表达式的主体中，则会重新启动迭代器调用。迭代器的参数被重新评估。

```ruby
for i in 1..5
   retry if some_condition # restart from i == 1
end
```

### 例子

```ruby
#!/usr/bin/ruby
for i in 0..5
   retry if i > 2
   puts "Value of local variable is #{i}"
end
```

这将产生以下结果并将进入无限循环 -

```
Value of local variable is 1
Value of local variable is 2
Value of local variable is 1
Value of local variable is 2
Value of local variable is 1
Value of local variable is 2
............................
```