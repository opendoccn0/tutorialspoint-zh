# D - 合约编程

D 编程中的契约编程专注于提供一种简单且易于理解的错误处理方法。D 中的合约编程由三种类型的代码块实现：

*   `body` 块
*   `in` 块
*   `out` 块

## D 的 `body` 块

主体块包含执行的实际功能代码。`in` 和 `out` 块是可选的，而 `body` 块是强制性的。下面显示了一个简单的语法。

```
return_type function_name(function_params)
in {
   // in block
}

out (result) {
   // out block
}

body {
   // actual function block
}
```

## D 中的前置条件 `in` 块

`in` 块用于定义简单的前提条件，验证输入参数是否可接受以及是否在代码可以处理的范围内。`in` 块的好处是所有前置条件都可以保留在一起，并与函数的实际主体分开。下面显示了一个验证密码最小长度的简单示例。

[现场演示](http://tpcg.io/hGEScy)

```
import std.stdio;
import std.string;

bool isValid(string password)
in {
   assert(password.length>=5);
}

body {
   // other conditions
   return true;
}

void main() {
   writeln(isValid("password"));
}
```

当上面的代码被编译和执行时，它会产生以下结果：

```
true
```

## D 中的后置条件 `out` 块

`out` 块负责处理函数的返回值。它验证返回值是否在预期范围内。下面显示了一个包含 `in` 和 `out` 的简单示例，它将月、年转换为组合的十进制年龄形式。

[现场演示](http://tpcg.io/UohVnD)

```
import std.stdio;
import std.string;

double getAge(double months, double years)
in {
   assert(months >= 0);
   assert(months <= 12);
}

out (result) {
   assert(result >= years);
}

body {
   return years + months/12;
}

void main () {
   writeln(getAge(10, 12));
}
```

当上面的代码被编译和执行时，它会产生以下结果：

```
12.8333
```