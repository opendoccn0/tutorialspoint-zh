# Go - 递归

* * *

递归是以自相似的方式重复项目的过程。同样的概念也适用于编程语言。如果程序允许在同一函数内调用函数，则称为递归函数调用。看一下下面的例子 -

```
func recursion() {
   recursion() /* function calls itself */
}
func main() {
   recursion()
}

```

Go 编程语言支持递归。也就是说，它允许函数调用自身。但是在使用递归时，程序员需要小心地定义函数的退出条件，否则它将继续成为无限循环。

## Go 中的递归示例

递归函数对于解决许多数学问题非常有用，例如计算数字的阶乘、生成斐波那契数列等。

### 示例 1：在 Go 中使用递归计算阶乘

以下示例使用递归函数计算给定数字的阶乘 -

[*现场演示*](http://tpcg.io/5WHOT5) *```
package main

import "fmt"

func factorial(i int)int {
   if(i <= 1) {
      return 1
   }
   return i * factorial(i - 1)
}
func main() { 
   var i int = 15
   fmt.Printf("Factorial of %d is %d", i, factorial(i))
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
Factorial of 15 is 1307674368000

```

## 示例 2：在 Go 中使用递归的斐波那契数列

以下示例显示如何使用递归函数生成给定数字的斐波那契数列 -

[*现场演示*](http://tpcg.io/6oOFE0) *```
package main

import "fmt"

func fibonaci(i int) (ret int) {
   if i == 0 {
      return 0
   }
   if i == 1 {
      return 1
   }
   return fibonaci(i-1) + fibonaci(i-2)
}
func main() {
   var i int
   for i = 0; i < 10; i++ {
      fmt.Printf("%d ", fibonaci(i))
   }
}

```

当上面的代码被编译并执行时，它会产生以下结果 -

```
0 1 1 2 3 5 8 13 21 34 

```**