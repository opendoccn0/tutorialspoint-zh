# Tcl - 程序

* * *

过程只不过是带有一系列命令的代码块，这些命令提供了特定的可重用功能。它用于避免相同的代码在多个位置重复。过程相当于许多编程语言中使用的函数，并且可以在 Tcl 中借助**proc**命令来使用。

创建简单过程的语法如下所示 -

```
proc procedureName {arguments} {
   body
}

```

下面给出了一个简单的过程示例 -

[*现场演示*](http://tpcg.io/KMhxFw) *```
#!/usr/bin/tclsh

proc helloWorld {} {
   puts "Hello, World!"
}
helloWorld

```

执行上述代码时，会产生以下结果 -

```
Hello, World!

```

## 具有多个参数的过程

带参数的过程示例如下所示 -

[*现场演示*](http://tpcg.io/PPtiOJ) *```
#!/usr/bin/tclsh

proc add {a b} {
   return [expr $a+$b]
}
puts [add 10 30]

```

执行上述代码时，会产生以下结果 -

```
40

```

## 带有可变参数的过程

带参数的过程示例如下所示 -

[*现场演示*](http://tpcg.io/vEZ1mj) *```
#!/usr/bin/tclsh

proc avg {numbers} {
   set sum 0
   foreach number $numbers {
      set sum  [expr $sum + $number]
   }
   set average [expr $sum/[llength $numbers]]
   return $average
}
puts [avg {70 80 50 60}]
puts [avg {70 80 50 }]

```

执行上述代码时，会产生以下结果 -

```
65
66

```

## 带有默认参数的过程

默认参数用于提供在未提供值时可以使用的默认值。具有默认参数的过程的示例（有时称为隐式参数）如下所示 -

[*现场演示*](http://tpcg.io/53RzyP) *```
#!/usr/bin/tclsh

proc add {a {b 100} } {
   return [expr $a+$b]
}
puts [add 10 30]
puts [add 10]

```

执行上述代码时，会产生以下结果 -

```
40
110

```

## 递归过程

递归过程的示例如下所示 -

[*现场演示*](http://tpcg.io/lL7bzL) *```
#!/usr/bin/tclsh

proc factorial {number} {
   if {$number <= 1} {
      return 1
   } 
   return [expr $number * [factorial [expr $number - 1]]]

}
puts [factorial 3]
puts [factorial 5]

```

执行上述代码时，会产生以下结果 -

```
6
120

```*****