# SAP Simple Finance - 显示财务表

* * *

您可以在 SAP Simple Finance 系统中访问一些财务表 FAGLFLEXT、GLTO、COSS、ACDOCA、BSEG 和 FAGLFLEXA。要显示财务表，请使用事务代码 - **SE16n**。

**步骤 1** - 登录 SAP 系统并在事务框中输入事务 SE16n → 按 ENTER 键。

![SE16n](img/c4b1abd7a7a4efd7776e3243a3dd0798.png)

**步骤 2** - 在下一个窗口中，在**“表”字段中输入****FAGLFLEXT**，然后按 ENTER 键确认您的输入。

**![FAGLFLEXT](img/4e1dc46ca2299baed0643b5da96b3c64.png)

**步骤 3** - 要查看表的输出，请导航到表显示 → 执行 → 在线。

![在线的](img/f11d699f4a5ce3da86b749fcdc093586.png)

![导航](img/2bcc5dc13af07c00492d3c2802622b71.png)

**步骤 4** - 经典的总账总计表现在是 HANA 生成的视图表。要查看，请输入表名称 BSIS 并按 ENTER 键。

![回车键](img/56a1ed140a8c836974bed7e784ff5235.png)

**步骤 5** - 输入表名称并导航到表显示 → 执行 → 在线。

![表格显示](img/4a47aed744a303c425a8acb7c5fd7e00.png)

**步骤 6** - 要查看索引表（现在是 HANA 生成的视图表），请输入表名称 COSS 并按 ENTER 键。

![科斯](img/9e942c1466d4d59a1cd737f7110b185e.png)

![按回车键](img/6a3deb2ce7a310646df1f19020a09ac0.png)

**步骤 7** - 要查看 CO 总计表（现在也是 HANA 生成的视图表），请输入表名称 ACDOCA 并按 ENTER 键。

![ACDOCA](img/651ed8306d118d34b7bdd200c0adc7cb.png)

![ACDOCA显示器](img/b7536ecf96a42421a1739948d4ec290c.png)

**步骤 8** - 要查看来自所有其他应用程序的大量字段，包括添加到编码块的自定义字段，请按 F7 按钮。

![海关领域](img/2a5099f5a1985d8e7dc3bc36a6de01d7.png)

您可以检查通用日记帐表中的大致行项目。这些大多是迁移到 Simple Finance 的直接结果。

![找到的条目](img/2883efdd5c3aa8e27bc3e7df5d3d6d03.png)

查看与 ACDOCA 相比条目少得多的 BSEG 表。这是预料之中的，因为表中未包含 CO 行项目、资产会计和分类帐信息等。

![BSEG](img/06aa9c0ca41b3694f5ae5abe672d53d0.png)

**步骤 9** - 要查看 faglflexa 表，请在表框中输入表名称 FLAGFLEXA，然后按 ENTER 键确认输入。这里需要注意的是，由于额外的特征（例如分类帐），您可以看到新的总帐行项目表，并且凭证拆分比 BSEG 有更多的条目。

![分类帐](img/31430a110a068283c218594e45ababff.png)

您还可以在后台提取表格，或在后台创建提取。

![创建摘录](img/d0fba3fa78fd2829a57a1cb2be0a8c25.png)**