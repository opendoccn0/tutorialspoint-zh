# Behave - 钩子

* * *

Behave设置和拆卸功能在名为environment.py 的文件中实现，该文件位于包含steps 文件夹的同一目录中。设置功能包括——浏览器打开、数据库连接、配置等。

拆卸功能包括关闭浏览器、终止数据库连接、撤销更改等。

**environment.py**文件包含以下函数 -

*   before_feature(context, feature) - 优先执行每个功能。

*   before_scenario(context, scene) - 在每个场景之前执行。

*   before_step(context, step) - 在每个步骤之前执行。

*   before_tag(context, tag) - 在每个标签之前执行。

*   before_all(context) - 执行之前的所有内容。

*   after_feature(context, feature) - 执行发布每个功能。

*   after_scenario(context, scene) - 在每个场景后执行。

*   after_step(context, step) - 执行每一步后。

*   after_tag(context, tag) - 执行每个标签的发布。

*   after_all(context) - 执行发布所有内容。

上述函数在Behave中用作钩子。项目结构应如下 -

![项目结构](img/844dce6f09098d93cdc00e30f932ea1c.png)

**带挂钩的功能文件（Payment.feature）**

带有 Payment.feature 挂钩的功能文件如下 -

```
Feature − Payment Process
Scenario − Verify transactions
         Given user makes a payment of 100 INR And user makes a payment of 10 Dollar

```

**带挂钩的功能文件（Payment1.feature）**

下面给出的是带有 Payment1.feature 挂钩的功能文件 -

```
Feature − Administration Process
Scenario − Verify admin transactions
         Given user is on admin screen

```

**对应步骤实施文件**

步骤实现文件如下 -

```
from behave import *
from parse_type import TypeBuilder
parse_amt = TypeBuilder.make_choice(["100", "10"])
register_type(Amt=parse_amt)
parse_curr = TypeBuilder.make_choice(["INR", "Dollar"])
register_type(Curn=parse_curr)
@given("user makes a payment of {n:Amt} {t:Curn}")
def step_payment(context, n, t):
   pass
@given('user is on admin screen')
def step_admin(context):
   pass

```

**步骤 4 - 在environment.py 文件中挂钩**

**environment.py**文件中的hook如下：

```
# before all
def before_all(context):
   print('Before all executed')
# before every scenario
def before_scenario(scenario, context):
   print('Before scenario executed')
# after every feature
def after_feature(scenario, context):
   print('After feature executed')
# after all
def after_all(context):
   print('After all executed')

```

**输出**

运行功能文件后获得的输出如下 -

![挂钩](img/580ce226e6b64783edbc141bac3ccb15.png)