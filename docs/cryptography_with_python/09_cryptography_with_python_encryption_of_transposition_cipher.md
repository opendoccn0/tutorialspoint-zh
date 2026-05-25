# 转置密码加密

* * *

在上一章中，我们学习了转置密码。本章我们来讨论一下它的加密。

## pyperclip

**Python编程语言中pyperclip**插件的主要用途是执行跨平台模块，将文本复制并粘贴到剪贴板。您可以使用如图所示的命令安装 python **pyperclip模块**

```
pip install pyperclip

```

如果系统中已存在该需求，您可以看到以下输出 -

![pyperclip](img/3d7949efbaf6aa846b6677936c3de0ae.png)

### 代码

以 pyperclip 为主要模块的用于加密转置密码的 python 代码如下所示 -

```
import pyperclip
def main():
   myMessage = 'Transposition Cipher'
   myKey = 10
   ciphertext = encryptMessage(myKey, myMessage)

   print("Cipher Text is")
   print(ciphertext + '|')
   pyperclip.copy(ciphertext)

def encryptMessage(key, message):
   ciphertext = [''] * key

   for col in range(key):
      position = col
      while position < len(message):
         ciphertext[col] += message[position]
			position += key
      return ''.join(ciphertext) #Cipher text
if __name__ == '__main__':
   main()

```

### 输出

用于加密转置密码的程序代码（其中**pyperclip**是主要模块）给出以下输出 -

![加密转置](img/64064b890e8b96fdcf8c8b7a1ac1bfcd.png)

### 解释

*   函数**main()**调用**encryptMessage() ，其中包括使用****len**函数分割字符并以列格式迭代它们的过程。

*   main 函数在最后初始化以获得适当的输出。