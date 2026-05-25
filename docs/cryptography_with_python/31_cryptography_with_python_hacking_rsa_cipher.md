# 破解 RSA 密码

* * *

对于较小的素数，破解 RSA 密码是可能的，但如果使用较大的素数，则被认为是不可能的。RSA 密码难以破解的原因如下：

*   暴力攻击是行不通的，因为有太多可能的密钥需要破解。而且，这会消耗大量时间。

*   字典攻击在 RSA 算法中不起作用，因为密钥是数字且不包含任何字符。

*   字符的频率分析非常难以遵循，因为单个加密块代表各种字符。

*   没有特定的数学技巧可以破解 RSA 密码。

RSA 解密方程为 -

```
M = C^d mod n

```

在小素数的帮助下，我们可以尝试破解 RSA 密码，示例代码如下 -

```
def p_and_q(n):
   data = []
   for i in range(2, n):
      if n % i == 0:
         data.append(i)
   return tuple(data)

def euler(p, q):
   return (p - 1) * (q - 1)

def private_index(e, euler_v):
   for i in range(2, euler_v):
      if i * e % euler_v == 1:
         return i

def decipher(d, n, c):
   return c ** d % n
	def main():
      e = int(input("input e: "))
      n = int(input("input n: "))
      c = int(input("input c: "))

      # t = 123
      # private key = (103, 143)
      p_and_q_v = p_and_q(n)
      # print("[p_and_q]: ", p_and_q_v)
      euler_v = euler(p_and_q_v[0], p_and_q_v[1])

      # print("[euler]: ", euler_v)
      d = private_index(e, euler_v)
      plain = decipher(d, n, c)
      print("plain: ", plain)
if __name__ == "__main__":
   main()

```

## 输出

上面的代码产生以下输出 -

![破解 RSA 密码](img/af9bd179aa73c96edb73faed84b09735.png)