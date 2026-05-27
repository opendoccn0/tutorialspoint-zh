# SpecFlow - 数据驱动测试与示例

我们可以借助关键字`Examples`来执行数据驱动测试。我们还将借助关键字`Scenario Outline`对多个值执行相同的场景。

要考虑的数据集应依次传递到示例部分下方，并用`|`分隔。因此，如果有三行，我们将从单个场景中执行三个测试用例。

`Scenario Outline`用于使用不同的数据集复制相同的场景。使用不同的值编写相同的测试既麻烦又耗时。例如，
![用户凭证](img/757c787669ba890deb744341e56b1e95.png)
我们可以将上述两个场景与`Scenario Outline`结合起来。
![用户凭证](img/db8ae5d0e5432123bd0e6e921b2d7a91.png)
因此，我们看到`Scenario Outline`应该附带关键字`Examples`。对于示例段下方出现的每一行，都会执行一次`Scenario Outline`。

此外，我们还看到给定步骤具有`<>`分隔符。它指向示例表的标题。在执行将步骤与步骤定义匹配的任务之前，SpecFlow应将值放入此表中。

要验证登录模块，我们需要执行以下步骤 -
* 用户输入用户名和密码。
* 验证用户应该能够登录。

我们将把上述步骤合并到功能文件中。

### 第 1 步：创建特征文件

如何创建功能文件的详细信息将在“功能文件”一章中详细讨论。
```
Feature: User credential
Scenario Outline: Login module
   Given user types <username> and <password>
   Then user should be able to login
   Examples:
   | username       | password |
   | tutorialspoint1| pwd      |
   | tutorialspoint2| pwd1     |
```

### 步骤 2：步骤定义文件

如何创建步骤定义文件的详细信息将在“步骤定义文件”一章中详细讨论。
```
using System;
using TechTalk.SpecFlow;
namespace SpecFlowProject1.Features{
   [Binding]
   public class UserCredentialSteps{
      //regular expression used to point to data
      [Given(@"user types (.*) and (.*)")]
      public void GivenUserTypesUserAndPwds(string username, string password){   
         Console.WriteLine(username);
         Console.WriteLine(password);
      }  
      [Then(@"user should be able to login")]
      public void ThenUserShouldBeAbleToLogin(){
         Console.WriteLine("User should be able to login");
      }
   }
}
```

### 第 3 步：执行和结果

选择用户凭据(2)，然后单击“运行视图中的所有测试”。
![执行结果](img/593070c0ea7a562d88dbc41a3b5a38af.png)

选择“登录模块”、“`tutorialspoint1`场景”，然后单击“为此结果打开附加输出”链接。
![处决场景](img/655156d4cb4c706f6fbbcd12f9aa446b.png)
![处决场景](img/6becb9ff0710deba652f7f308ee0d03f.png)
该场景使用`username -tutorialspoint1`和`password -pwd`执行，如示例（第一行）中指定。

选择“登录模块”、“`tutorialspoint2`场景”，然后单击“为此结果打开其他输出”链接。
![登录模块](img/7ee79cbc60a90d0f8b965b886a51c449.png)
![登录模块](img/ffc00afd8448d07be9620013495688d6.png)
测试使用`username -tutorialspoint2`和`password -pwd1`执行，如示例（第二行）中指定。