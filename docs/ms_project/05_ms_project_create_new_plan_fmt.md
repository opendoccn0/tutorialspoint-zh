# MS 项目 - 创建新计划

使用 MS Project 时，您可以指定开始日期或结束日期。因为一旦您输入两者之一以及其他项目任务、约束和依赖关系，MS Project 将计算另一个日期。即使您知道项目的截止日期，使用开始日期始终是一个好习惯。

## 启动 MS 项目

*   `Windows 7` - 单击“开始”菜单，指向“所有程序”，单击“Microsoft Office”，然后单击`Project 2013`。
*   `Windows 8` - 在“开始”屏幕上，点击或单击`Project 2013`。
*   `Windows 10` - 单击开始菜单 → 所有应用程序 → Microsoft Office → `Project 2013`。

## 创建空白项目

`MS Project 2013` 将显示选项列表。在可用模板列表中，单击`“空白项目”`。

![空白项目](img/028c2f4788329950f9bb238adb4ab5e7.png)

项目将计划的开始日期设置为当前日期，`甘特图`视图的图表部分中的绿色细垂直线指示当前日期。

![当前日期](img/5b767586e36039f8b28bcab1b027a317.png)

## 项目信息

让我们更改项目开始日期并添加更多信息。

### 第 1 步：开始日期

单击“项目”选项卡→“属性组”→“项目信息”。

出现一个对话框。在开始日期框中，键入 `11/5/15`，或单击向下箭头以显示日历，选择 2015 年 11 月 5 日（或您选择的任何日期）。

单击“确定”接受开始日期。

### 第 2 步：设置日历

单击“项目”选项卡→“属性组”→“项目信息”。

单击当前日期下拉框中的箭头。将出现一个包含三个基准日历的列表。

*   `24 小时` - 没有非工作时间的日历。
*   `夜班` - 晚上 11 点至上午 8 点，夜班覆盖周一至周五的所有晚上，休息一小时。
*   `标准` - 正常工作时间，周一至周五上午 8 点至下午 5 点，休息一小时。

![标准日历](img/ab6d8824bd1d4d058b4d7d2cec63fdee.png)

选择`标准`日历作为您的项目日历。单击“取消”或“确定”关闭对话框。

现在让我们添加例外。

### 第 3 步：向日历添加例外

例外用于修改项目日历以设置非标准工作日或非工作日。您还可以为特定资源分配独特的工作时间。

以下是创建非工作日的示例，这可能是由于假日或办公室庆祝活动或标准办公室工作之外的活动。

```
Click Project tab → Properties Group → Change Working Time.
```

`更改工作时间`对话框将出现。在“例外”选项卡下，单击“名称”字段，输入事件“Office Anniversary”。在“开始”字段中输入 `11/22/15`，然后在“完成”字段中输入相同的日期。该日期现已安排为该项目的非工作日。您还可以验证对话框中日历中指示的更改颜色，如下所示。单击“确定”关闭。

![添加例外](img/27c34a4080732541199faf843f66b923.png)

### 步骤 4：设置资源日历

就像您可以更改`标准基准日历`一样，您可以更改每个资源的工作时间和非工作时间。您可以修改资源日历以适应弹性工作时间、休假时间、培训时间等。

另请记住，`资源日历`只能应用于工作资源，而不能应用于材料和成本资源。

默认情况下，当我们在计划中创建资源时，资源日历与`标准基准日历`匹配。您对项目日历所做的任何更改都会自动反映在资源日历中，除非您在资源日历中创建例外。在这种情况下，即使更新项目日历，资源日历中的例外也不会受到影响。

```
Click Project tab → Properties group → Click Change Working Time

Change Working Time dialog box appears.

Click the down arrow for the “For Calendar” drop-down box.

Select the resource for whom you want to create an exception. In example below I have chosen John.
```

在例外选项卡下，单击`名称`字段，输入事件“个人假期”。在`开始`字段中输入日期（例如 `9/15/2015`），然后在`完成`字段中输入相同的日期。

![起始字段](img/206a0796ebc6e42b1c267f11f48532b1.png)

![结束字段](img/30020d12bf7a000466d33ef979d2732a.png)

### 步骤 5：更改每个资源的工作时间

```
Click Project tab → Properties group → Click Change Working Time.

The Change Working Time dialog box appears.

Click the down arrow for the “For Calendar” dropdown box.

Select the resource for whom you want to change work schedule.
In the following screen you can see we have chosen John.

Click “Work Weeks” tab.

Double-click the [default] cell below the Name column heading.

Under “Selected Day(s)” choose any day you want to change the work schedule.
We have  chosen Tuesday and Wednesday.

Click Set day(s) to these specific working times. Change the time.
```

![工作时间](img/fb76241f09a7d5dcee286e6146b1bad7.png)

### 第 6 步：创建非工作日

```
Click Project tab → Properties group → Click Change Working Time.

The Change Working Time dialog box appears.

Click the down arrow for the “For Calendar” dropdown box.

Select the resource for whom you want to change work schedule. We have chosen John again.

Click “Work Weeks” tab.

Double-click the [default] cell below the Name column heading.

Under “Selected Day(s)” choose any day you want to change the work schedule.

Click any day (we have chosen Friday) and use the radio button “Set days to nonworking time”.

Click OK to close the Dialog box. You will now see all Fridays are greyed out in the calendar.
```

![创建非工作状态](img/3ad9715db2d66014b4da2ca2bc834f34.png)

## 更改文件属性

在 Microsoft Windows 操作系统中，右键单击文件并选择“属性”会弹出文件属性对话框，其中包含版本、安全性和其他文件详细信息。您还可以为 `.mpp` 项目文件记录一些顶级信息。这可以按如下方式完成 -

### 第 1 步：启动 MS 项目

*   `Windows 7` - 单击“开始”菜单，指向“所有程序”，单击“Microsoft Office”，然后单击`Project 2013`。
*   `Windows 8` - 在“开始”屏幕上，点击或单击`Project 2013`。
*   `Windows 10` - 单击开始菜单 → 所有应用程序 → Microsoft Office → `Project 2013`。

### 第 2 步：保存属性

单击“文件”选项卡。在“信息”选项卡下，转到“项目信息”。单击项目信息附近的箭头以单击高级属性。将打开一个对话框，您可以根据需要输入更改。单击“确定”，不要忘记单击“保存”进行保存。

![对话框](img/4722d0706d7dc6b8c5c5431b7cbaddfc.png)

## 构建任务列表

在开始之前，我们假设您已经有了工作分解结构 (`WBS`)。在 `WBS` 中，“工作”指的是“可交付成果”，而不是工作量。

`WBS` 将最低级别的可交付成果标识为工作包。这个工作包被分解为更小的任务/活动，这是完成工作包所需的努力。因此，任务是面向行动的，工作包是可交付成果或正在执行的一项或多项任务的结果。

在项目管理社区中，活动的构成和任务的构成存在很大的混淆。但对于 `MS Project` 来说，任务是产生特定项目可交付成果所需的努力和行动。`MS Project` 不使用术语“活动”。

## 输入任务

这很简单。在`甘特图`视图中，只需单击`“任务名称”`列正下方的单元格即可。输入任务名称。在下面的屏幕中，我们输入了 5 个不同的任务。

![输入任务](img/3f903448db9577646e13759a7a5222a7.png)

## 输入持续时间

任务的持续时间是完成任务所需的估计时间。作为项目经理，您可以使用专家判断、历史信息、类似估计或参数估计来估计任务持续时间。

您可以按照不同维度的时间单位（即分钟、小时、天、周和月）输入任务持续时间。为了简单起见，您可以使用缩写，如下表所示。

| 您要输入的值 | 缩写 | 外貌 |
| --- | --- | --- |
| 45分钟 | `45m` | 45分钟 |
| 2小时 | `2h` | 2小时 |
| 3天 | `3d` | 3天 |
| 6周 | `6w` | 6周 |
| 2个月 | `2mo` | 2个月 |

请记住，项目默认值取决于您的工作时间。所以1天不等于24小时，而是一天工作8小时。当然，您可以随时更改这些默认值。

| 输入的值 | 价值 | 项目默认值 |
| --- | --- | --- |
| 1分钟 | 60秒 | 60秒 |
| 1小时 | 60分钟 | 60分钟 |
| 1天 | 24小时 | 8小时（1个工作日） |
| 1周 | 7天 | 40小时（5个工作日） |
| 1个月 | 28至31天 | 160小时（20个工作日） |

## 更改默认时间维度

单击“项目”选项卡→“属性组”→单击“更改工作时间”→单击“选项”。

您可以将此应用到所有项目或您当前正在处理的特定项目。

![时间维度](img/3be23f18d66a654a0aff9c8778ba9213.png)

`MS Project` 拥有的巧妙技巧之一是，它考虑工作日意义上的任务持续时间。因此，如果您中间有一个非工作日，它会适应这种情况并确保需要 16 小时才能完成的任务在第 3 天结束。换句话说，如果您有一项任务需要 16 小时才能完成，从星期一上午 8:00 开始（如果这是您工作日开始的时间，并且 8 小时是一天的总工作时间），而星期二是假期，任务按逻辑将在周三晚上结束。

**提示** - 对于手动计划的任务，如果您不确定任务持续时间，您只需输入“与经理/工程师核实”等文本即可稍后返回。

## 输入任务持续时间

这在`甘特图`视图中很简单，单击`“持续时间”`列标题下方的单元格。输入持续时间。（下面截图中的任务1）

您还可以输入开始和结束日期，`MS Project` 将自行计算持续时间。（下面截图中的任务2）

当您当前没有持续时间指标时，您也可以输入文本。（下面截图中的任务3和任务4）

![甘特图视图](img/f54d47a0c418a306807739ed11122213.png)

**注意** - 在上面的屏幕截图中，任务 6 计划于周日（非工作日）开始，并于周三结束。因此，基本上，人们会认为周一、周二、周三这 3 天，计算出的持续时间就是 3 天。但 `MS Project 2013` 将其计算为 4 天。因此，在选择任务的开始日期时需要小心。因为对于任何连续操作，`MS Project 2013` 认为任务 6 将需要 4 天。下次您更改开始日期时，完成日期也会更改以反映这 4 天的持续时间。

## 经过的时间

经过的持续时间是发生某些不需要任何资源的事件时所经过的时间。任务的已用持续时间可用于任务全天候进行而没有任何停止的情况。正常工作日有 8 小时，一天的持续时间有 24 小时。该任务还在非工作时间（节假日）和工作日继续进行。

![经过的时间](img/0bfdc3a3fd43268204a992e703d37e04.png)

您可以通过在任何持续时间缩写前加上“e”来输入经过的持续时间。所以 `1ew` 是 7 天 24 小时。

例如，当您“等待油漆干燥”时。而这需要4天的时间才能实现。它不需要资源或工作努力，您所要做的就是等待它干燥。可以使用`4ed`作为持续时间，表示经过4天，无论是周末还是节假日，油漆都可以干燥。在此示例中，干燥过程在周末持续 24 小时。

![烘干](img/cf93d14dc9bfe815d6bf607a31160600.png)

## 创造里程碑

在项目管理中，里程碑是项目时间表中的特定点。它们被用作管理项目成功和利益相关者期望的主要进度点。它们主要用于审查、投入和预算。

从数学上讲，里程碑是零持续时间的任务。它们可以放在工作阶段有逻辑结论的地方，或者项目计划规定的最后期限。

您可以通过两种方式插入里程碑。

### 方法 1：插入里程碑

单击要插入里程碑的任务名称

```
Click Task tab → Insert group → Click Milestone.
```

`MS Project` 将新任务命名为`<新里程碑>`，持续时间为零。

```
Click on <New Milestone> to change its name.
```

您可以在右侧的`甘特图`视图中看到带有菱形符号的里程碑。

### 方法2：将任务转化为里程碑

```
Click on any particular task or type in a new task under the Task Name Heading.

Under Duration heading type in “0 days “.
```

`MS Project` 将其转换为里程碑。

### 方法 3：将任务转化为里程碑

在方法 2 中，任务被转换为零持续时间的里程碑。但我们也可以将非零持续时间的任务转换为里程碑。这很少使用并且会引起混乱。

```
Double-click a particular Task name.

Task Information dialog box opens.

Click Advanced tab → select option “Mark Task as Milestone”.
```

![转换后的里程碑](img/e5e1e19e34773c41bcd12651fdb5fdec.png)

### 使项目摘要任务可见

项目摘要任务总结了您的整个项目。

```
In Gantt Chart View → Format Tab → Show/Hide → click to check Project Summary Task on.
```

## 创建摘要任务

项目进度表中可能有大量任务，因此最好将一堆相关任务汇总到`摘要任务`中，以帮助您更好地组织计划。它可以帮助您将计划分为几个阶段。

在 `MS Project 2013` 中，任何更高级别的任务下都可以有多个子任务。这些更高级别的任务称为摘要任务。在更高的层次上，它们被称为`“阶段”`。计划大纲结构的最高级别称为`项目摘要任务`，它包含整个项目进度表。

请记住，由于摘要任务不是单独的任务实体，而是包含多个子任务的项目阶段，因此摘要任务的持续时间是从第一个子任务开始到最后一个子任务完成。这将由 `MS Project` 自动计算。

当然，您也可以输入摘要任务的手动持续时间，该持续时间可能与自动计算的持续时间不同。`MS Project` 将跟踪两者，但这可能会导致严重的混乱。

在大多数情况下，您应该确保您将用作摘要任务的任何任务都没有手动输入的持续时间。

让我们使用下面的屏幕截图作为示例。如果您想将任务 4 和任务 5 分组为摘要任务 1。您可以通过两种方式执行此操作。

![摘要任务](img/c9c2a63c11af6439ac12613cd579fecb.png)

### 方法一

选择任务 4 和任务 5 的名称。

```
Click Task Tab → group Insert → Click Summary
```

`MS Project` 创建一个`<新摘要任务>`。

```
Rename it to Summary Task 1.
```

### 方法2

您可以单击任务 4 行。

```
Select “Insert Task”. A <New Task> is created.
```

您可以重命名该任务。此处将其重命名为摘要任务 1。不要输入此任务的任何持续时间。

```
Now select Task 4 and Task 5.

Click Task tab → Schedule group → Click Indent Task
```

## 链接任务

一旦您准备好完成项目目标的任务列表，您需要将它们与称为依赖关系的任务关系链接起来。例如，任务 1 完成后即可开始任务 2。这些依赖关系称为链接。`项目管理知识体系指南（PMBOK 指南）`没有定义术语依赖性，而是将其称为逻辑关系，而逻辑关系又被定义为两个活动之间或活动与里程碑之间的依赖性。

在 `MS Project` 中，第一个任务称为`前置`任务，因为它先于依赖它的任务。后续任务称为`后继`任务，因为它成功，或者跟随它所依赖的任务。任何任务都可以是一个或多个后续任务的前置任务。同样，任何任务都可以是一个或多个前置任务的后继任务。

任务依赖关系只有四种类型，这里我们举例说明。

*   `完成到开始`(FS) - 在开始建造二楼之前完成一楼。最常被使用。
*   `完成到完成`(FF) - 烹制晚餐的所有菜肴以按时完成。
*   `开始到开始`（SS）- 在进行调查时，我们会寻求调查答复，但也会开始将答复制成表格。在开始制表之前，不必完成收集调查回复。
*   `从开始到结束`(SF) - 考试准备将在考试开始时结束。最少使用。

在 `MS Project` 中，您可以识别任务链接 -

*   `甘特图`- 在甘特图和`网络图`视图中，任务关系显示为连接任务的链接。
*   `表格`- 在表格中，前置任务的任务 ID 号显示在后续任务的前置字段中。

### 方法一

选择要链接的两个任务。以下面的屏幕截图为例，我们选择了名称“任务 1”和“任务 2”。

```
Click Task tab → Schedule group → Link the Selected Tasks.
```

任务 1 和任务 2 通过“完成-开始”关系链接。

`注意`- 任务 2 的开始日期为任务 1 完成日期的下一个工作日。

![任务2](img/374446855d879e05c6a5f69cfa2e5c23.png)

### 方法2

```
Double click a successor task you would like to link.
```

这里我点击了任务4

任务信息对话框打开

```
Click Predecessors tab

In the Table, click the empty cell below Task Name column.
```

将出现一个下拉框，其中包含项目中定义的所有任务。

```
Choose the predecessor task. Click OK.
```

这里我选择了任务3。

![任务3](img/32c7180b082ddc1851a4aae9fb8bbd3f.png)

### 方法三

在此方法中，您将选择一组任务，并将它们全部与完成到开始关系链接起来。

```
Select multiple tasks with the help of the mouse → Task tab → Schedule group → Link the Selected Tasks.
```

所有任务都相互关联。要选择不相邻的任务，请按住 `Ctrl` 键并分别选择每个任务。

## 尊重链接

如果您处于手动计划模式，则前置任务的持续时间的任何更改都不会反映在任务 4 的开始日期上。例如，任务 4 于 2015 年 9 月 3 日开始，即任务 3 的完成日期的第二天。

![尊重链接](img/b53109fc35254596f479da9ed8f4c6c9.png)

现在，当我们将任务 3 的持续时间从 5 天更改为 7 天时，手动计划中的任务 4 的开始日期不会自动更新。

![手动调度](img/c8016c1c3f1b95c727fb58c9f271f1f9.png)

您可以通过执行以下操作强制 `MS Project` 尊重链接（依赖性） -

*   选择任务 4。
*   单击任务选项卡 → 计划组 → 尊重链接。

![关联](img/b803314861c0df004dda00fcbcfb4d65.png)

## 切换任务 – 手动到自动

默认情况下，`MS Project` 将新任务设置为手动计划。调度通过两种方式控制。

`手动调度`- 这样做是为了快速捕获一些细节，而不实际调度任务。如果您还不知道某些任务的持续时间、开始日期和完成日期，您可以省略这些详细信息。

`自动调度`- 这使用 `MS Project` 中的调度引擎。它自动计算任务持续时间、开始日期和完成日期等值。它考虑了所有约束、链接和日历。

例如，在卢塞恩出版公司，新书发布计划已经过执行工作的资源和其他项目利益相关者的审查。尽管您预计随着您对新书发布的了解更多，计划会有所改变，但您现在对总体计划有足够的信心，可以从手动任务调度切换到自动任务调度。

## 将任务转换为自动计划

我们有三种不同的方法将任务转换为自动计划。

### 方法一

如果要更改特定任务的模式，请选择以下示例中的任务 5。单击同一行中的`任务模式单元格`。然后，单击向下箭头打开下拉框，您可以选择“自动计划”。

![任务模式](img/662c47830564c8346fdd72b347519528.png)

### 方法2

单击任务 → 任务组 → 自动计划。

![自动安排](img/c71254727a25f7b8be62d2b55e285a2f.png)

### 方法三

完全切换到自动计划模式 -

单击“新任务”状态栏（位于左下角），然后选择“自动计划模式”，可切换计划的计划模式。

![自动安排模式](img/d14f28bd2324d1453c6585c06078cc2e.png)

您还可以更改 `Project` 应用于所有新计划的默认计划模式。

转到“文件”选项卡并单击“选项”。然后单击“计划”选项卡，并在该项目的计划选项下从下拉框中选择“所有新项目”。在创建的新任务下，从下拉框中选择“自动计划”。

![调度方式](img/32dd12b0160b8647259dec2020c8979b.png)