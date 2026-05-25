# Cypress - 环境变量

我们可以定义可以为测试自动化框架全局声明的环境变量，并且所有测试用例都可以访问它。这种类型的自定义环境变量可以存储在我们项目中的 cypress.json 文件中。

![Cypress JSON](img/c69be74b823c5b656e3c4e827a992274.png)

由于 Cypress 的默认配置不会公开自定义变量，因此我们必须在 cypress.json 文件中将键指定为“evn”，然后设置值。

另外，要在实际测试中访问此变量，我们必须使用 Cypress.env 并传递 json 文件中声明的值。

### 在 cypress.json 中实现

cypress.json 格式的环境变量命令的实现如下 -

```
{
   "projectId": "fvbpxy",
   "env" :
   {
      "url" : "https://www.google.com/"
   }
}

```

### 实际测试实施

Cypress环境变量的实际测试实现如下 -

```
describe('Tutorialspoint Test', function () {
   // test case
   it('Scenario 1', function (){
      // launch application from environment variable
      cy.visit(Cypress.env('url'))
      cy.getCookies()
      cy.setCookie('cookie1', 'value1')
   });
});

```

**执行结果**

输出如下 -

![输出日志](img/18d4b36e0bf7ac2a4c9d07610fd09488.png)

输出日志显示启动的 URL，该 URL 已从 cypress.json 文件设置为自定义环境变量。

## 配置环境变量

我们可以使用标志 --env 从命令行配置或修改环境值。

要以标题模式运行 URL 为[https://accounts.google.com](https://accounts.google.com)的特定文件（例如：Test1.js） ，命令应如下所示：

```
./node_modules/.bin/cypress run --spec cypress/integration/examples/Test1.js --
env url=https://accounts.google.com –headed

```

如果我们在 cypress.json 文件中为环境变量 url 设置的值与从命令行设置的值不同，则 Cypress 将优先考虑从命令行设置的值。