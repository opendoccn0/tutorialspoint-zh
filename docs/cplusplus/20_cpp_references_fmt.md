# C++ 参考资料

引用变量是别名，即已存在变量的另一个名称。一旦使用变量初始化引用，则可以使用变量名称或引用名称来引用该变量。

## 引用与指针

引用经常与指针混淆，但引用和指针之间的三个主要区别是 -

*   不能有 `NULL` 引用。您必须始终能够假设引用已连接到合法的存储部分。
*   一旦对某个对象的引用被初始化，就不能将其更改为引用另一个对象。指针可以随时指向另一个对象。
*   创建引用时必须对其进行初始化。指针可以随时初始化。

## 在 C++ 中创建引用

将变量名称视为附加到内存中变量位置的标签。然后，您可以将引用视为附加到该内存位置的第二个标签。因此，您可以通过原始变量名称或引用来访问变量的内容。例如，假设我们有以下示例 -

```
int i = 17;
```

我们可以如下声明 `i` 的引用变量。

```
int& r = i;
```

请阅读这些声明中的 `&` 作为**参考**。因此，将第一个声明读取为“`r` 是初始化为 `i` 的整数引用”，并将第二个声明读取为“`s` 是初始化为 `d` 的双引用”。以下示例使用了 `int` 和 `double` 的引用 -

[*现场演示*](http://tpcg.io/SS8zU0)

```
#include <iostream>

using namespace std;

int main () {
   // declare simple variables
   int    i;
   double d;

   // declare reference variables
   int&    r = i;
   double& s = d;

   i = 5;
   cout << "Value of i : " << i << endl;
   cout << "Value of i reference : " << r  << endl;

   d = 11.7;
   cout << "Value of d : " << d << endl;
   cout << "Value of d reference : " << s  << endl;

   return 0;
}
```

当上面的代码一起编译并执行时，会产生以下结果 -

```
Value of i : 5
Value of i reference : 5
Value of d : 11.7
Value of d reference : 11.7
```

引用通常用于函数参数列表和函数返回值。因此，以下是与 C++ 参考相关的两个重要主题，C++ 程序员应该清楚这些主题 -

| 先生编号 | 概念与描述 |
| --- | --- |
| 1 | [引用作为参数](/cplusplus/passing_parameters_by_references.htm "C++ 中通过引用传递参数")C++ 支持将引用作为函数参数传递，比参数更安全。 |
| 2 | [作为返回值的引用](/cplusplus/returning_values_by_reference.htm "在 C++ 中通过引用返回值")您可以像任何其他数据类型一样从 C++ 函数返回引用。 |