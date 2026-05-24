# VBScript - 错误处理

* * *

编程中存在三种类型的错误：(a) 语法错误、(b) 运行时错误和 (c) 逻辑错误。

## 语法错误

语法错误，也称为解析错误，发生在 VBScript 的解释时。例如，以下行会导致语法错误，因为它缺少右括号 -

```
<script type = "text/vbscript">

   dim x,y
   x = "Tutorialspoint"
   y = Ucase(x

</script>

```

## 运行时错误

运行时错误（也称为异常）在解释后的执行过程中发生。例如，以下行会导致运行时错误，因为这里的语法是正确的，但在运行时它试图调用 fnmultiply，这是一个不存在的函数 -

```
<script type = "text/vbscript">
   Dim x,y
   x = 10
   y = 20
   z = fnadd(x,y)
   a = fnmultiply(x,y)

   Function fnadd(x,y)
      fnadd = x+y
   End Function

</script>

```

## 逻辑错误

逻辑错误可能是最难追踪的错误类型。这些错误不是语法或运行时错误的结果。相反，当您在驱动脚本的逻辑中犯了错误并且没有得到预期的结果时，就会发生这种情况。您无法捕获这些错误，因为这取决于您的业务需求要在程序中放入什么类型的逻辑。例如，将数字除以零或编写的脚本进入无限循环。

## 错误对象

A假设如果出现运行时错误，则执行将通过显示错误消息来停止。作为开发人员，如果我们想要捕获错误，那么就会使用**Error Object。**

### 例子

在下面的示例中，**Err.Number**给出错误编号，**Err.Description**给出错误描述。

```
<script type = "text/vbscript">

  Err.Raise 6     ' Raise an overflow error.
  MsgBox "Error # " & CStr(Err.Number) & " " & Err.Description
  Err.Clear       ' Clear the error.

</script>

```