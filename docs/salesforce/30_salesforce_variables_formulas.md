# Salesforce - 变量和公式

* * *

可以使用变量和表达式将来自 Salesforce 对象的数据引入 Visualforce 页面。与其他普通编程语言一样，Visualforce 语言也有表达式、运算符和文字等。该语言的基本构建块是表达式。

Visualforce 表达式的语法如下。

```
{! expression }

```

## 例子

让我们使用全局变量**$user**。我们可以编写以下代码来获取用户名、名字和登录名。

![Visualforce 变量表达式](img/86b712a1530f06e901e2a6eacee35116.png)

在预览输出时，我们得到以下详细信息。

![Visualforce 变量表达式2](img/7500090cb8d14568a57283aacacc3b44.png)

同样，我们可以使用许多其他变量并使用公式操纵它们，如下面的代码所示。

![Visualforce 变量表达式3](img/505aad275152c78c7363161fbf07cb32.png)

在预览输出时，我们得到以下详细信息。

![Visualforce 变量表达式4](img/4347adaf7ce5589e85d546c640e175b9.png)