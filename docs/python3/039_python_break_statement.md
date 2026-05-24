# Python 中断语句

* * *

## Python 中断语句

它终止当前循环并在下一条语句处恢复执行，就像 C 中传统的break语句一样。

Break 最常见的用途是触发某些外部条件，需要快速退出循环。Break语句既可以用在*while 循环中***，**也可以用在*for*循环中。

 **如果使用嵌套循环，break 语句会停止最内层循环的执行，并开始执行该块之后的下一行代码。

## 句法

**Python 中的break**语句的语法如下 -

```
break

```

## 流程图

![Python 中断语句](img/38ef80825179aebe87aaaedddcba0055.png)

## 例子

```
for letter in 'Python':     # First Example
   if letter == 'h':
      break
   print ('Current Letter :', letter)

var = 10                    # Second Example
while var > 0:              
   print ('Current variable value :', var)
   var = var -1
   if var == 5:
      break

print ("Good bye!")

```

执行上述代码时，会产生以下结果 -

```
Current Letter : P
Current Letter : y
Current Letter : t
Current variable value : 10
Current variable value : 9
Current variable value : 8
Current variable value : 7
Current variable value : 6
Good bye!

```**