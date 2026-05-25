# Groovy - 数据类型

* * *

在任何编程语言中，都需要使用各种变量来存储各种类型的信息。变量只不过是用于存储值的保留内存位置。这意味着当您创建变量时，您会在内存中保留一些空间来存储与该变量关联的值。

您可能喜欢存储各种数据类型的信息，如字符串、字符、宽字符、整数、浮点、布尔值等。操作系统根据变量的数据类型分配内存并决定保留的内容可以存储记忆。

## 内置数据类型

Groovy 提供了多种内置数据类型。以下是 Groovy 中定义的数据类型列表 -

*   **byte** - 用于表示字节值。一个例子是 2。

*   **短**- 用于表示短数字。一个例子是 10。

*   **int** - 用于表示整数。一个例子是 1234。

*   **long** - 用于表示长数字。例如 10000090。

*   **float** - 用于表示 32 位浮点数。一个例子是 12.34。

*   **double** - 用于表示 64 位浮点数，它们是有时可能需要的更长的十进制数表示形式。例如 12.3456565。

*   **char** - 这定义了单个字符文字。一个例子是“a”。

*   **Boolean** - 这表示一个布尔值，可以是 true 或 false。

*   **字符串**- 这些是以字符链的**形式表示的文本文字。**例如“你好世界”。

## 界限值

下表显示了数字和十进制文字的最大允许值。

| 字节 | -128 至 127 |
| 短的 | -32,768 至 32,767 |
| 整数 | -2,147,483,648 至 2,147,483,647 |
| 长的 | -9,223,372,036,854,775,808 至 +9,223,372,036,854,775,807 |
| 漂浮 | 1.40129846432481707e-45 至 3.40282346638528860e+38 |
| 双倍的 | 4.94065645841246544e-324d 至 1.79769313486231570e+308d |

## 数字类

类型 除了原始类型之外，还允许使用以下对象类型（有时称为包装类型） -

*   java.lang.Byte
*   java.lang.Short
*   java.lang.Integer
*   java.lang.Long
*   java.lang.Float
*   java.lang.Double

此外，以下类可用于支持任意精度算术 -

| 姓名 | 描述 | 例子 |
| java.math.BigInteger | 不可变的任意精度有符号整数 | 30克 |
| java.math.BigDecimal | 不可变的任意精度有符号十进制数 | 3.5克 |

以下代码示例展示了如何使用不同的内置数据类型 -

[*现场演示*](http://tpcg.io/iohPBC) *```
class Example { 
   static void main(String[] args) { 
      //Example of a int datatype 
      int x = 5; 

      //Example of a long datatype 
      long y = 100L; 

      //Example of a floating point datatype 
      float a = 10.56f; 

      //Example of a double datatype 
      double b = 10.5e40; 

      //Example of a BigInteger datatype 
      BigInteger bi = 30g; 

      //Example of a BigDecimal datatype 
      BigDecimal bd = 3.5g; 

      println(x); 
      println(y); 
      println(a); 
      println(b); 
      println(bi); 
      println(bd); 
   } 
}

```

当我们运行上面的程序时，我们将得到以下结果 -

```
5 
100 
10.56 
1.05E41 
30 
3.5

```*