# JavaScript - For 循环

* * *

“ **for** ”循环是最紧凑的循环形式。它包括以下三个重要部分 -

*   循环**初始化**，我们将计数器初始化为起始值。初始化语句在循环开始之前执行。

*   测试**语句**将测试给定条件是否为真。如果条件为真，则将执行循环内给出的代码，否则控制将退出循环。

*   您可以在其中增加或减少计数器的**迭代语句**。

您可以将所有三个部分放在一行中，并用分号分隔。

## 流程图

**JavaScript 中for**循环的流程图如下 -

![For循环](img/a6cca83452465e72516c16f80a13372a.png)

### 句法

**JavaScript for**循环的语法如下 -

```
for (initialization; test condition; iteration statement) {
   Statement(s) to be executed if test condition is true
}

```

### 例子

尝试以下示例来了解**for**循环在 JavaScript 中的工作原理。

[*现场演示*](http://tpcg.io/YiJzji) *```
<html>
   <body>      
      <script type = "text/javascript">
         <!--
            var count;
            document.write("Starting Loop" + "<br />");

            for(count = 0; count < 10; count++) {
               document.write("Current Count : " + count );
               document.write("<br />");
            }         
            document.write("Loop stopped!");
         //-->
      </script>      
      <p>Set the variable to different value and then try...</p>
   </body>
</html>

```

### 输出

```
Starting Loop
Current Count : 0
Current Count : 1
Current Count : 2
Current Count : 3
Current Count : 4
Current Count : 5
Current Count : 6
Current Count : 7
Current Count : 8
Current Count : 9
Loop stopped! 
Set the variable to different value and then try...

```*