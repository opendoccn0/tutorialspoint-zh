# 烧瓶 – 邮件

基于 Web 的应用程序通常需要具有向用户/客户端发送邮件的功能。`Flask-Mail`扩展使得与任何电子邮件服务器建立简单的界面变得非常容易。

首先，应在 `pip` 实用程序的帮助下安装 `Flask-Mail` 扩展。

```bash
pip install Flask-Mail
```

然后需要通过设置以下应用程序参数的值来配置 `Flask-Mail`。

| 编号 | 参数及说明 |
| :--- | :--- |
| 1 | `MAIL_SERVER` 电子邮件服务器的名称/IP 地址 |
| 2 | `MAIL_PORT` 使用的服务器端口号 |
| 3 | `MAIL_USE_TLS` 启用/禁用传输安全层加密 |
| 4 | `MAIL_USE_SSL` 启用/禁用安全套接字层加密 |
| 5 | `MAIL_DEBUG` 调试支持。默认为 Flask 应用程序的调试状态 |
| 6 | `MAIL_USERNAME` 发件人的用户名 |
| 7 | `MAIL_PASSWORD` 发件人密码 |
| 8 | `MAIL_DEFAULT_SENDER` 设置默认发件人 |
| 9 | `MAIL_MAX_EMAILS` 设置要发送的最大邮件数 |
| 10 | `MAIL_SUPPRESS_SEND` 如果 `app.testing` 设置为 `true`，则发送被抑制 |
| 11 | `MAIL_ASCII_ATTACHMENTS` 如果设置为 `true`，附加文件名将转换为 ASCII |

`flask-mail` 模块包含以下重要类的定义。

## Mail 类

它管理电子邮件消息传递要求。类构造函数采用以下形式：

```python
flask-mail.Mail(app = None)
```

构造函数将 Flask 应用程序对象作为参数。

## Mail 类的方法

| 编号 | 方法与说明 |
| :--- | :--- |
| 1 | `send()` 发送 `Message` 类对象的内容 |
| 2 | `connect()` 打开与邮件主机的连接 |
| 3 | `send_message()` 发送消息对象 |

## Message 类

它封装了电子邮件消息。`Message` 类构造函数有几个参数：

```python
flask-mail.Message(subject, recipients, body, html, sender, cc, bcc,
   reply-to, date, charset, extra_headers, mail_options, rcpt_options)
```

## Message 类方法

`attach()` - 将附件添加到消息中。该方法采用以下参数：

* `filename` - 要附加的文件名
* `content_type` - 文件的 MIME 类型
* `data` - 原始文件数据
* `disposition` - 内容处置（如果有）。

`add_recipient()` - 将另一个收件人添加到消息中

在下面的示例中，Google gmail 服务的 SMTP 服务器用作 `Flask-Mail` 配置的 `MAIL_SERVER`。

**步骤 1** - 从代码中的 `flask_mail` 模块导入 `Mail` 和 `Message` 类。

```python
from flask_mail import Mail, Message
```

**步骤 2** - 然后按照以下设置配置 `Flask-Mail`。

```python
app.config['MAIL_SERVER']='smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'yourId@gmail.com'
app.config['MAIL_PASSWORD'] = '*****'
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True
```

**步骤 3** - 创建 `Mail` 类的实例。

```python
mail = Mail(app)
```

**步骤 4** - 在由 URL 规则 `'/'` 映射的 Python 函数中设置 `Message` 对象。

```python
@app.route("/")
def index():
   msg = Message('Hello', sender = 'yourId@gmail.com', recipients = ['id1@gmail.com'])
   msg.body = "This is the email body"
   mail.send(msg)
   return "Sent"
```

**步骤 5** - 完整代码如下。在 Python Shell 中运行以下脚本并访问 `http://localhost:5000/`。

```python
from flask import Flask
from flask_mail import Mail, Message

app =Flask(__name__)
mail=Mail(app)

app.config['MAIL_SERVER']='smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'yourId@gmail.com'
app.config['MAIL_PASSWORD'] = '*****'
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True
mail = Mail(app)

@app.route("/")
def index():
   msg = Message('Hello', sender = 'yourId@gmail.com', recipients = ['id1@gmail.com'])
   msg.body = "Hello Flask message sent from Flask-Mail"
   mail.send(msg)
   return "Sent"

if __name__ == '__main__':
   app.run(debug = True)
```

请注意，Gmail 服务中的内置安全功能可能会阻止此登录尝试。您可能必须降低安全级别。请登录您的 Gmail 帐户并访问[此](https://www.google.com/settings/security/lesssecureapps)链接以降低安全性。

![降低安全性](img/b99a28b1be488e8eb0cec57fd84b3a74.png)