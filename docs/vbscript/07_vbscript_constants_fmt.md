# VBScript - 常量

常量是一个命名的内存位置，用于保存在脚本执行期间无法更改的值。如果用户尝试更改常量值，脚本执行最终会出错。常量的声明方式与变量的声明方式相同。

## 声明常量

### 句法

```
[Public | Private] Const Constant_Name = Value
```

常量可以是公共或私有类型。使用`Public`或`Private`是可选的。公共常量可用于所有脚本和过程，而私有常量可在过程或类中使用。可以将任何值（例如数字、字符串或日期）分配给声明的常量。

### 实施例1

在此示例中，`pi` 的值为 `3.4`，它在消息框中显示圆的面积。

```
<!DOCTYPE html>
<html>
   <body>
      <script language = "vbscript" type = "text/vbscript">
         Dim intRadius
         intRadius = 20
         const pi = 3.14
         Area = pi*intRadius*intRadius
         Msgbox Area
      </script>
   </body>
</html>
```

### 实施例2

下面的示例说明了如何将字符串和日期值分配给常量。

```
<!DOCTYPE html>
<html>
   <body>
      <script language = "vbscript" type = "text/vbscript">
         Const myString = "VBScript"
         Const myDate = #01/01/2050#
         Msgbox myString
         Msgbox myDate
      </script>
   </body>
</html>
```

### 实施例3

在下面的示例中，用户尝试更改常量值；因此，它最终会出现**执行错误。**

```
<!DOCTYPE html>
<html>
   <body>
      <script language = "vbscript" type = "text/vbscript">
         Dim intRadius
         intRadius = 20
         const pi = 3.14
         pi = pi*pi	'pi VALUE CANNOT BE CHANGED.THROWS ERROR'
         Area = pi*intRadius*intRadius
         Msgbox Area
      </script>
   </body>
</html>
```