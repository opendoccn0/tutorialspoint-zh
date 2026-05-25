# Cypress - 子窗口

Cypress 没有特定的命令来处理子窗口。它在 jQuery 中有一个解决方法，通过它来处理子窗口。在 html 代码中，由于属性 target，链接或按钮会打开到子窗口。

如果目标属性的值为空，则会打开一个子窗口。Cypress 使用 jQuery 方法removeAttr，该方法由 Cypress 中的 invoke 命令调用。removeAttr 删除该属性，该属性作为参数之一传递给调用方法。

一旦 target=blank 被删除，就会在父窗口中打开一个链接/按钮，在对其执行操作后，我们可以使用 go 命令切换回父 URL。

在 Cypress 中打开子窗口的 Html 代码如下 -

![打开新窗口](img/a73509f674920d54874f1b0bbe8ba7be.png)

### 执行

下面给出的是 Cypress 中子窗口命令的实现 -

```
describe('Tutorialspoint', function () {
   // test case
   it('Scenario 1', function (){
      // url launch
      cy.visit("https://the-internet.herokuapp.com/windows")
      // delete target attribute with invoke for link
      cy.get('.example > a')
      .invoke('removeAttr', 'target').click()
      // verify child window url
      cy.url()
      .should('include', 'https://the-internet.herokuapp.com/windows/new')
      // shift to parent window
      cy.go('back');
   });
});

```

**执行结果**

输出如下 -

![新窗户](img/c2d538dcd3d7775d5c7433cc67a4793a.png)

输出日志显示目标属性的删除以及父窗口内子窗口的启动。