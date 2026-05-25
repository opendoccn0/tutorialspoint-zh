# Cypress - 插件

Cypress 有多个插件可以添加其功能。有多种类型的插件，如身份验证、组件测试、自定义命令、开发工具等。

一些著名的插件包括 -

## 执行文件上传任务

要在 Cypress 中`执行文件上传任务`，我们必须首先使用下面提到的命令`安装一个插件-`

```
npm install –dev cypress-file-upload
```

安装完成后，我们必须在 `command.js` 文件中添加语句 `import 'cypress-file-upload'`，该文件位于 Cypress 项目的 `support` 文件夹内。

## 使用 iframe 插件

要使用框架，首先，我们必须使用下面给出的命令`安装框架的 Cypress 插件-`

```
npm install –D cypress-iframe
```

然后，我们必须在代码中添加 `import 'cypress-iframe'` 语句。

## 使用 xpath locator 识别元素

要`使用 xpath locator 识别元素`，请运行以下命令 -

```
npm install cypress-xpath
```

安装完成后，我们必须在 `index.js` 文件中添加语句 `require (“cypress-xpath”)`，该文件位于 Cypress 项目的 `support` 文件夹内。

另外，我们必须使用 `cy.xpath` 命令来识别元素。

## 启用主题

要`启用主题`，我们必须使用下面提到的命令安装一个插件 -

```
npm install --save-dev cypress-dark
```

安装完成后，我们必须在 `index.js` 文件中添加语句 `require (“cypress-dark”)`，该文件位于 Cypress 项目的 `support` 文件夹内。