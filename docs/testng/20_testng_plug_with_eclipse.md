# TestNG - 使用 Eclipse 进行插件

* * *

要使用 Eclipse 设置 TestNG，请按照以下步骤操作 -

## 第 1 步：下载 TestNG 存档

[从http://www.testng.org](http://www.testng.org)下载最新版本的 TestNG jar 文件

| 操作系统 | 档案名称 |
| Windows | testng-7.4.jar |
| Linux | testng-7.4.jar |
| 苹果 | testng-7.4.jar |

我们假设您已将上述 JAR 文件复制到*/work/testng*文件夹中。

## 第二步：设置Eclipse环境

*   *打开 eclipse → 右键单击​​项目，然后转到属性 → 构建路径 → 配置构建路径，然后使用“添加外部 Jar”*按钮将 testng-7.4.jar 添加到库中。

![在库中添加 testng-7.4.jar。](img/010979d4c29bb027018e44e53c88f39d.png)

*   我们假设你的Eclipse已经内置了TestNG插件；如果不可用，请使用更新站点获取最新版本。

    *   在 Eclipse IDE 中，选择*Help / Eclipse Marketplace*。

    *   *搜索测试。您将在列表中看到 TestNG。点击安装，如下图：*

        ![日食市场](img/b133adf664c6b49a36eddbf47b542da5.png)

现在，您的 Eclipse 已准备好开发 TestNG 测试用例。

## 步骤 3：在 Eclipse 中验证 TestNG 安装

*   在 Eclipse 中的任意位置创建一个项目 TestNGProject。

*   创建一个类MessageUtil在项目中进行测试。

```
/*
* This class prints the given message on console.
*/

public class MessageUtil {

   private String message;

   //Constructor
   //@param message to be printed
   public MessageUtil(String message) {
      this.message = message;
   }

   // prints the message
   public String printMessage() {
      System.out.println(message);
      return message;
   }
}

```

*   在项目中创建一个测试类TestNGExample。

```
import org.testng.Assert;
import org.testng.annotations.Test;

public class TestNGExample {
   String message = "Hello World";
   MessageUtil messageUtil = new MessageUtil(message);

   @Test
   public void testPrintMessage() {
      Assert.assertEquals(message,messageUtil.printMessage());
   }
}

```

项目结构应如下 -

![项目结构](img/ebc385021985002ca13d092d87820e6f.png)

最后，右键单击程序并以 TestNG 身份运行来验证程序的输出。

验证结果。

![TestNG 结果成功。](img/b9b59b173ae950e04b89929fccfcaf52.png)