# F# - 程序结构

* * *

F# 是一种函数式编程语言。

在 F# 中，函数的工作方式类似于数据类型。您可以像任何其他变量一样声明和使用函数。

通常，F# 应用程序没有任何特定的入口点。编译器从上到下执行文件中的所有顶级语句。

然而，为了遵循过程编程风格，许多应用程序保留调用主循环的单个顶级语句。

以下代码显示了一个简单的 F# 程序 -

[*现场演示*](http://tpcg.io/o08sZG) *```
open System
(* This is a multi-line comment *)
// This is a single-line comment

let sign num =
   if num > 0 then "positive"
   elif num < 0 then "negative"
   else "zero"

let main() =
   Console.WriteLine("sign 5: {0}", (sign 5))

main()

```

当您编译并执行该程序时，它会产生以下输出 -

```
sign 5: positive

```

请注意 -

*   F# 代码文件可能以许多用于导入命名空间的**open语句开始。**

*   文件的主体包括实现应用程序业务逻辑的其他函数。

*   主循环包含顶级可执行语句。*