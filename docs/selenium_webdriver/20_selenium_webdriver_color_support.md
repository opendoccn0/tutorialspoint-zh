# Selenium Webdriver - 颜色支持

* * *

Selenium 具有颜色转换支持类。我们必须添加语句 from selenium.webdriver.support.color import Color 将颜色转换为 rgba/hex 格式。

### 代码实现

颜色转换支持的代码实现如下 -

```
from selenium import webdriver
from selenium.webdriver.support.color import Color
#color conversion to rgba format
print(Color.from_string('#00fe37').rgba)
#color conversion to hex format
print(Color.from_string('rgb(1, 200, 5)').hex)
#color conversion to rgba format
print(Color.from_string('green').rgba)

```

### 输出

![颜色支持](img/3aa301403f76c44f868115d0a6fabac2.png)