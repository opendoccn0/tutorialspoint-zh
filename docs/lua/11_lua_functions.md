# Lua - 函数

* * *

函数是一组共同执行任务的语句。您可以将代码划分为单独的函数。如何在不同的函数之间划分代码取决于您，但从逻辑上讲，这种划分通常是唯一的，因此每个函数都执行特定的任务。

Lua 语言提供了许多您的程序可以调用的内置方法。例如，方法**print()**用于打印在控制台中作为输入传递的参数。

函数有各种名称，例如方法、子例程或过程等。

## 定义函数

Lua 编程语言中方法定义的一般形式如下 -

```
optional_function_scope function function_name( argument1, argument2, argument3........, 
argumentn)
function_body
return result_params_comma_separated
end

```

Lua编程语言中的方法定义由*方法头*和*方法体*组成。以下是方法的所有部分 -

*   **可选函数作用域**- 您可以使用关键字*local*来限制函数的作用域或忽略作用域部分，这将使其成为全局函数。

*   **函数名称**- 这是函数的实际名称。函数名和参数列表共同构成函数签名。

*   **参数**- 参数就像占位符。当调用函数时，您将一个值传递给参数。该值称为实际参数或参数。参数列表是指方法的参数的类型、顺序和数量。参数是可选的；也就是说，方法可以不包含参数。

*   **函数体**- 方法体包含定义该方法功能的语句集合。

*   **Return** - 在Lua中，可以通过在return关键字后面加上逗号分隔的返回值来返回多个值。

## 例子

**以下是名为max()**的函数的源代码。该函数采用两个参数 num1 和 num2 并返回两者之间的最大值 -

```
--[[ function returning the max between two numbers --]]
function max(num1, num2)

   if (num1 > num2) then
      result = num1;
   else
      result = num2;
   end

   return result; 
end

```

## 函数参数

如果函数要使用参数，则它必须声明接受参数值的变量。这些变量称为函数的**形式参数。**

形式参数的Behave与函数内的其他局部变量类似，在进入函数时创建并在退出时销毁。

## 调用函数

创建 Lua 函数时，您需要定义该函数必须执行的操作。要使用方法，您必须调用该函数来执行定义的任务。

当程序调用函数时，程序控制权将转移到被调用的函数。被调用函数执行定义的任务，当执行其返回语句或到达其函数末尾时，它将程序控制权返回给主程序。

要调用方法，您只需传递所需的参数以及方法名称，如果该方法返回一个值，那么您可以存储返回值。例如 -

[*现场演示*](http://tpcg.io/IE9Cuk) *```
function max(num1, num2)

   if (num1 > num2) then
      result = num1;
   else
      result = num2;
   end

   return result; 
end

-- calling a function
print("The maximum of the two numbers is ",max(10,4))
print("The maximum of the two numbers is ",max(5,6))

```

当我们运行上面的代码时，我们将得到以下输出。

```
The maximum of the two numbers is 	10
The maximum of the two numbers is 	6

```

## 分配和传递函数

在Lua中，我们可以将函数分配给变量，也可以将它们作为另一个函数的参数传递。这是一个在 Lua 中分配和传递函数作为参数的简单示例。

[*现场演示*](http://tpcg.io/NmHJRX) *```
myprint = function(param)
   print("This is my print function -   ##",param,"##")
end

function add(num1,num2,functionPrint)
   result = num1 + num2
   functionPrint(result)
end

myprint(10)
add(2,5,myprint)

```

当我们运行上面的代码时，我们将得到以下输出。

```
This is my print function -   ##	10	##
This is my print function -   ##	7	##

```

## 带有变量参数的函数

在 Lua 中可以使用“...”作为参数创建带有可变参数的函数。我们可以通过看一个示例来理解这一点，在该示例中，函数将返回平均值并且可以接受可变参数。

[*现场演示*](http://tpcg.io/tSIe9S) *```
function average(...)
   result = 0
   local arg = {...}
   for i,v in ipairs(arg) do
      result = result + v
   end
   return result/#arg
end

print("The average is",average(10,5,3,4,5,6))

```

当我们运行上面的代码时，我们将得到以下输出。

```
The average is	5.5

```***