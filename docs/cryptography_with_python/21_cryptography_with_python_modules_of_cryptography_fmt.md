# Python 密码学模块

在本章中，您将详细了解Python中密码学的各个模块。

## 密码模块

它包含所有配方和原语，并提供 Python 编码的高级接口。您可以使用以下命令安装加密模块 -

```bash
pip install cryptography
```

![画中画安装](img/a223e992749f22e274d8a2eac2db3ac7.png)

### 代码

您可以使用以下代码来实现加密模块 -

```python
from cryptography.fernet import Fernet
key = Fernet.generate_key()
cipher_suite = Fernet(key)
cipher_text = cipher_suite.encrypt("This example is used to demonstrate cryptography module")
plain_text = cipher_suite.decrypt(cipher_text)
```

### 输出

上面给出的代码产生以下输出 -

![验证](img/d6d072021b3caf53370d8c84a3d995f0.png)

此处给出的代码用于验证密码并创建其哈希值。它还包括用于验证密码以进行身份验证的逻辑。

```python
import uuid
import hashlib

def hash_password(password):
   # uuid is used to generate a random number of the specified password
   salt = uuid.uuid4().hex
   return hashlib.sha256(salt.encode() + password.encode()).hexdigest() + ':' + salt

def check_password(hashed_password, user_password):
   password, salt = hashed_password.split(':')
   return password == hashlib.sha256(salt.encode() + user_password.encode()).hexdigest()

new_pass = input('Please enter a password: ')
hashed_password = hash_password(new_pass)
print('The string to store in the db is: ' + hashed_password)
old_pass = input('Now please enter the password again to check: ')

if check_password(hashed_password, old_pass):
   print('You entered the right password')
else:
   print('Passwords do not match')
```

### 输出

**场景 1** - 如果您输入了正确的密码，您可以找到以下输出 -

![正确的密码](img/e50ff5b5bfba88da02fc1024c9352a0a.png)

**场景 2** - 如果我们输入错误的密码，您可以看到以下输出 -

![密码错误](img/69d48d63df8d03e3856cc7baa2cd9667.png)

### 解释

`Hashlib`包用于在数据库中存储密码。在此程序中，使用`salt`在实现哈希函数之前将随机序列添加到密码字符串中。