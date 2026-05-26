# Grav - 表格

您可以使用此[链接中提供的](https://getgrav.org/downloads/plugins)`表单`插件创建表单。搜索表单插件并将其安装在您的 Grav 文件夹中。

您还可以使用命令`$ bin/gpm install Form`安装此插件。导航到 Grav 的根文件夹并键入此命令。它将自动下载表单插件并安装必要的依赖项。

## 创建一个简单的表单

您可以创建一个简单的表单，可以在页面 YAML frontmatter 中定义该表单。以下是表格的示例 -

```
title: Contact Form

form:
   name: contact

   fields:
      - name: name
         label: Name
         placeholder: Enter your name
         autofocus: on
         autocomplete: on
         type: text
         validate:
            required: true

      - name: email
         label: Email
         placeholder: Enter your email address
         type: email
         validate:
            required: true

      - name: message
         label: Message
         placeholder: Enter your message
         type: textarea
         validate:
            required: true

      - name: g-recaptcha-response
         label: Captcha
         type: captcha
         recatpcha_site_key: 6LelOg4TAAAAALAt1CjjjVMxFLKY8rrnednYVbr8
         recaptcha_not_validated: 'Captcha not valid!'
         validate:
            required: true

   buttons:
      - type: submit
         value: Submit
      - type: reset
         value: Reset

   process:
      - email:
         subject: "[Site Contact Form] {{ form.value.name|e }}"
         body: "{% include 'forms/data.html.twig' %}"
      - save:
         fileprefix: contact-
         dateformat: Ymd-His-u
         extension: txt
         body: "{% include 'forms/data.txt.twig' %}"
      - message: Thank you for getting in touch!
      - display: thankyou
```

上面的代码显示了带有姓名、电子邮件、消息和验证码字段的简单表单页面。当您填写表单后提交信息时，表单将通过向 YAML frontmatter 添加`process`字段进行处理，如代码所示。

`process`字段使用以下信息 -

*   电子邮件选项使用两个字段，例如`from`字段指定电子邮件的发件人，`to`字段指定邮件的收件人。
*   主题使用`[反馈][输入的邮件]`选项，将电子邮件发送到输入的电子邮件。
*   电子邮件的正文在主题文件夹中的`forms/data.html.twig`文件中指定。
*   表单输入数据存储在`user/data`文件夹下。该模板在主题文件夹中的`forms/data.txt.twig`文件中定义。
*   在`thankyou/`子文件夹下创建一个子页面，当用户提交表单时，该子页面将被重定向到该页面。

您可以在表单插件中使用一些字段，如下表所示 -

| 编号 | 字段和描述 |
| :--- | :--- |
| 1 | `captcha` 它是一个反垃圾邮件字段，用于计算以确定用户是否是人类。 |
| 2 | `checkbox` 它显示一个简单的复选框。 |
| 3 | `checkboxes` 它显示多个复选框。 |
| 4 | `date` 和 `datetime` 这两个字段分别用于显示日期和日期与时间。 |
| 5 | `email` 这是一个带有验证功能的电子邮件字段。 |
| 6 | `hidden` 它指定隐藏字段。 |
| 7 | `password` 它指定密码字段。 |
| 8 | `radio` 它显示简单的单选按钮。 |
| 9 | `select` 它提供选择字段。 |
| 10 | `section` 它允许向表单添加标题、文本或水平线。 |
| 11 | `text` 它显示简单的文本字段。 |
| 12 | `textarea` 它显示简单的文本区域字段。 |
| 13 | `display` 它显示文本或指令字段，而不是输入字段。 |

## 字段参数

每个字段都接受以下参数，这些参数可用于自定义表单中的外观。

| 编号 | 参数及说明 |
| :--- | :--- |
| 1 | `label` 它定义了标签字段。 |
| 2 | `validate.required` 它使元素成为必需的。 |
| 3 | `validate.pattern` 它指定验证模式。 |
| 4 | `validate.message` 当验证失败时它会显示消息。 |
| 5 | `type` 它定义了字段类型。 |
| 6 | `default` 它定义默认字段类型。 |
| 7 | `size` 它显示字段大小，例如大、x-小、中、长、小。 |
| 8 | `name` 它定义字段名称。 |
| 9 | `classes` 它使用带有 css 类的字符串。 |
| 10 | `id` 它定义了字段 ID。 |
| 11 | `style` 它指定字段的样式。 |
| 12 | `title` 它定义了字段的标题。 |
| 13 | `disabled` 它确定该字段是否处于禁用状态。 |
| 14 | `placeholder` 它是在用户输入值之前显示在输入字段中的简短提示。 |
| 15 | `autofocus` 它指定输入元素在页面加载时应自动获得焦点。 |
| 16 | `novalidate` 它指定表单数据在提交时不应进行验证。 |
| 17 | `readonly` 它将字段确定为只读状态。 |
| 18 | `autocomplete` 当用户开始在字段中键入时，它会在字段中显示选项，并根据先前键入的值显示值。 |

一些字段包含特定参数，例如 -

| 编号 | 参数及说明 |
| :--- | :--- |
| 1 | `date` 和 `datetime` 这些字段使用 `validate.min` 和 `validate.max` 来设置最小值和最大值。 |
| 2 | `section` 它使用 `underline` 添加 `<hr>` 标签，使用 `text` 添加文本值并使用 `heading` 作为 `<h3>` 标签。 |
| 3 | `select` 它使用 `multiple` 参数来添加多个值。 |
| 4 | `select` 和 `checkboxes` 它使用 `options` 字段来设置可用选项。 |
| 5 | `display` 它使用 `content` 参数来显示内容。它将 `markdown` 设置为 true 以显示内容。 |
| 6 | `captcha` 它使用 `recatpcha_site_key` 和 `recaptcha_not_validated` 参数。 |

## 关于验证码的注意事项

我们在名为`g-recaptcha-response`的字段下有有关验证码信息的代码，如下所示 -

```
- name: g-recaptcha-response
   label: Captcha
   type: captcha
   recatpcha_site_key: 6LelOg4TAAAAALAt1CjjjVMxFLKY8rrnednYVbr8
   recaptcha_not_validated: 'Captcha not valid!'
   validate:
		required: true
```

reCaptcha 用于保护您的网站免受垃圾邮件和滥用。它使用`recatpcha_site_key`选项并在您的站点上显示小部件。要使用 reCaptcha，只需参考[reCaptcha 文档](https://developers.google.com/recaptcha/docs/start)。如果 reCaptcha 不正确，它将使用`recaptcha_not_validated`选项显示消息。

## 表单操作

### 电子邮件

您可以在`process`字段下发送包含特定选项的电子邮件，如下所示 -

```
- email:
	from: "{{ config.plugins.email.from }}"
	to: "{{ config.plugins.email.to }}"
	subject: "Contact by {{ form.value.name|e }}"
	body: "{% include 'forms/data.html.twig' %}"
```

它使用电子邮件选项，其中包括两个字段；通过使用电子邮件插件配置，`from`字段指定电子邮件地址的发件人，`to`字段指定电子邮件地址的收件人。电子邮件字段还使用`subject`选项，其中电子邮件将发送到主题为[联系人][输入的姓名]输入的电子邮件，并且电子邮件正文在主题的`forms/data.html.twig`文件中定义。

### 重定向到其他页面

您可以使用`process`字段下定义的`message`和`display`选项重定向到另一个页面。

```
process:
   - message: Thank you for getting in touch!
   - display: thankyou
```

`message`选项设置当用户单击提交按钮时应显示的消息。当用户提交表单时，它应该被重定向到另一个页面。在存储`form.md`文件的`thankyou`子文件夹下创建一个子页面。提交表单后，页面将被重定向并显示上述消息。

名为`thankyou/formdata.md`的子页面将包含以下内容。

```
title: Email sent
cache_enable: false
process:
   twig: true

## Your email has been sent!
```

当您提交表单时，插件将向用户发送一封电子邮件，并将数据保存在`data/folder`下。

### 保存

它用于将数据保存到保存在`user/data`文件夹下的文件中。

例如 -

```
process:
   - save:
      fileprefix: contact-
      dateformat: Ymd-His-u
      extension: txt
      body: "{% include 'forms/data.txt.twig' %}"
```

数据将以文本格式存储，扩展名为`txt`。正文取自主题的`templates/forms/data.html.twig`文件。

以下屏幕显示了一个简单的表格 -

![重力形式](img/6855e25876cd7ca1fe5ccc394e7e5e22.png)