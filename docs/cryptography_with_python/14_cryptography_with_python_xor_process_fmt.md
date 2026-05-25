# 使用 Python 进行密码学 - 异或过程

在本章中，让我们了解 `XOR` 过程及其在 `Python` 中的编码。

## 算法

加解密的 `XOR` 算法将 `ASCII` 字节格式的明文转换为 `XOR` 过程，将其转换为指定的字节。它为其用户提供以下优势 -

*   快速计算
*   左右两侧无明显差异
*   易于理解和分析

### 代码

您可以使用以下代码来执行异或过程 -

```python
def xor_crypt_string(data, key = 'awesomepassword', encode = False, decode = False):
   from itertools import izip, cycle
   import base64

   if decode:
      data = base64.decodestring(data)
   xored = ''.join(chr(ord(x) ^ ord(y)) for (x,y) in izip(data, cycle(key)))

   if encode:
      return base64.encodestring(xored).strip()
   return xored
secret_data = "XOR procedure"

print("The cipher text is")
print xor_crypt_string(secret_data, encode = True)
print("The plain text fetched")
print xor_crypt_string(xor_crypt_string(secret_data, encode = True), decode = True)
```

### 输出

`XOR` 过程的代码为您提供以下输出 -

![异或](img/4dd713c9db9f931c0b0fa532f4145f3c.png)

### 解释

*   函数`xor_crypt_string()`包含一个参数来指定编码和解码模式以及字符串值。

*   基本功能由`base64`模块实现，该模块遵循`XOR`过程/操作来加密或解密纯文本/密文。

**注**- `XOR` 加密用于加密数据，很难通过暴力方法破解，即通过生成随机加密密钥来匹配正确的密文。