# HTML - 电子邮件链接

* * *

在网页上放置 HTML 电子邮件链接并不困难，但可能会给您的电子邮件帐户带来不必要的垃圾邮件问题。有些人可以运行程序来收集这些类型的电子邮件，然后以各种方式使用它们发送垃圾邮件。

您可以有另一种选择来方便人们向您发送电子邮件。一种选择是使用 HTML 表单收集用户数据，然后使用 PHP 或 CGI 脚本发送电子邮件。

一个简单的例子，请查看我们的[联系我们](/about/contact_us.htm)表格。我们使用此表格获取用户反馈，然后使用一个 CGI 程序来收集此信息并向我们发送电子邮件到给定的电子邮件 ID。

**注意- 您将在**[HTML 表单](/html/html_forms.htm)中了解 HTML 表单，并在我们的另一个教程[**Perl CGI 编程**](/perl/perl_cgi_programming.htm)中了解 CGI 。

## HTML 电子邮件标签

HTML **<a>**标签为您提供指定电子邮件地址以发送电子邮件的选项。使用 <a> 标签作为电子邮件标签时，您将使用**mailto: 电子邮件地址**以及*href*属性。**以下是使用mailto**而不是使用 http 的语法。

```
<a href = "mailto: abc@example.com">Send Email</a>

```

此代码将生成以下链接，您可以使用该链接发送电子邮件。

```
Send Email 

```

现在，如果用户单击此链接，它将启动安装在用户计算机上的一个电子邮件客户端（如 Lotus Notes、Outlook Express 等）。使用此选项发送电子邮件还存在另一个风险，因为如果用户的计算机上没有安装电子邮件客户端，则将无法发送电子邮件。

## 默认设置

您可以指定默认*电子邮件主题*和*电子邮件正文*以及您的电子邮件地址。以下是使用默认主题和正文的示例。

```
<a href = "mailto:abc@example.com?subject = Feedback&body = Message">
Send Feedback
</a>

```

此代码将生成以下链接，您可以使用该链接发送电子邮件。

```
Send Feedback

```