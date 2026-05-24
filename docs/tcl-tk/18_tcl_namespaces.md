# Tcl - 命名空间

* * *

命名空间是一组标识符的容器，用于对变量和过程进行分组。从 Tcl 版本 8.0 开始可以使用命名空间。在引入命名空间之前，存在单一的全局作用域。现在有了命名空间，我们就有了额外的全局范围分区。

## 创建命名空间

命名空间是使用**namespace**命令创建的。创建命名空间的简单示例如下所示 -

[*现场演示*](http://tpcg.io/7cECB2) *```
#!/usr/bin/tclsh

namespace eval MyMath {
  # Create a variable inside the namespace
  variable myResult
}

# Create procedures inside the namespace
proc MyMath::Add {a b } {  
  set ::MyMath::myResult [expr $a + $b]
}
MyMath::Add 10 23

puts $::MyMath::myResult

```

执行上述代码时，会产生以下结果 -

```
33

```

在上面的程序中，您可以看到有一个名称空间，其中包含变量**myResult**和过程**Add。**这使得可以在不同的命名空间下创建具有相同名称的变量和过程。

## 嵌套命名空间

Tcl 允许命名空间嵌套。下面给出了嵌套命名空间的一个简单示例 -

[*现场演示*](http://tpcg.io/xd56eR) *```
#!/usr/bin/tclsh

namespace eval MyMath {
   # Create a variable inside the namespace
   variable myResult
}

namespace eval extendedMath {
   # Create a variable inside the namespace
   namespace eval MyMath {
      # Create a variable inside the namespace
      variable myResult
   }
}
set ::MyMath::myResult "test1"
puts $::MyMath::myResult
set ::extendedMath::MyMath::myResult "test2"
puts $::extendedMath::MyMath::myResult

```

执行上述代码时，会产生以下结果 -

```
test1
test2

```

## 导入和导出命名空间

您可以在前面的命名空间示例中看到，我们使用了很多范围解析运算符，并且使用起来更加复杂。我们可以通过导入和导出名称空间来避免这种情况。下面给出一个例子 -

[*现场演示*](http://tpcg.io/eV3Srh) *```
#!/usr/bin/tclsh

namespace eval MyMath {
   # Create a variable inside the namespace
   variable myResult
   namespace export Add
}

# Create procedures inside the namespace
proc MyMath::Add {a b } {  
   return [expr $a + $b]
}

namespace import MyMath::*
puts [Add 10 30]

```

执行上述代码时，会产生以下结果 -

```
40

```

## 忘记命名空间

您可以使用**forget**子命令删除导入的命名空间。一个简单的例子如下所示 -

[*现场演示*](http://tpcg.io/QHBCij) *```
#!/usr/bin/tclsh

namespace eval MyMath {
   # Create a variable inside the namespace
   variable myResult
   namespace export Add
}

# Create procedures inside the namespace
proc MyMath::Add {a b } {  
   return [expr $a + $b]
}
namespace import MyMath::*
puts [Add 10 30]
namespace forget MyMath::*

```

执行上述代码时，会产生以下结果 -

```
40

```****