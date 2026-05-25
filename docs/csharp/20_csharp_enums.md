# C# - 枚举

* * *

枚举是一组命名的整数常量。枚举类型是使用**enum**关键字声明的。

C# 枚举是值数据类型。换句话说，枚举包含它自己的值，不能继承或不能传递继承。

## 声明*枚举*变量

声明枚举的一般语法是 -

```
enum <enum_name> {
   enumeration list 
};

```

在哪里，

*   enum_name指定枚举类型名称*。*

*   *枚举列表*是以逗号分隔的标识符列表。

枚举列表中的每个符号都代表一个整数值，该值比其前面的符号大 1。默认情况下，第一个枚举符号的值为 0。例如 -

```
enum Days { Sun, Mon, tue, Wed, thu, Fri, Sat };

```

## 例子

以下示例演示了枚举变量的使用 -

[*现场演示*](http://tpcg.io/JkqN9p) *```
using System;

namespace EnumApplication {
   class EnumProgram {
      enum Days { Sun, Mon, tue, Wed, thu, Fri, Sat };

      static void Main(string[] args) {
         int WeekdayStart = (int)Days.Mon;
         int WeekdayEnd = (int)Days.Fri;

         Console.WriteLine("Monday: {0}", WeekdayStart);
         Console.WriteLine("Friday: {0}", WeekdayEnd);
         Console.ReadKey();
      }
   }
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Monday: 1
Friday: 5

```*