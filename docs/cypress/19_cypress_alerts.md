# Cypress - 警报

默认情况下，Cypress 可以使用警报。弹出窗口可以是警报或确认弹出窗口。Cypress 的设计方式是始终单击弹出窗口上的“确定”按钮。此外，Cypress 能够触发浏览器事件。

警报由**window:alert 事件**触发。默认情况下，这是由Cypress处理的，并且单击警报上的“确定”按钮，但在执行期间不可见。

但是，执行日志将显示警报的存在。

### 实施警报

Cypress中警报的实现如下 -

```
describe('Tutorialspoint Test', function () {
   // test case
   it('Scenario 1', function (){
      // launch url
      cy.visit("https://register.rediff.com/register/register.php");
      // click submit
      cy.get('input[type="submit"]').click();
   });
});

```

**执行结果**

输出如下 -

![Cypress执行日志](img/6a6c29b4d6d29108e6def93033e76894.png)

警报消息显示在Cypress执行日志上。

Cypress 能够通过使用 on 方法来触发 window:alert 事件。然后，我们可以验证警报文本。

但是，该事件将在后端发生，并且在执行过程中不可见。

### 实施警报文本验证

下面给出的是 Cypress 中警报文本验证的实现 -

```
describe('Tutorialspoint Test', function () {
   // test case
   it('Scenario 1', function (){
      // launch url
      cy.visit("https://register.rediff.com/register/register.php");
      // click submit
      cy.get('input[type="submit"]').click();
      // fire event with method on
      cy.on('window:alert',(t)=>{
         //assertions
         expect(t).to.contains('Your full name');
      })
   });
});

```

**执行结果**

输出如下 -

![实施警报文本验证](img/ae5003a6f0d3fb3abe8c42011418517b.png)

输出日志显示了对Cypress触发警报事件所生成的警报文本的成功验证。

对于确认弹出窗口，会触发浏览器事件 window:confirm。就像弹出警报一样，Cypress 可以在打开该方法的情况下触发此事件，并默认单击“确定”按钮。

**例子**

让我们看一下下面的例子。在这里，单击“Click for JS Confirm”按钮时，会显示一个确认弹出窗口。

![JavaScript 警报](img/29e50771a2a2e6f5da3827cef1aa615b.png)

将显示以下确认弹出窗口，其中显示**“确定”**和**“取消”按钮。**

![JS确认.jpg](img/9129e9fd66e6d0571efe9f8ef484468f.png)

单击“确定”按钮后，将显示以下内容 -

```
You clicked: Ok

```

将显示如下所示的图像 -

![JS 警报.jpg](img/b53dd209304399ff07a4c3499306a10e.png)

单击**“取消”**按钮后，结果下方显示以下内容 -

```
You clicked: Cancel

```

将显示如下所示的图像 -

![JS 取消](img/2501d6338ee70aff5839cbda33c945d3.png)

### 实施确认验证

下面给出的是Cypress中警报确认验证的实现 -

```
describe('Tutorialspoint Test', function () {
   // test case
   it("Scenario 1", function () {
      //URL launched
      cy.visit("https://the-internet.herokuapp.com/javascript_alerts")
      //fire confirm browser event and accept
      cy.get(':nth-child(2) > button').click()
      cy.on("window:confirm", (t) => {
         //verify text on pop-up
         expect(t).to.equal("I am a JS Confirm");
      });
   });
});

```

**执行结果**

输出如下：

![实施确认验证](img/b53d331114b4f7418ec99f6d26f82952.png)

### 实施确认验证

下面给出的是Cypress中警报确认验证的实现 -

```
describe('Tutorialspoint Test', function () {
   // test case
   it("Scenario 1", function () {
      //URL launched
      cy.visit("https://the-internet.herokuapp.com/javascript_alerts")
      //fire confirm browser event and accept
      cy.get(':nth-child(2) > button').click()
      cy.on("window:confirm", (t) => {
         //verify text on pop-up
         expect(t).to.equal("I am a JS Confirm");
      });
   });
});

```

**执行结果**

输出如下：

![单击“确定”](img/d049e7b1057b855671f1b5e6becd3e0a.png)

输出日志显示了对确认文本的成功验证，该确认文本是通过 Cypress 触发确认事件而生成的。

### 实施取消点击

Cypress 中取消点击确认弹出窗口的实现如下 -

```
describe('Tutorialspoint Test', function () {
   // test case
   it("Scenario 1", function () {
      // URL launched
      cy.visit("https://the-internet.herokuapp.com/javascript_alerts")
      //fire confirm browser event
      cy.on("window:confirm", (s) => {
         return false;
      });
      // click on Click for JS Confirm button
      cy.get(':nth-child(2) > button').click()
      // verify application message on Cancel button click
      cy.get('#result').should('have.text', 'You clicked: Cancel')
   });
});

```

**执行结果**

输出如下 -

![实施 取消 单击](img/0fbccb1bf494ad11bc8a247e9a49f74c.png)

输出日志显示已成功验证文本**You clicked: Cancel**，该文本是在单击确认弹出窗口上的“取消”按钮时生成的。