# Watir - 使用浏览器

默认情况下，如果未指定浏览器名称，Watir 将打开 Chrome 浏览器。所需的浏览器驱动程序随 Watir 安装一起安装。如果您在使用浏览器时遇到任何问题，请按照浏览器驱动程序一章中所示安装驱动程序，并更新 `PATH` 变量中的位置。

在本章中，我们将了解如何使用 Watir 打开浏览器。

## 使用 Watir 打开浏览器的步骤

1.  打开 IDE RubyMine 并创建一个新文件：`test1.rb`

    ![使用 Watir 的浏览器](img/653aa7eff028b289f95e04c466bd52ec.png)

    ![IDE RubyMine](img/b00445d141d721e5e093f5a79115cecd.png)

2.  选择确定并单击文件模式为 ruby，如下所示 -

    ![文件模式](img/076d57e3cc68914f011a7140b3c1102c.png)

3.  单击“确定”创建文件。

现在我们将编写一个简单的代码来打开浏览器，如下所示 -

### 测试1.rb

```ruby
require 'watir'
Watir::Browser.new
```

![简单的代码](img/59c3731161b7bea35255c65b147b1acb.png)

单击 IDE 中突出显示的“运行”按钮，如上所示。单击“运行”，它将打开浏览器，如下所示 -

![运行按钮](img/ad5573f73e4a860741968d9199b42df7.png)

浏览器将自动打开和关闭。现在让我们向 `test1.rb` 添加更多代码。

我们可以指定浏览器的名称，如下所示 -

### Chrome 示例

```ruby
require 'watir'
Watir::Browser.new :chrome
```

现在让我们在测试用例中打开一个页面 URL。

### 例子

```ruby
require 'watir'
browser = Watir::Browser.new
browser.goto("https://www.google.com")
```

单击“运行”查看输出，如下所示 -

![测试用例输出](img/fc86016aa0886b294722df96b56c3f6f.png)

同样，您可以打开 `firefox`、`safari`、`Internet explorer` 浏览器。

### 火狐浏览器示例

```ruby
require 'watir'
Watir::Browser.new :firefox
```

![火狐浏览器示例](img/ad3037f1ec95a2eacaf083b80e7d25d2.png)

### Internet Explorer 示例

`Watir密码`

```ruby
require 'watir'
browser = Watir::Browser.new :ie
browser.goto("https://www.google.com")
```

当我们运行代码时，会显示以下错误 -

```
Unable to find IEDriverServer. Please download the server from
(Selenium::WebDriver::Error::WebDriverError)

http://selenium-release.storage.googleapis.com/index.html and place it
somewhere on your PATH.

More info at
https://github.com/SeleniumHQ/selenium/wiki/InternetExplorerDriver.
```

这意味着 `watir` 软件包没有 `InternetExplorer` 驱动程序。我们从这里下载了相同的内容 - [https://docs.seleniumhq.org/download/](https://docs.seleniumhq.org/download/)并在 `PATH` 变量中更新。

现在再次运行它，可以看到 Internet Explorer 浏览器打开，如下所示 -

![资源管理器浏览器打开](img/a8432504f973430c0a6c1a3adf6cac27.png)

### Watir 代码打开 Safari 浏览器

```ruby
require 'watir'
browser = Watir::Browser.new :safari
browser.goto("https://www.google.com")
```

### Watir 代码到 Microsoft Edge 浏览器

```ruby
require 'watir'
browser = Watir::Browser.new :edge
browser.goto("https://www.google.com")
```