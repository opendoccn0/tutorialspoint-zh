# Python - 将二进制转换为 ASCII

* * *

ASCII 到二进制以及二进制到 ascii 的转换由内置的 binascii 模块执行。它具有非常直接的用法，具有获取输入数据并进行转换的函数。**下面的程序显示了 binascii 模块及其名为b2a_uu**和**a2b_uu**的函数的使用。uu 代表“UNIX 到 UNIX 编码”，负责根据程序要求将数据从字符串转换为二进制和 ascii 值。

```
import binascii

text = "Simply Easy Learning"

# Converting binary to ascii
data_b2a = binascii.b2a_uu(text)
print "**Binary to Ascii** \n"
print data_b2a

# Converting back from ascii to binary 
data_a2b = binascii.a2b_uu(data_b2a)
print "**Ascii to Binary** \n"
print data_a2b

```

当我们运行上面的程序时，我们得到以下输出 -

```
**Binary to Ascii** 

44VEM&QY($5AWD@3&5AFYI;F

**Ascii to Binary** 

Simply Easy Learning

```