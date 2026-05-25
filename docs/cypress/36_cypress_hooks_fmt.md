# Cypress - 挂钩

Cypress Hooks 用于在每次测试之前/之后执行某些操作。一些常见的 Hooks 如下 -

*   `before` - 一旦执行了描述块中的任何测试，就会执行它。
*   `after` - 一旦执行了描述块中的所有测试后，就会执行它。
*   `beforeEach` - 它在单个执行之前执行，它在描述块内阻塞。
*   `afterEach` - 它在个体执行后执行，它在描述块内阻塞。

## 执行

Cypress Hooks 命令的实现解释如下 -

```
describe('Tutorialspoint', function() {
   before(function() {
      // executes once prior all tests in it block
      cy.log("Before hook")
   })
   after(function() {
      // executes once post all tests in it block
      cy.log("After hook")
   })
   beforeEach(function() {
      // executes prior each test within it block
      cy.log("BeforeEach hook")
   })
   afterEach(function() {
      // executes post each test within it block
      cy.log("AfterEac hook")
   })
   it('First Test', function() {
      cy.log("First Test")
   })
   it('Second Test', function() {
      cy.log("Second Test")
   })
})
```

**执行结果**

输出如下 -

![Cypress钩](img/fc2d2b4d9e1072253ec24762b9403fe5.png)

输出日志显示第一个执行的步骤是 BEFORE ALL。

最后执行的步骤是 AFTER ALL。两人都只跑过一次。

在 BEFORE EACH 下执行的步骤运行了两次（在每个 TEST BODY 之前）。

此外，在 AFTER EACH 下执行的步骤运行了两次（在每个测试主体之后）。

这两个 `it` 块都按它们实现的顺序执行。

## 标签

除了钩子之外，Cypress 还有标签 - `.only` 和 `.skip`。

`.only` 标签用于执行其所标记的 `it` 块，而 `.skip` 标记用于排除其所标记的 `it` 块。

### 使用 .only 实现

Cypress 中 `.only` 标签的实现如下 -

```
describe('Tutorialspoint', function()
   //it block with tag .only
   it.only('First Test', function() {
      cy.log("First Test")
   })
   //it block with tag .only
   It.only('Second Test', function() {
      cy.log("Second Test")
   })
   it('Third Test', function() {
      cy.log("Third Test")
   })
})
```

**执行结果**

输出如下 -

![Cypress 有标签](img/89aa75a00da518913e14d4e402505427.png)

输出日志显示带有 `.only` 标记的 `it` 块（第一次和第二次测试）仅被执行。

### 使用 .skip 实现

Cypress 中 `.skip` 标签的实现如下 -

```
describe('Tutorialspoint', function()
   it('First Test', function() {
      cy.log("First Test")
   })
   it('Second Test', function() {
      cy.log("Second Test")
   })
   //it block with tag .skip
   it.skip('Third Test', function() {
      cy.log("Third Test")
   })
})
```

**执行结果**

输出如下 -

![Cypress跳过标签](img/de25bbf344074f7ec5d703cf46a17303.png)

输出日志显示带有 `.skip` 标记的 `it` 块（第三次测试）已从执行中跳过。