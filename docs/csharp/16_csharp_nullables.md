# C# - 可空值

* * *

C# 提供了一种特殊的数据类型，即可**空**类型，您可以为其分配正常范围的值以及空值。

例如，您可以将 -2,147,483,648 到 2,147,483,647 之间的任何值或 null 存储在 Nullable<Int32> 变量中。同样，您可以在 Nullable<bool> 变量中指定 true、false 或 null。声明可为**空**类型的语法如下 -

```
< data_type> ? <variable_name> = null;

```

以下示例演示了可为空数据类型的使用 -

[*现场演示*](http://tpcg.io/1PlUri) *```
using System;

namespace CalculatorApplication {
   class NullablesAtShow {
      static void Main(string[] args) {
         int? num1 = null;
         int? num2 = 45;

         double? num3 = new double?();
         double? num4 = 3.14157;

         bool? boolval = new bool?();

         // display the values
         Console.WriteLine("Nullables at Show: {0}, {1}, {2}, {3}", num1, num2, num3, num4);
         Console.WriteLine("A Nullable boolean value: {0}", boolval);
         Console.ReadLine();
      }
   }
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Nullables at Show: , 45,  , 3.14157
A Nullable boolean value:

```

## 空合并运算符 (??)

null 合并运算符与可为 null 的值类型和引用类型一起使用。它用于将一个操作数转换为另一个可空（或不可空）值类型操作数的类型，其中可以进行隐式转换。

如果第一个操作数的值为 null，则该运算符返回第二个操作数的值，否则返回第一个操作数的值。下面的例子解释了这一点 -

[*现场演示*](http://tpcg.io/aDQvLU) *```
using System;

namespace CalculatorApplication {
   class NullablesAtShow {
      static void Main(string[] args) {
         double? num1 = null;
         double? num2 = 3.14157;
         double num3;

         num3 = num1 ?? 5.34;      
         Console.WriteLine(" Value of num3: {0}", num3);

         num3 = num2 ?? 5.34;
         Console.WriteLine(" Value of num3: {0}", num3);
         Console.ReadLine();
      }
   }
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Value of num3: 5.34
Value of num3: 3.14157

```**