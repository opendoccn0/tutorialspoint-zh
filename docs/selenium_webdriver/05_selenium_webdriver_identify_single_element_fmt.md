# Selenium Webdriver - 识别单个元素

***

导航到网页后，我们必须与页面上可用的 Web 元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

## 按 ID

为此，我们的首要工作是识别元素。我们可以使用元素的 `id` 属性来识别它，并使用 `find_element_by_id` 方法。这样，就会返回第一个与属性 `id` 的值匹配的元素。如果没有与 `id` 属性值匹配的元素，则应抛出 `NoSuchElementException`。

**识别元素的语法**如下：

```
driver.find_element_by_id("value of id attribute")
```

让我们看一下 Web 元素的 html 代码：

![按 ID](img/07ca143371a96cf0450fce34c6316941.png)

上图中突出显示的编辑框有一个值为 `gsc-i-id1` 的 `id` 属性。让我们在识别后尝试在这个编辑框中输入一些文本。

### 代码实现

识别网页元素的代码实现如下：

```
from selenium import webdriver
#set chromedriver.exe path
driver = webdriver.Chrome(executable_path='../drivers/chromedriver')
#url launch
driver.get("https://www.tutorialspoint.com/index.htm")
#identify edit box with id
l = driver.find_element_by_id('gsc-i-id1')
#input text
l.send_keys('Selenium')
#obtain value entered
v = l.get_attribute('value')
print('Value entered: ' + v)
#driver quit
driver.quit()
```

### 输出

![镀铬驱动程序](img/217da9d49b5b1a6fa56ff4add3eea30e.png)

输出显示消息 - Process with exit code 0 表示上述 Python 代码执行成功。此外，在编辑框中输入的值（从 `get_attribute` 方法获得）- `Selenium` 会打印在控制台中。

## 按名字

导航到网页后，我们必须与页面上可用的 Web 元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。我们可以使用元素的 `name` 属性来识别它，并使用 `find_element_by_name` 方法。这样，返回与属性名称匹配的第一个元素。如果没有与 `name` 属性值匹配的元素，则应抛出 `NoSuchElementException`。

**通过名称识别单个元素的语法**如下：

```
driver.find_element_by_name("value of name attribute")
```

让我们看看 Web 元素的 html 代码，如下所示：

![按名字](img/8fffab51b118531acced59f85ef495db.png)

上图中突出显示的编辑框具有带有值 `搜索` 的 `name` 属性。让我们在识别后尝试在这个编辑框中输入一些文本。

### 代码实现

通过名称识别单个元素的代码实现如下：

```
from selenium import webdriver
#set chromedriver.exe path
driver = webdriver.Chrome(executable_path='../drivers/chromedriver')
#url launch
driver.get("https://www.tutorialspoint.com/index.htm")
#identify edit box with name
l = driver.find_element_by_name('search')
#input text
l.send_keys('Selenium Java')
#obtain value entered
v = l.get_attribute('value')
print('Value entered: ' + v)
#driver close
driver.close()
```

### 输出

![](img/5093799ff703aca5ac1f012d4e3dc733.png)

输出显示消息 - Process with exit code 0 表示上述 Python 代码执行成功。此外，在编辑框中输入的值（从 `get_attribute` 方法获得） - `Selenium Java` 会打印在控制台中。

## 按类名

导航到网页后，我们必须与页面上可用的 Web 元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。我们可以使用元素的类属性来识别它，并使用 `find_element_by_class_name` 方法。由此，返回具有属性类的匹配值的第一个元素。如果没有与类属性值匹配的元素，则应抛出 `NoSuchElementException`。

**通过类名识别单个元素的语法**如下：

```
driver.find_element_by_class_name("value of class attribute")
```

让我们看看 Web 元素的 html 代码，如下所示：

![按类名](img/dc716df55134560e6976db1c4fc5b346.png)

上图中突出显示的 Web 元素具有带有值 `标题` 的类属性。让我们在识别该元素后尝试获取该元素的文本。

### 代码实现

通过 `ClassName` 识别单个元素的代码实现如下：

```
from selenium import webdriver
#set chromedriver.exe path
driver = webdriver.Chrome(executable_path='../drivers/chromedriver')
#url launch
driver.get("https://www.tutorialspoint.com/about/about_careers.htm")
#identify edit box with class
l = driver.find_element_by_class_name('heading')
#identify text
v = l.text
#text obtained
print('Text is: ' + v)
#driver close
driver.close()
```

### 输出

![按类名输出](img/eb43e9ace407dcf75f2fc47bdd01213b.png)

输出显示消息 - Process with exit code 0 表示上述 Python 代码执行成功。此外，Web 元素的文本（从 `text` 方法获得）- `About Tutorialspoint` 也会打印在控制台中。

## 按标签名称

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。我们可以使用元素的标记名来识别它，并使用 `find_element_by_tag_name` 方法。这样，将返回具有匹配标记名的第一个元素。如果不存在具有匹配标记名的元素，则应抛出 `NoSuchElementException`。

**通过 `Tagname` 识别单个元素的语法**如下：

```
driver.find_element_by_tag_name("tagname of element")
```

让我们看看 Web 元素的 html 代码，如下所示：

![按标签名称](img/2e5621c2fd4aad8e8f441943ae3b239a.png)

上图中突出显示的编辑框有一个标记名 - `input`。让我们在识别后尝试在这个编辑框中输入一些文本。

### 代码实现

通过 `Tagname` 识别单个元素的代码实现如下：

```
from selenium import webdriver
#set chromedriver.exe path
driver = webdriver.Chrome(executable_path='../drivers/chromedriver')
#url launch
driver.get("https://www.tutorialspoint.com/index.htm")
#identify edit box with tagname
l = driver.find_element_by_tag_name('input')
#input text
l.send_keys('Selenium Python')
#obtain value entered
v = l.get_attribute('value')
print('Value entered: ' + v)
#driver close
driver.close()
```

### 输出

![按标签名输出](img/59648098b5b5a60685475012898f3738.png)

输出显示消息 - Process with exit code 0 表示上述 Python 代码执行成功。此外，在编辑框中输入的值（从 `get_attribute` 方法获得） - `Selenium Python` 会打印在控制台中。

## 通过链接文本

一旦我们导航到网页，我们就可以通过单击链接来与网络元素交互以完成我们的自动化测试用例。链接文本用于具有锚标记的元素。

为此，我们的首要工作是识别元素。我们可以使用元素的链接文本属性来识别它，并利用 `find_element_by_link_text` 方法。这样，将返回与给定链接文本匹配的第一个元素。如果没有与链接文本的值匹配的元素，则应抛出 `NoSuchElementException`。

**通过链接文本识别单个元素的语法**如下：

```
driver.find_element_by_link_text("value of link text")
```

让我们看看 Web 元素的 html 代码，如下所示：

![通过链接文本](img/b3651a4c0151367c45fa25a220d3fd54.png)

上图中突出显示的链接有一个标记名 - `a` 和链接文本 - `隐私政策`。让我们在识别后尝试点击这个链接。

### 代码实现

通过链接文本识别单个元素的代码实现如下：

```
from selenium import webdriver
driver = webdriver.Chrome(executable_path='../drivers/chromedriver')
#url launch
driver.get("https://www.tutorialspoint.com/about/about_careers.htm")
#identify link with link text
l = driver.find_element_by_link_text('Privacy Policy')
#perform click
l.click()
print('Page navigated after click: ' + driver.title)
#driver quit
driver.quit()
```

### 输出

![通过链接文本输出](img/888301f02999ce53123f7afd7cdde6fd.png)

输出显示消息 - Process with exit code 0 表示上述 Python 代码执行成功。此外，应用程序的页面标题（从 `driver.title` 方法获取） - `关于 Tutorials Point 的隐私政策 - Tutorialspoint` 也会打印在控制台中。

## 通过部分链接文本

导航到网页后，我们可以通过单击链接来与 Web 元素进行交互，以完成我们的自动化测试用例。部分链接文本用于具有锚标记的元素。

为此，我们的首要工作是识别元素。我们可以使用元素的部分链接文本属性来进行识别，并利用 `find_element_by_partial_link_text` 方法。这样，返回具有给定部分链接文本的匹配值的第一个元素。如果不存在与部分链接文本的匹配值的元素，则应抛出 `NoSuchElementException`。

**通过部分链接文本识别单个元素的语法**如下：

```
driver.find_element_by_partial_link_text("value of partial link text")
```

让我们看看 Web 元素的 html 代码，如下所示：

![通过部分链接文本](img/15b5482ccac51d17b937ff6f5910aaf0.png)

上图中突出显示的链接有一个标记名 - `a` 和部分链接文本 - `Refund`。让我们在识别后尝试点击这个链接。

### 代码实现

通过部分链接文本识别单个元素的代码实现如下：

```
from selenium import webdriver
driver = webdriver.Chrome(executable_path='../drivers/chromedriver')
#url launch
driver.get("https://www.tutorialspoint.com/about/about_careers.htm")
#identify link with partial link text
l = driver.find_element_by_partial_link_text('Refund')
#perform click
l.click()
print('Page navigated after click: ' + driver.title)
#driver quit
driver.quit()
```

### 输出

![通过部分链接文本输出](img/4f8fc8f0170072441aef30956456e503.png)

输出显示消息 - Process with exit code 0 表示上述 Python 代码执行成功。此外，应用程序的页面标题（从 `driver.title` 方法获取） - `退货、退款和取消政策 - Tutorialspoint` 也会打印在控制台中。

## 通过 CSS 选择器

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。我们可以为元素创建一个 CSS 选择器来识别它，并使用 `find_element_by_css_selector` 方法。这样，就会返回与给定 CSS 匹配的第一个元素。

如果没有与 CSS 值匹配的元素，则会抛出 `NoSuchElementException`。

CSS 选择器识别单个元素的语法如下 -

```
driver.find_element_by_css_selector("value of css")
```

### 创建 CSS 表达式的规则

下面讨论创建 CSS 表达式的规则：

*   要使用 CSS 来标识元素，表达式应为 `tagname[attribute='value']`。我们还可以专门使用 `id` 属性来创建 CSS 表达式。
*   对于 `id`，CSS 表达式的格式应该是 `tagname#id`。例如，`input#txt` [这里 `input` 是标记名，`txt` 是 `id` 属性的值]。
*   对于 `class`，CSS 表达式的格式应该是 `tagname.class`。例如，`input.cls-txt` [此处 `input` 是标记名，`cls-txt` 是类属性的值]。
*   如果父元素有 n 个子元素，并且我们想要识别第 n 个子元素，则 CSS 表达式应该具有 `nth-of-type(n)`。

![CSS 表达式](img/f101cbc56d2e2583909be6a680224da8.png)

在上面的代码中，如果我们要识别 `ul[问答]` 的第四个 `li` 子级，则 CSS 表达式应该是 `ul.reading li:nth-of-type(4)`。同样，要识别最后一个子节点，CSS 表达式应为 `ul.reading li:last-child`。

对于值动态变化的属性，我们可以使用 `^=` 来定位属性值以特定文本开头的元素。例如，`input[name^='qa']` 这里，`input` 是标记名，`name` 属性的值以 `qa` 开头。

对于值动态变化的属性，我们可以使用 `$=` 来定位属性值以特定文本结尾的元素。例如，`input[class $='txt']` 这里，`input` 是标记名，`class` 属性的值以 `txt` 结尾。

对于值动态变化的属性，我们可以使用 `*=` 来定位属性值包含特定子文本的元素。例如，`input[name*='nam']` 这里，`input` 是标记名，`name` 属性的值包含子文本 `nam`。

让我们看看 Web 元素的 HTML 代码，如下所示 -

![网页元素](img/4ad2a476629a1a5145d8e31d93c87bd3.png)

上图中突出显示的编辑框有一个带有值 `search` 的 `name` 属性，CSS 表达式应为 `input[name='search']`。让我们在识别后尝试在这个编辑框中输入一些文本。

### 代码实现

CSS 选择器识别单个元素的代码实现如下：

```
from selenium import webdriver
driver = webdriver.Chrome(executable_path='../drivers/chromedriver')
#implicit wait time
driver.implicitly_wait(5)
#url launch
driver.get("https://www.tutorialspoint.com/index.htm")
#identify element with css
l = driver.find_element_by_css_selector("input[name='search']")
l.send_keys('Selenium Python')
v = l.get_attribute('value')
print('Value entered is: ' + v)
#driver quit
driver.quit()
```

### 输出

![Selenium Python](img/6776bc141ea5abd00cb480794aac4fa6.png)

输出显示消息 - `Process with exit code 0` 表示上述 Python 代码执行成功。此外，在编辑框中输入的值（从 `get_attribute` 方法获得） - `Selenium Python` 会打印在控制台中。

## 通过 XPath

导航到网页后，我们必须与页面上可用的网络元素进行交互，例如单击链接/按钮、在编辑框中输入文本等，以完成我们的自动化测试用例。

为此，我们的首要工作是识别元素。我们可以为元素创建一个 XPath 来识别它，并使用 `find_element_by_xpath` 方法。这样，就会返回与给定 XPath 的匹配值的第一个元素。

如果没有与 XPath 的值匹配的元素，则应抛出 `NoSuchElementException`。

通过 XPath 识别单个元素的语法如下 -

```
driver.find_element_by_xpath("value of xpath")
```

### 创建 XPath 表达式的规则

下面讨论创建 XPath 表达式的规则 -

*   要使用 XPath 标识元素，表达式应为 `//tagname[@attribute='value']`。XPath 可以有两种类型——相对路径和绝对路径。绝对 XPath 以 `/` 符号开头，从根节点开始直到我们想要识别的元素。

    例如，

    ```
    /html/body/div[1]/div/div[1]/a
    ```

*   相对 XPath 以 `//` 符号开始，并不从根节点开始。

    例如，

    ```
    //img[@alt='tutorialspoint']
    ```

让我们看看突出显示的链接 - `Home` 从根开始的 HTML 代码。

![突出显示的链接](img/86dd8136dfe6b7f052f4a9c8327d12c6.png)

该元素的绝对 XPath 如下 -

```
/html/body/div[1]/div/div[1]/a.
```

元素 `Home` 的相对 XPath 可以如下 -

```
//a[@title='TutorialsPoint - Home'].
```

![主页选项卡](img/d24bbafbbf8483142bb8a1a68705011d.png)

### 功能

还有一些函数可以帮助构建相对 XPath 表达式。

`text()`

它用于通过页面上的可见文本来标识元素。XPath 表达式如下 -

```
//*[text()='Home'].
```

![功能](img/046fc74478b50f9bc6daf5ce8c074e89.png)

`starts-with()`

它用于标识属性值以特定文本开头的元素。此函数通常用于其值在每次页面加载时发生变化的属性。

让我们看看链接 `Q/A` 的 HTML -

![XPath 表达式](img/6a2a801b08d6ff72ade7570af992f51f.png)

XPath 表达式应如下所示：

```
//a[starts-with(@title, 'Questions &')].
```

![starts-with](img/2da10b9b928867343ee18ba0f97693bb.png)

`contains()`

它标识其属性值包含子文本的元素。此函数通常用于其值在每次页面加载时发生变化的属性。

XPath 表达式如下 -

```
//a[contains(@title, 'Questions & Answers')].
```

![contains](img/0f19e164f5533593c1b3f83337bcc386.png)

让我们看看 webelement 的 HTML 代码，如下所示 -

![编辑框突出显示](img/2ecd56a86c3f0cf423ba717366b1ea5f.png)

上图中突出显示的编辑框有一个带有值 `search` 的 `name` 属性，XPath 表达式应为 `//input[@name='search']`。让我们在识别后尝试在这个编辑框中输入一些文本。

### 代码实现

通过 XPath 识别单个元素的代码实现如下 -

```
from selenium import webdriver
driver = webdriver.Chrome(executable_path='../drivers/chromedriver')
#implicit wait time
driver.implicitly_wait(5)
#url launch
driver.get("https://www.tutorialspoint.com/index.htm")
#identify element with xpath
l = driver.find_element_by_xpath("//input[@name='search']")
l.send_keys('Selenium Python')
v = l.get_attribute('value')
print('Value entered is: ' + v)
#driver quit
driver.quit()
```

### 输出

![Python 输出](img/d8c67daa8117e6ef40f8556e5b0b6cac.png)

输出显示消息 - `Process with exit code 0` 表示上述 Python 代码执行成功。此外，在编辑框中输入的值（从 `get_attribute` 方法获得） - `Selenium Python` 会打印在控制台中。