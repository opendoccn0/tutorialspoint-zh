# SpecFlow - 带有 `CreateInstance` 的表

* * *

`CreateInstance<T>` 是 `Table` 方法的扩展。它将表中的数据转换为对象。在垂直对齐中对数据进行参数化是流行的技术之一。

SpecFlow `Assist Helpers` 包用于处理表。另外，我们必须将命名空间 `TechTalk.SpecFlow.Assist` 添加到我们的代码中。

特征文件中的表头**可以**是任何名称，例如：KEY、VALUE。但是，第一列应指向属性的名称，第二列应指向其相应的值。

## 第 1 步：创建特征文件

如何创建功能文件的详细信息将在“功能文件”一章中详细讨论。

```gherkin
Feature: User credential

Scenario: Login module
   When User types details
   | KEY      | VALUE          |
   | username | tutorialspoint |
   | password | pwd1           |
Then user should be able to login
```

## 步骤 2：创建 C# 文件来访问字符串对象

我们将在项目中创建一个新文件夹，并在其中包含一个 C# 文件。右键单击 `SpecFlow 项目`，然后单击 `添加`。

**选择“新建文件夹”选项**。

![字符串对象](img/cff2573ada133b2da178056712484b13.png)

将文件夹命名为 `Utils`。

右键单击创建的新文件夹，然后选择“**添加**”选项。单击 `类`。

![新建文件夹](img/dd3dd63cda2faf297517dd9ee3883881.png)

在搜索框中键入 `C# Class` 并搜索。从搜索结果中选择选项“`类`”，然后单击“**添加**”继续。

![新文件夹](img/6044d23a45ba345e6779700dcc5a73c8.png)

## 项目文件夹结构

![文件夹结构](img/9225bda7c9fb8d4d00e3f27fdcdaa9ba.png)

## C# 类实现

```csharp
using System;
using System.Collections.Generic;
using System.Text;
namespace SpecFlowProject1.Utils {
   class Class1 {
      public class Input {
         //Declaring string objects
         public string Input1 { get; set; }
         public string Input2 { get; set; }
      }
   }
}
```

## 步骤 3：创建步骤定义文件

如何创建步骤定义文件的详细信息将在“步骤定义文件”一章中详细讨论。

```csharp
using System;
using TechTalk.SpecFlow;
using TechTalk.SpecFlow.Assist;
namespace SpecFlowProject1.Features {
   [Binding]
   public class UserCredentialSteps {
      [When(@"User types details")]
      public void WhenUserTypesDetails(Table t) {
         //access data with CreateInstance method using C# class method
         var i = t.CreateInstance<Utils.Class1.Input>();
         Console.WriteLine(i.Input1);
         Console.WriteLine(i.Input2);
      }
      [Then(@"user should be able to login")]
      public void ThenUserShouldBeAbleToLogin() {
         Console.WriteLine("User should be able to login");
      }
   }
}
```

## 第 4 步：执行和结果

选择“`用户凭证(1)`”功能，然后单击“**运行视图中的所有测试**”。

![定义文件](img/720034ee80861f07a5813a98cd9939a7.png)

选择“`登录模块方案`”，然后单击“为此结果打开附加输出”链接。

![定义文件](img/52bd87e77788272e118ccff5735b64fd.png)

![定义文件](img/87d5438b0f8a81b43b08e7aaeccc061b.png)

使用 `CreateInstance` 方法在 `When` 步骤中使用从功能文件中的表传递的数据来执行该场景。