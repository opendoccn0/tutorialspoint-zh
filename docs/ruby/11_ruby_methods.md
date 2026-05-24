# Ruby - 方法

* * *

Ruby 方法与任何其他编程语言中的函数非常相似。Ruby 方法用于将一个或多个可重复语句捆绑到一个单元中。

方法名称应以小写字母开头。如果方法名称以大写字母开头，Ruby 可能会认为它是一个常量，因此可能会错误地解析调用。

方法应该在调用之前定义，否则 Ruby 会因调用未定义的方法而引发异常。

## 句法

```
def method_name [( [arg [= default]]...[, * arg [, &expr ]])]
   expr..
end

```

因此，您可以定义一个简单的方法，如下所示 -

```
def method_name 
   expr..
end

```

您可以表示一个接受这样的参数的方法 -

```
def method_name (var1, var2)
   expr..
end

```

您可以设置参数的默认值，如果在未传递所需参数的情况下调用方法，将使用该默认值 -

```
def method_name (var1 = value1, var2 = value2)
   expr..
end

```

每当您调用简单方法时，只需编写方法名称，如下所示 -

```
method_name

```

但是，当您调用带参数的方法时，您需要将方法名称与参数一起写入，例如 -

```
method_name 25, 30

```

使用带参数的方法的最重要的缺点是，每当调用此类方法时，您都需要记住参数的数量。例如，如果一个方法接受三个参数，而您只传递两个参数，那么 Ruby 将显示错误。

### 例子

[*现场演示*](http://tpcg.io/zmyXsX) *```
#!/usr/bin/ruby

def test(a1 = "Ruby", a2 = "Perl")
   puts "The programming language is #{a1}"
   puts "The programming language is #{a2}"
end
test "C", "C++"
test

```

这将产生以下结果 -

```
The programming language is C
The programming language is C++
The programming language is Ruby
The programming language is Perl

```

## 方法的返回值

Ruby 中的每个方法默认都会返回一个值。该返回值将是最后一条语句的值。例如 -

```
def test
   i = 100
   j = 10
   k = 0
end

```

调用此方法时，将返回最后声明的变量*k*。

## Ruby 返回语句

*ruby 中的return*语句用于从 Ruby 方法返回一个或多个值。

### 句法

```
return [expr[`,' expr...]]

```

如果给出两个以上的表达式，则包含这些值的数组将作为返回值。如果没有给出表达式，nil 将是返回值。

### 例子

```
return

OR

return 12

OR

return 1,2,3

```

看看这个例子 -

[*现场演示*](http://tpcg.io/M0Ahh1) *```
#!/usr/bin/ruby

def test
   i = 100
   j = 200
   k = 300
return i, j, k
end
var = test
puts var

```

这将产生以下结果 -

```
100
200
300

```

## 可变数量的参数

假设您声明一个带有两个参数的方法，每当您调用该方法时，您都需要传递两个参数。

然而，Ruby 允许您声明使用可变数量参数的方法。让我们看一下这个例子 -

[*现场演示*](http://tpcg.io/wZiuEQ) *```
#!/usr/bin/ruby

def sample (*test)
   puts "The number of parameters is #{test.length}"
   for i in 0...test.length
      puts "The parameters are #{test[i]}"
   end
end
sample "Zara", "6", "F"
sample "Mac", "36", "M", "MCA"

```

在此代码中，您声明了一个接受一个参数测试的方法示例。然而，该参数是可变参数。这意味着该参数可以接受任意数量的变量。因此，上面的代码将产生以下结果 -

```
The number of parameters is 3
The parameters are Zara
The parameters are 6
The parameters are F
The number of parameters is 4
The parameters are Mac
The parameters are 36
The parameters are M
The parameters are MCA

```

## 类方法

当在类定义之外定义方法时，该方法默认标记为*私有。*另一方面，类定义中定义的方法默认标记为公共。方法的默认可见性和*私有*标记可以通过模块的*公共*或*私有来更改。*

每当要访问类的方法时，首先需要实例化该类。然后，使用该对象，您可以访问该类的任何成员。

Ruby 为您提供了一种无需实例化类即可访问方法的方法。让我们看看如何声明和访问类方法 -

```
class Accounts
   def reading_charge
   end
   def Accounts.return_date
   end
end

```

查看 return_date 方法是如何声明的。它是用类名后跟句点和方法名称来声明的。您可以直接访问此类方法，如下所示 -

```
Accounts.return_date

```

要访问此方法，您无需创建 Accounts 类的对象。

## Ruby 别名声明

这为方法或全局变量提供了别名。不能在方法体内定义别名。即使方法被重写，方法的别名也会保留该方法的当前定义。

禁止为编号的全局变量（$1、$2、...）创建别名。覆盖内置全局变量可能会导致严重问题。

### 句法

```
alias method-name method-name
alias global-variable-name global-variable-name

```

### 例子

```
alias foo bar
alias $MATCH $&

```

这里我们为 bar 定义了 foo 别名，$MATCH 是 $& 的别名

## Ruby undef 语句

这会取消方法定义。undef不能出现在方法体中*。*

通过使用*undef*和*alias*，可以独立于超类修改类的接口，但请注意，对 self 的内部方法调用可能会破坏程序。

### 句法

```
undef method-name

```

### 例子

*要取消定义名为bar*的方法，请执行以下操作 -

```
undef bar

```***