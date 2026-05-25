# Cypress - 文件上传

要在 Cypress 中执行文件上传任务，我们必须首先使用下面提到的命令安装一个插件 -
```
npm install –dev cypress-file-upload
```
您的计算机上将出现以下屏幕 -

![Cypress 中的上传任务](img/14aece4e2dd2800d1e065abd34e4462c.png)

安装完成后，我们必须在 `command.js` 文件中添加语句 `import 'cypress-file-upload'`。该文件位于我们的 Cypress 项目内的 `support` 文件夹内。

另外，我们将在 `fixtures` 文件夹中添加要上传的文件（`Picture.png` 文件）。将显示以下屏幕 -

![图片.png 文件](img/78496c95c73f52194835f81744760150.png)

要上传文件，我们必须使用 Cypress 命令，`attachFile` 并将要上传的文件的路径作为参数传递给它。

### 执行

在 Cypress 中上传文件的命令的实现如下 -
```
describe('Tutorialspoint Test', function () {
   // test case
   it('Test Case6', function (){
      //file to be uploaded path in project folder
      const p = 'Picture.png'
      // launch URL
      cy.visit("https://the-internet.herokuapp.com/upload")
      //upload file with attachFile
      cy.get('#file-upload').attachFile(p)
      //click on upload
      cy.get('#file-submit').click()
      //verify uploaded file
      cy.get('#uploaded-files').contains('Picture')
   });
});
```

**执行结果**

输出如下 -

![在 Cypress 中上传文件](img/c42fe055c1923103116a2f2bb003ee07.png)

执行日志显示文件 `Picture.png` 已上传，文件名已反映在页面上。