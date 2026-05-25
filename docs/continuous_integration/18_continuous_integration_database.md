# 持续集成-数据库

* * *

持续数据库集成是每当将更改应用于项目的版本控制存储库时重建数据库和测试数据的过程。

在数据库集成中，通常与数据库集成相关的所有工件 -

*   应驻留在版本控制系统中。
*   可以进行严格性测试并检查政策合规性。
*   可以使用您的构建脚本生成。

持续数据库集成可以涉及的活动可以是以下任何一项 -

**删除数据库**- 删除数据库并删除关联的数据，以便您可以创建同名的新数据库

**创建新数据库**- 使用数据定义语言（DDL）创建新数据库。

**插入初始数据**- 插入您的系统在交付时预计包含的任何初始数据（例如查找表）。

**迁移数据库和数据**- 定期迁移数据库模式和数据（如果您正在基于现有数据库创建系统）。

**修改列属性**- 根据需求和重构修改表列属性和约束。

**修改测试数据**- 根据多个环境的需要更改测试数据。

因此，在我们的连续数据库示例中，我们将执行以下步骤 -

*   我们将创建一个 MS SQL Server 数据库和相应的表。

*   我们将从 SQL Server Management Studio 创建一个脚本。该数据库脚本将用于在数据库中设置我们的表。

*   我们将在 ASP.Net 项目中编写代码来访问该数据库。

*   我们将在 TeamCity 的项目中创建一个步骤来运行此脚本。

*   我们将把脚本签入 Git。

在前面部分创建的 AWS 数据库中执行此操作的步骤。

**步骤 1** - 创建 MS SQL Server 数据库和相应的表。让我们打开 SQL Server Management Studio 并创建一个简单的数据库和表。右键单击数据库，然后单击**新建数据库**。

![新数据库](img/232b5631ef5ec6be5613178e98cd3e33.png)

**步骤 2** - 将其命名为**Demodb**并单击“确定”

![演示数据库](img/d028d85f995da66074cbf3017721a699.png)

**步骤 3** - 在新数据库中，右键单击并创建一个新表。

![表创建新表](img/9e40b0ffdf0a4804d4db0b2a079b6c7e.png)

**步骤 4** - 您可以将所需的列添加到表中。

![添加所需的列](img/d66c3a7ac20a6b30457885fd94b04bc3.png)

**步骤 5** - 保存表并将其命名为**Demotb**。

**步骤 6** - 现在右键单击表并选择菜单选项将**表脚本编写为 → 删除并创建到 → 文件**。

![菜单选项](img/bb5513d81b8f50dfab2efefda7c513e7.png)

**步骤 7** - 将文件保存到演示项目文件夹作为**Sample.sql**。

![另存为样本](img/5762beeb1888ebb2298e4aeefbef567b.png)

这就是数据库脚本的样子。它将首先删除现有表（如果存在），然后重新创建该表。

```
USE [Demodb]
GO

/****** Object: Table [dbo].[Demotb] Script Date: 3/22/2016 7:03:25 AM

******

DROP TABLE [dbo].[Demotb]
GO

/****** Object: Table [dbo].[Demotb] Script Date: 3/22/2016 7:03:25 AM

******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[Demotb](
   [TutorialName] [nvarchar](max) NULL,
   [TutorialID] [smallint] NULL
) ON [PRIMARY] TEXTIMAGE_ON [PRIMARY]

GO

```

**步骤 8** - 现在让我们快速更改**ASP.Net 代码**以引用新数据库。

**步骤 9** - 在**演示项目**的**Tutorial.cs**文件中，添加以下代码行。这些代码行将连接到您的数据库，获取服务器版本并将版本名称存储在 Name 变量中。我们可以通过**Response.write命令在****Demo.aspx.cs**文件中显示此 Name 变量。

 ******```
using System;
using System.Collections.Generic;
using System.Data.SqlClient;
using System.Linq;
using System.Web;

namespace Simple {
   public class Tutorial {
      public String Name;

      public Tutorial() {
         string connectionString = "Data Source = WIN-50GP30FGO75;
         Initial Catalog = Demodb;
         Integrated Security = true;";

         using (SqlConnection connection = new SqlConnection()) {
            connection.ConnectionString = connectionString;
            connection.Open();
            Name = connection.ServerVersion;
            connection.Close();
         }
      }
   }
}

```

**步骤 10** - 将以下代码添加到**Demo.aspx.cs**文件中，以确保它显示 SQL Server 版本。

```
using System;
using System.Collections.Generic;
using System.Data.SqlClient;
using System.Linq;
using System.Web;
using System.Web.UI;
using System.Web.UI.WebControls;

namespace Simple {
   public partial class Demo : System.Web.UI.Page {
      Tutorial tp = new Tutorial();

      protected void Page_Load(object sender, EventArgs e){
         Response.Write(tp.Name);
      }
   }
}

```

现在，如果我们运行代码，您将在浏览器中看到以下输出。

![输出](img/78793c70ee1d0653ff01459ff6c812d9.png)

**步骤 11** - 现在让我们在 TeamCity 中添加将调用数据库脚本的步骤。转到您的项目仪表板并单击**编辑配置设置**。

![单击编辑配置设置](img/771d0ec0825add8b45ec7cde0d15d895.png)

**步骤 12** - 转到构建步骤并单击**添加构建步骤**。

![添加构建步骤](img/7d75ccab944a973a3011ef7a311b515d.png)

选择以下选项（请注意，MS SQL Server 客户端应安装在 CI 服务器上）。

*   运行程序类型应该是命令行。

*   提供可选的步骤名称。

*   运行应该是带有参数的可执行文件。

*   命令可执行文件应为**C:\Program Files\Microsoft SQL Server\110\Tools\Binn\sqlcmd.exe**

*   命令参数应为**-S WIN-50GP30FGO75 -i Sample.sql**。其中 -S 给出 SQL Server 实例的名称。

**步骤 13** - 单击“保存”。

![建造顺序](img/c20c144484dab330ec449aa932eb8662.png)

现在需要保证的是构建顺序。您必须确保构建顺序如下。

**步骤 14** - 您可以通过选择重新排序构建步骤的选项来更改构建顺序。

*   数据库设置应该是第一位的——因此这将用于从新的状态重新创建数据库。

*   接下来是应用程序的构建。

*   最后是你的测试设置。

![测试设置](img/88efcfca285fd6dff161d66dbde272d3.png)

**步骤 15** - 现在运行**git add**和**git commit**命令，以便将**Sample.sql**文件签入 Git。这将自动触发构建。这个构建应该会通过。

![示例 SQL](img/e56d747f31e704092a09c68451f6966e.png)

您现在拥有一个完整的构建周期，并且在您的周期中还包含持续的数据库集成方面。在下一节中，我们将进一步讨论持续部署。

现在您已经使用本地 SQL Server 完成了此操作，我们可以对前面部分之一中创建的**AWS MS SQL Server 重复相同的步骤。**要连接到 Microsoft SQL Server，您需要通过以下约定进行连接。

**步骤 16** - 首先查看在 AWS 中分配给您的数据库实例的名称是什么。登录AWS后，进入数据库部分下的RDS部分。

![数据库部分下的 RDS 部分](img/12f87ccea2f2d6925a1c53e1d13671b2.png)

**步骤 17** - 在出现的下一个屏幕中单击数据库实例。

![下一个屏幕中的数据库实例](img/9c2f21a3d6d23eb54b5da2cf1a1f586e.png)

**步骤 18** - 单击您的数据库并记下端点。在以下屏幕截图中，它是**demodb.cypphcv1d87e.ap-southeast-1.rds.amazonaws.com:1433**

![端点](img/d80d1297da361d577d8a2f40ea746218.png)

**步骤 19 - 现在要从****SQL Server Management Studio**连接到数据库，您需要将连接指定为**demodb.cypphcv1d87e.ap-southeast-1.rds.amazonaws.com,1433**（请注意实例名称和端口号之间使用的逗号）。

![连接到服务器](img/b0c5e3e57dcc0f61e56215a6ba20d3a8.png)

下图显示数据库连接成功。

![连接成功](img/441e2d86e2b1dfa5b90eb04516581f3b.png)

然后您可以重复所有相同的步骤。**Sqlcmd 命令**如下-

![sqlcmd命令](img/117336e19b71c819c6b89683adeb609e.png)

可以在 TeamCity 的数据库构建步骤中替换相同的命令。当您执行**sqlcmd 命令**时，将在 AWS 中的 SQL Server 数据库中自动创建该表。

![数据库构建步骤](img/6d3af600498750615ed117f93d079ff5.png)******