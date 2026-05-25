# 简单替换密码的测试

* * *

在本章中，我们将重点使用各种方法测试替换密码，这有助于生成随机字符串，如下所示 -

```
import random, string, substitution
def main():
   for i in range(1000):
      key = substitution.getRandomKey()
      message = random_string()
      print('Test %s: String: "%s.."' % (i + 1, message[:50]))
      print("Key: " + key)
      encrypted = substitution.translateMessage(message, key, 'E')
      decrypted = substitution.translateMessage(encrypted, key, 'D')

      if decrypted != message:
         print('ERROR: Decrypted: "%s" Key: %s' % (decrypted, key))
         sys.exit()
      print('Substutition test passed!')

def random_string(size = 5000, chars = string.ascii_letters + string.digits):
   return ''.join(random.choice(chars) for _ in range(size))
if __name__ == '__main__':
   main()

```

## 输出

您可以将输出观察为随机生成的字符串，这有助于生成随机纯文本消息，如下所示 -

![弦乐](img/3a6253180d81f50982bec15575f6259d.png)

测试成功完成后，我们可以观察到输出消息**Substitution test Passed!。**

![代换](img/128bf488c4922abef8853177ea013a27.png)

因此，您可以系统地破解替代密码。