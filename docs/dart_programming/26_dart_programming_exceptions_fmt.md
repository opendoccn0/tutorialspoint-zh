# Dart 编程 - 异常

异常（或异常事件）是程序执行过程中出现的问题。当异常发生时，程序的正常流程会被中断，程序/应用程序会异常终止。

内置 Dart 例外包括：

| 先生编号 | 例外情况及说明 |
| --- | --- |
| 1 | `LazyInitializationException`：当延迟库加载失败时抛出。 |
| 2 | `FormatException`：当字符串或某些其他数据不具有预期格式并且无法解析或处理时抛出异常。 |
| 3 | `IntegerDivisionByZeroException`：当数字被零除时抛出。 |
| 4 | `IOException`：所有输入输出相关异常的基类。 |
| 5 | `IsolateSpawnException`：当无法创建隔离时抛出。 |
| 6 | `TimeoutException`：当等待异步结果时发生预定超时时抛出。 |

Dart 中的每个异常都是预定义类 `Exception` 的子类型。必须处理异常以防止应用程序突然终止。

## try / on / catch 块

`try` 块嵌入了可能导致异常的代码。当需要指定异常类型时，使用 `on` 块。当处理程序需要异常对象时，使用 `catch` 块。

`try` 块后面必须紧跟一个 `on` / `catch` 块或一个 `finally` 块（或两者之一）。当 `try` 块中发生异常时，控制权将转移到 `catch`。

处理异常的语法如下：

```dart
try { 
   // code that might throw an exception 
}  
on Exception1 { 
   // code for handling exception 
}  
catch Exception2 { 
   // code for handling exception 
} 
```

以下是一些需要记住的要点：

- 一个代码片段可以有多个 `on` / `catch` 块来处理多个异常。
- `on` 块和 `catch` 块是相互包含的，即 `try` 块可以与 `on` 块和 `catch` 块关联。

以下代码说明了 Dart 中的异常处理：

### 示例：使用 ON 块

以下程序将分别由变量 `x` 和 `y` 表示的两个数字相除。该代码会抛出异常，因为它尝试除以零。`on` 块包含处理此异常的代码。

[现场演示](http://tpcg.io/GZOLnb)

```dart
main() { 
   int x = 12; 
   int y = 0; 
   int res;  

   try {
      res = x ~/ y; 
   } 
   on IntegerDivisionByZeroException { 
      print('Cannot divide by zero'); 
   } 
} 
```

它应该产生以下输出：

```
Cannot divide by zero
```

### 示例：使用 catch 块

在下面的示例中，我们使用了与上面相同的代码。唯一的区别是这里的 `catch` 块（而不是 `on` 块）包含处理异常的代码。`catch` 的参数包含运行时抛出的异常对象。

[现场演示](http://tpcg.io/pG6Uk4)

```dart
main() { 
   int x = 12; 
   int y = 0; 
   int res;  

   try {  
      res = x ~/ y; 
   }  
   catch(e) { 
      print(e); 
   } 
} 
```

它应该产生以下输出：

```
IntegerDivisionByZeroException
```

### 示例：on...catch

以下示例演示如何使用 `on...catch` 块。

[现场演示](http://tpcg.io/WjlJcU)

```dart
main() { 
   int x = 12; 
   int y = 0; 
   int res;  

   try { 
      res = x ~/ y; 
   }  
   on IntegerDivisionByZeroException catch(e) { 
      print(e); 
   } 
} 
```

它应该产生以下输出：

```
IntegerDivisionByZeroException
```

## finally 块

`finally` 块包含无论是否发生异常都应该执行的代码。可选的 `finally` 块在 `try/on/catch` 之后无条件执行。

使用 `finally` 块的语法如下：

```dart
try { 
   // code that might throw an exception 
}  
on Exception1 { 
   // exception handling code 
}  
catch Exception2 { 
   //  exception handling 
}  
finally { 
   // code that should always execute; irrespective of the exception 
}
```

下面的例子说明了 `finally` 块的使用。

[现场演示](http://tpcg.io/azfRXQ)

```dart
main() { 
   int x = 12; 
   int y = 0; 
   int res;  

   try { 
      res = x ~/ y; 
   } 
   on IntegerDivisionByZeroException { 
      print('Cannot divide by zero'); 
   } 
   finally { 
      print('Finally block executed'); 
   } 
}
```

它应该产生以下输出：

```
Cannot divide by zero 
Finally block executed
```

## 抛出异常

`throw` 关键字用于显式引发异常。应处理引发的异常以防止程序突然退出。

显式引发异常的语法是：

```dart
throw new Exception_name()
```

### 例子

以下示例显示如何使用 `throw` 关键字引发异常：

[现场演示](http://tpcg.io/6i556b)

```dart
main() { 
   try { 
      test_age(-2); 
   } 
   catch(e) { 
      print('Age cannot be negative'); 
   } 
}  
void test_age(int age) { 
   if(age<0) { 
      throw new FormatException(); 
   } 
}
```

它应该产生以下输出：

```
Age cannot be negative
```

## 自定义例外

如上所述，Dart 中的每个异常类型都是内置类 `Exception` 的子类型。Dart 允许通过扩展现有异常来创建自定义异常。定义自定义异常的语法如下：

### 语法：定义异常

```dart
class Custom_exception_Name implements Exception { 
   // can contain constructors, variables and methods 
} 
```

应显式引发自定义异常，并在代码中处理相同的异常。

### 例子

以下示例展示了如何定义和处理自定义异常。

[现场演示](http://tpcg.io/GF3aIe)

```dart
class AmtException implements Exception { 
   String errMsg() => 'Amount should be greater than zero'; 
}  
void main() { 
   try { 
      withdraw_amt(-1); 
   } 
   catch(e) { 
      print(e.errMsg()); 
   }  
   finally { 
      print('Ending requested operation.....'); 
   } 
}  
void withdraw_amt(int amt) { 
   if (amt <= 0) { 
      throw new AmtException(); 
   } 
}  
```

在上面的代码中，我们定义了一个自定义异常 `AmtException`。如果传递的金额不在例外范围内，则代码将引发异常。`main` 函数将函数调用包含在 `try ... catch` 块中。

该代码应产生以下输出：

```
Amount should be greater than zero 
Ending requested operation.... 
```