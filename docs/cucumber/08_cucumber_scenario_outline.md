# Cucumber - 场景大纲

* * *

**场景大纲**基本上用表中的值替换变量/关键字。表中的每一行都被视为一个场景。

让我们继续使用 Facebook 登录功能的相同示例。到目前为止，我们一直在执行一种场景：提供正确的用户名后，登录成功。现在，假设我们要检查所有三种可能的输入类型（用户名、电子邮件地址或电话号码）登录是否成功。为了实现这一点，我们需要编写三个不同的场景，其中每个场景都会随着输入类型、登录成功而变化。在这种情况下，场景将如下所示。

**设想：**

给定用户导航至 Facebook

当我输入正确的用户名和密码时

然后登录应该成功

**设想：**

给定用户导航至 Facebook

当我输入正确的电子邮件地址和密码时

然后登录应该成功

**设想：**

给定用户导航至 Facebook

当我输入正确的电话号码和密码时

然后登录应该成功

这里，如果我们仔细观察，对于上述三种情况：语句是相同的，只是输入参数（用户名/电子邮件地址/电话号码）发生了变化。这就是场景大纲的重要性所在。

当我们使用场景大纲定义任何场景时，我们可以指定一个测试场景，并在其底部提供许多输入。该场景将执行与提供的输入数量一样多的次数。

## 例子

让我们创建一个场景大纲的示例 -

**步骤 1** - 创建一个名为**ScenarioOutlineTest的 Maven 测试项目**

*   转到文件 → 新建 → 其他 → Maven → Maven 项目 → 下一步。

*   提供组 ID（组 ID 将在所有项目中唯一标识您的项目）。

*   提供artifact Id（artifact Id是没有版本的jar的名称。您可以选择任何小写的名称）。

*   单击“完成”。

*   打开**pom.xml** -

    *   转到 Eclipse 左侧的包资源管理器。

    *   展开项目 CucumberTest。

    *   找到 pom.xml 文件。

    *   右键单击并选择选项“使用“文本编辑器”打开”。

*   添加 Selenium 的依赖项 - 这将指示 Maven，哪些 Selenium jar 文件将从中央存储库下载到本地存储库。

    *   在编辑模式下打开pom.xml，在项目标签内创建依赖项标签（<dependency></dependency>）。

    *   在依赖项标记内，创建依赖项标记 (<dependency></dependency>)。

    *   在依赖项标记中提供以下信息。

```
<dependency> 
   <groupId>org.seleniumhq.selenium</groupId> 
   <artifactId>selenium-java</artifactId> 
   <version>2.47.1</version> 
</dependency>

```

*   添加Cucumber-Java的依赖：这将指示Maven，哪些Cucumber文件将从中央存储库下载到本地存储库。

    *   再创建一个依赖标记。

    *   在依赖项标记中提供以下信息。

```
<dependency> 
   <groupId>info.cukes</groupId> 
   <artifactId>cucumber-java</artifactId> 
   <version>1.0.2</version> 
   <scope>test</scope> 
</dependency>

```

*   添加Cucumber-JUnit的依赖：这将指示Maven，哪些Cucumber JUnit文件将从中央存储库下载到本地存储库。

    *   再创建一个依赖标记。

    *   在依赖项标记中提供以下信息。

```
<dependency> 
   <groupId>info.cukes</groupId> 
   <artifactId>cucumber-junit</artifactId> 
   <version>1.0.2</version> 
   <scope>test</scope> 
</dependency>

```

*   添加 JUnit 的依赖项 - 这将指示 Maven，哪些 JUnit 文件将从中央存储库下载到本地存储库。

    *   再创建一个依赖标记。

    *   在依赖项标记中提供以下信息。

```
<dependency> 
   <groupId>junit</groupId> 
   <artifactId>junit</artifactId> 
   <version>4.10</version> 
   <scope>test</scope> 
</dependency>

```

*   验证二进制文件。

    *   pom.xml编辑成功后，保存。

    *   转到项目 → 清理 - 这将需要几分钟的时间。

**步骤 2 - 在****src/test/java**下创建一个名为“outline”的包

**![Java包](img/ff113bef1e9c7e678652c327a64287d9.png)

**步骤 3 - 创建一个名为****“outline.feature”**的特征文件

 ***   选择并右键单击包轮廓。

*   单击“新建”文件。

*   给出文件名，例如**“outline.feature”**

    *   在文件中写入以下文本并保存。

        **特征**- 场景概要

        **场景大纲**- 社交网站的登录功能。

        给定用户导航至 Facebook

        当我输入用户名“<用户名>”和密码“<密码>”时

        那么登录应该不成功

**示例**-

```
| username  | password  | 
| username1 | password1 | 
| username2 | password2 |

```

**注意**- 这里，示例注释描述了场景执行时要提供的输入范围。将为提供的每个输入执行测试场景。因此，在给定的示例中，测试场景将执行三次。

**步骤 4** - 创建步骤定义文件。

*   选择并右键单击包轮廓。

*   单击“新建”文件。

*   将文件名指定为**stepdefinition.java**

*   在文件中写入以下文本并保存。

```
package Outline;

import org.openqa.selenium.By; 
import org.openqa.selenium.WebDriver; 
import org.openqa.selenium.firefox.FirefoxDriver; 

import cucumber.annotation.en.Given; 
import cucumber.annotation.en.Then; 
import cucumber.annotation.en.When; 

public class stepdefinition { 
   WebDriver driver = null; 

   @Given("^user navigates to facebook$") 
   public void goToFacebook() { 
      driver = new FirefoxDriver(); 
      driver.navigate().to("https://www.facebook.com/"); 
   } 

   @When("^I enter Username as \"([^\"]*)\" and Password as \"([^\"]*)\"$") 
   public void I_enter_Username_as_and_Password_as(String arg1, String arg2) {
      driver.findElement(By.id("email")).sendKeys(arg1);
      driver.findElement(By.id("pass")).sendKeys(arg2);
      driver.findElement(By.id("u_0_v")).click(); 
   } 

   @Then("^login should be unsuccessful$") 
   public void validateRelogin() { 
      if(driver.getCurrentUrl().equalsIgnoreCase(
      "https://www.facebook.com/login.php?login_attempt=1&lwv=110")){
         System.out.println("Test Pass"); 
      } else { 
         System.out.println("Test Failed"); 
      } 
      driver.close(); 
   }    
}

```

**注意**- 在上面的代码中，我们必须定义一个具有两个输入参数的函数：一个用户名，另一个用于密码。因此，对于示例标签中提供的每组输入，将执行 GIVEN、WHEN 和 THEN 组。

**步骤 5** - 创建一个运行器类文件。

*   选择并右键单击包轮廓。

*   单击“新建”文件。

*   给出文件名，例如**runTest.java**

*   在文件中写入以下文本并保存。

```
package Outline; 

import org.junit.runner.RunWith; 
import cucumber.junit.Cucumber; 

@RunWith(Cucumber.class) 
@Cucumber.Options(format = {"pretty", "html:target/cucumber"})

public class runTest { }

```

*   使用选项运行测试 -

    *   从包资源管理器中选择**runTest.java**文件。

    *   **右键单击并选择“运行方式”**选项。

    *   选择 JUnit 测试。

当你运行这个类文件时，你会观察到以下情况

*   Facebook 在新的 Firefox Web 浏览器实例中打开。

*   用户名 1 和密码 1 将作为用户名和密码字段的输入传递。

*   将单击登录。

*   浏览器上将显示有关登录失败的消息。

*   在控制台中，您将看到打印的“Test Pass”。

*   对于用户名2和密码2，将重新执行步骤结果1至5。

简而言之，当场景没有变化而只是数据值发生变化时，建议使用场景大纲数据表。****