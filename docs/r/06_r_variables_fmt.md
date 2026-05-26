# R - 变量

变量为我们提供了程序可以操作的命名存储。R 中的变量可以存储一个 Atomics 向量、一组 Atomics 向量或多个 R object 的组合。有效的变量名称由字母、数字和点或下划线字符组成。变量名称以字母或点开头，后面不跟数字。

| 变量名 | 有效性 | 原因 |
| :--- | :--- | :--- |
| `var_name2.` | 有效的 | 有字母、数字、点和下划线 |
| 变量名% | 无效的 | 具有字符“%”。仅允许点(`.`) 和下划线。 |
| `2var_名称` | 无效的 | 以数字开头 |
| `.var_name`, `变量名称` | 有效的 | 可以以点 (`.`) 开头，但点 (`.`) 后面不应跟数字。 |
| `.2var_name` | 无效的 | 起始点后跟一个数字，使其无效。 |
| `_var_name` | 无效的 | 以 `_` 开头，这是无效的 |

## 变量赋值

可以使用向左、向右和等于运算符为变量赋值。可以使用 `print()` 或 `cat()` 函数打印变量的值。`cat()` 函数将多个项目组合成连续的打印输出。

[现场演示](http://tpcg.io/ESMxZG)

```r
# Assignment using equal operator.
var.1 = c(0,1,2,3)           

# Assignment using leftward operator.
var.2 <- c("learn","R")   

# Assignment using rightward operator.   
c(TRUE,1) -> var.3           

print(var.1)
cat ("var.1 is ", var.1 ,"\n")
cat ("var.2 is ", var.2 ,"\n")
cat ("var.3 is ", var.3 ,"\n")
```

当我们执行上面的代码时，它会产生以下结果：

```
[1] 0 1 2 3
var.1 is  0 1 2 3 
var.2 is  learn R 
var.3 is  1 1 
```

**注意** - 向量 `c(TRUE,1)` 具有逻辑类和数字类的混合。因此逻辑类被强制转换为数字类，使得 `TRUE` 为 `1`。

## 变量的数据类型

在 R 中，变量本身没有声明任何数据类型，而是获取分配给它的 R 对象的数据类型。所以 R 被称为动态类型语言，这意味着我们在程序中使用同一个变量时可以一次又一次地改变它的数据类型。

[现场演示](http://tpcg.io/Py81lP)

```r
var_x <- "Hello"
cat("The class of var_x is ",class(var_x),"\n")

var_x <- 34.5
cat("  Now the class of var_x is ",class(var_x),"\n")

var_x <- 27L
cat("   Next the class of var_x becomes ",class(var_x),"\n")
```

当我们执行上面的代码时，它会产生以下结果：

```
The class of var_x is  character 
   Now the class of var_x is  numeric 
      Next the class of var_x becomes  integer
```

## 寻找变量

要了解工作区中当前可用的所有变量，我们使用 `ls()` 函数。`ls()` 函数还可以使用模式来匹配变量名称。

[现场演示](http://tpcg.io/fyjBJa)

```r
print(ls())
```

当我们执行上面的代码时，它会产生以下结果：

```
[1] "my var"     "my_new_var" "my_var"     "var.1"      
[5] "var.2"      "var.3"      "var.name"   "var_name2."
[9] "var_x"      "varname" 
```

**注意** - 这是一个示例输出，具体取决于您的环境中声明的变量。

`ls()` 函数可以使用模式来匹配变量名称。

[现场演示](http://tpcg.io/EPUA3f)

```r
# List the variables starting with the pattern "var".
print(ls(pattern = "var"))   
```

当我们执行上面的代码时，它会产生以下结果：

```
[1] "my var"     "my_new_var" "my_var"     "var.1"      
[5] "var.2"      "var.3"      "var.name"   "var_name2."
[9] "var_x"      "varname"    
```

以点(`.`)开头的变量是隐藏的，可以使用 `ls()` 函数的 `all.names = TRUE` 参数列出它们。

[现场演示](http://tpcg.io/y2gQFx)

```r
print(ls(all.names = TRUE))
```

当我们执行上面的代码时，它会产生以下结果：

```
[1] ".cars"        ".Random.seed" ".var_name"    ".varname"     ".varname2"   
[6] "my var"       "my_new_var"   "my_var"       "var.1"        "var.2"        
[11]"var.3"        "var.name"     "var_name2."   "var_x"  
```

## 删除变量

可以使用 `rm()` 函数删除变量。下面我们删除变量 `var.3`。打印变量值时会抛出错误。

[现场演示](http://tpcg.io/5SNuEb)

```r
rm(var.3)
print(var.3)
```

当我们执行上面的代码时，它会产生以下结果：

```
[1] "var.3"
Error in print(var.3) : object 'var.3' not found
```

一起使用 `rm()` 和 `ls()` 函数可以删除所有变量。

[现场演示](http://tpcg.io/4S2mcP)

```r
rm(list = ls())
print(ls())
```

当我们执行上面的代码时，它会产生以下结果：

```
character(0)
```