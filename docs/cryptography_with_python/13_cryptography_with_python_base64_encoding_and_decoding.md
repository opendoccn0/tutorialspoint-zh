# Base64编码与解码

* * *

Base64 编码将二进制数据转换为文本格式，通过通信通道传递，用户可以安全地处理文本。Base64 也称为**隐私增强电子邮件 (PEM)**，主要用于电子邮件加密过程。

Python 包含一个名为**BASE64**的模块，其中包含两个主要函数，如下所示 -

*   **base64.decode(input, output)** - 它解码指定的输入值参数并将解码的输出存储为对象。

*   **Base64.encode(input, output)** - 它对指定的输入值参数进行编码并将解码的输出存储为对象。

## 编码程序

您可以使用以下代码来执行base64编码 -

```
import base64
encoded_data = base64.b64encode("Encode this text")

print("Encoded text with base 64 is")
print(encoded_data)

```

### 输出

Base64 编码的代码为您提供以下输出 -

![Base64](img/597f25749c07c4291a92ee55b12f8ab1.png)

## 解码程序

您可以使用以下代码来执行 Base64 解码 -

```
import base64
decoded_data = base64.b64decode("RW5jb2RlIHRoaXMgdGV4dA==")

print("decoded text is ")
print(decoded_data)

```

### 输出

Base64 解码的代码为您提供以下输出 -

![Base64解码](img/5e89f71618502415ae2c1ae05ae98786.png)

## ASCII 和 Base64 之间的区别

当您使用 ASCII 和 base64 编码数据时，您可以观察到以下差异 -

*   当您使用 ASCII 编码文本时，您从文本字符串开始并将其转换为字节序列。

*   当您以 Base64 编码数据时，您从字节序列开始并将其转换为文本字符串。

### 退税

Base64算法通常用于在数据库中存储密码。主要缺点是每个解码的单词都可以通过任何在线工具轻松编码，入侵者可以轻松获取信息。