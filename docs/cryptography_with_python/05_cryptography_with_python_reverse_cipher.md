# Python 密码学 - 逆向密码

* * *

上一章概述了如何在本地计算机上安装 Python。在本章中，您将详细了解反向密码及其编码。

## 逆向密码算法

逆向密码算法具有以下特点 -

*   反向密码使用反转纯文本字符串以转换为密文的模式。

*   加密和解密的过程是一样的。

*   要解密密文，用户只需将密文反转即可得到明文。

## 退税

反向密码的主要缺点是它非常弱。黑客可以轻松破解密文以获取原始消息。因此，反向密码不被认为是维护安全通信通道的好选择。

![退税](img/28e67177bc57867e20e13db203b06c4a.png)

### 例子

考虑一个示例，其中语句**“这是解释反向密码的程序”**将使用反向密码算法来实现。以下Python代码使用该算法来获取输出。

```
message = 'This is program to explain reverse cipher.'
translated = '' #cipher text is stored in this variable
i = len(message) - 1

while i >= 0:
   translated = translated + message[i]
   i = i - 1
print(“The cipher text is : “, translated)

```

### 输出

您可以看到反转的文本，即输出，如下图所示 -

![输出](img/2f4bb06795de580e8207c9d7fcbeb872.png)

### 解释

*   纯文本存储在变量消息中，翻译后的变量用于存储创建的密文。

*   纯文本的长度是使用**for**循环并借助**索引号**来计算的。这些字符存储在最后一行打印的密文变量**translated中。**