# 一次性一密密码的实现

* * *

**Python 包含一个用于一次性**密码实现的 hacky 实现模块。该软件包名称为 One-Time-Pad，其中包含一个命令行加密工具，该工具使用类似于一次性密码算法的加密机制。

## 安装

您可以使用以下命令来安装此模块 -

```
pip install onetimepad

```

如果您想从命令行使用它，请运行以下命令 -

```
onetimepad

```

![画中画](img/258e5f42d698a957848daf3144f31b2d.png)

### 代码

以下代码有助于生成一次性密码本密码 -

```
import onetimepad

cipher = onetimepad.encrypt('One Time Cipher', 'random')
print("Cipher text is ")
print(cipher)
print("Plain text is ")
msg = onetimepad.decrypt(cipher, 'random')

print(msg)

```

### 输出

运行上面给出的代码时，您可以观察到以下输出 -

![画中画输出](img/5e2a7db470f99454beecbb7fec7df99a.png)

**注意**- 如果密钥的长度小于消息（纯文本）的长度，则加密的消息很容易被破解。

无论如何，密钥不一定是随机的，这使得一次性密码成为一种有价值的工具。