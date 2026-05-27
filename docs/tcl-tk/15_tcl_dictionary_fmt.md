# Tcl - 字典

字典是将值映射到键的安排。传统字典的语法如下所示：

```tcl
dict set dictname key value
# or 
dict create dictname key1 value1 key2 value2 .. keyn valuen
```

下面显示了创建字典的一些示例（[现场演示](http://tpcg.io/f6ZfYq)）：

```tcl
#!/usr/bin/tclsh

dict set colours  colour1 red 
puts $colours
dict set colours  colour2 green
puts $colours

set colours [dict create colour1 "black" colour2 "white"]
puts $colours
```

执行上述代码时，会产生以下结果：

```
colour1 red
colour1 red colour2 green
colour1 black colour2 white
```

## 字典的大小

获取字典大小的语法如下所示：

```tcl
[dict size dictname]
```

打印尺寸的示例如下所示（[现场演示](http://tpcg.io/vHtZog)）：

```tcl
#!/usr/bin/tclsh

set colours [dict create colour1 "black" colour2 "white"]
puts [dict size $colours]
```

执行上述代码时，会产生以下结果：

```
2
```

## 字典迭代

用于打印字典键和值的简单字典迭代如下所示（[现场演示](http://tpcg.io/3g6H2G)）：

```tcl
#!/usr/bin/tclsh

set colours [dict create colour1 "black" colour2 "white"]
foreach item [dict keys $colours] {
   set value [dict get $colours $item]
   puts $value
}
```

执行上述代码时，会产生以下结果：

```
black
white
```

## 字典中键的值

检索字典中键的值的语法如下所示：

```tcl
[dict get $dictname $keyname]
```

下面给出了检索键值的示例（[现场演示](http://tpcg.io/ueI1l5)）：

```tcl
#!/usr/bin/tclsh

set colours [dict create colour1 "black" colour2 "white"]
set value [dict get $colours colour1]
puts $value
```

执行上述代码时，会产生以下结果：

```
black
```

## 字典中的所有键

检索字典中所有键的语法如下所示：

```tcl
[dict keys $dictname]
```

打印所有键的示例如下所示（[现场演示](http://tpcg.io/sY3I6O)）：

```tcl
#!/usr/bin/tclsh

set colours [dict create colour1 "black" colour2 "white"]
set keys [dict keys $colours]
puts $keys
```

执行上述代码时，会产生以下结果：

```
colour1 colour2
```

## 字典中的所有值

检索字典中所有值的语法如下所示：

```tcl
[dict values $dictname]
```

打印所有值的示例如下所示（[现场演示](http://tpcg.io/gXBOlN)）：

```tcl
#!/usr/bin/tclsh

set colours [dict create colour1 "black" colour2 "white"]
set values [dict values $colours]
puts $values
```

执行上述代码时，会产生以下结果：

```
black white
```

## 键存在于字典中

检查字典中是否存在键的语法如下所示：

```tcl
[dict exists $dictname $key]
```

检查字典中是否存在键的示例如下所示（[现场演示](http://tpcg.io/Jveoyj)）：

```tcl
#!/usr/bin/tclsh

set colours [dict create colour1 "black" colour2 "white"]
set result [dict exists $colours colour1]
puts $result
```

执行上述代码时，会产生以下结果：

```
1
```