# Arduino - 变量和常量

* * *

在我们开始解释变量类型之前，我们需要确保您完全理解一个非常重要的主题，称为变量**范围**。

## 什么是变量作用域？

Arduino 使用的 C 编程语言中的变量有一个称为作用域的属性。作用域是程序的一个区域，可以在三个地方声明变量。他们是 -

*   在函数或块内部，称为**局部变量**。
*   在函数参数的定义中，称为**形式参数**。
*   在所有函数之外，这称为**全局变量**。

### 局部变量

在函数或块内声明的变量是局部变量。它们只能由该函数或代码块内的语句使用。局部变量在其自身之外无法发挥作用。以下是使用局部变量的示例 -

```
Void setup () {

}

Void loop () {
   int x , y ;
   int z ; Local variable declaration
   x = 0;
   y = 0; actual initialization
   z = 10;
}

```

### 全局变量

全局变量在所有函数之外定义，通常在程序的顶部。全局变量将在程序的整个生命周期中保持其值。

全局变量可以被任何函数访问。也就是说，全局变量在声明后即可在整个程序中使用。

以下示例使用全局变量和局部变量 -

```
Int T , S ;
float c = 0 ; Global variable declaration

Void setup () {

}

Void loop () {
   int x , y ;
   int z ; Local variable declaration
   x = 0;
   y = 0; actual initialization
   z = 10;
}

```