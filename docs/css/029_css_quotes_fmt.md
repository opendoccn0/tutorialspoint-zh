# CSS - 引号

## 什么是引号？

CSS `quotes` 属性允许浏览器为内容呈现引号。CSS 引号可以添加到任何元素。它们利用伪元素 `::before` 和 `::after` 的优势，在引用的开头和结尾插入引号。这些伪元素由 `content` 属性定义。

此 CSS `quotes` 属性指定浏览器应如何呈现使用 `content` 属性的 `open-quote` 和 `close-quote` 值添加的引号。

## CSS 引号值

`quotes` 属性可以采用以下值之一：

*   `none`：`content` 属性的 `open-quote` 和 `close-quote` 值不产生引号。
*   `string string+`：`open-quote` 和 `close-quote` 的一对或多对字符串值。第一对代表引号的外部层级。第二对用于第一个嵌套级别，下一对用于下一个嵌套级别，依此类推。
*   `initial`：取决于用户代理。
*   `auto`：适当的引号将用于在所选元素上设置的任何语言值（即通过 `lang` 属性）。

## CSS 引号 - 演示

尝试为 `quotes` 属性选择不同的值，并在右侧框中查看结果。

[/css/examples/quotes.html?v1.19](/css/examples/quotes.html?v1.19)

## 引号字符

下表描述了各种引号字符：

| 引号 | 描述 | 实体编号 |
| :--- | :--- | :--- |
| ” | 双引号 | \0022 |
| ' | 单引号 | \0027 |
| < | 单左角引号 | \2039 |
| > | 单直角引号 | \203A |
| << | 双左角引号 | \00AB |
| >> | 双直角引号 | \00BB |
| ' | 左引号（单高6） | \2018 |
| ' | 右引号（单高9） | \2019 |
| “ | 左引号（双高 6） | \201C |
| ” | 右引号（双高9） | \201D |
| „ | 双引号（双低9） | \201E |

## CSS 引号 - 无

`quotes` 属性的 `none` 值表示 `content` 属性的 `open-quote` 和 `close-quote` 值不产生引号。下面的例子证明了这一点：

```html
<html>
<head>
<style>
   p {
      quotes: none;
   }
   p:before {
      content: open-quote;
   }
   p:after {
      content: close-quote;
   }
</style>
</head>
<body>
   <p>Tutorialspoint CSS Quotes set to <i>none</i></p>
</body>
</html>
```

## CSS 单引号

下面的示例演示了指定在使用 `string, string+` 值时使用哪些引号。

第一个值指定第一级引号嵌入，接下来的两个值指定下一个引号嵌入级别，依此类推。

```html
<html>
<head>
<style>
   #quote1 {
      quotes: '‘' '’';
   }
   #quote2 {
      quotes: '"' '"';
   }
   #quote3 {
      quotes: '<' '>';
   }
   #quote4 {
      quotes: '\2018' '\2019';
   }
</style>
</head>
<body>
   <p><q id="quote1">Tutorialspoint CSS Quotes.</q></p>
   <p><q id="quote2">Tutorialspoint CSS Quotes.</q></p>
   <p><q id="quote3">Tutorialspoint CSS Quotes.</q></p>
   <p><q id="quote4">Tutorialspoint CSS Quotes.</q></p>
</body>
</html>
```

## CSS 引号初始

以下示例演示了引号的 `initial` 值的使用。该值将 `quotes` 设置为其初始值。

```html
<html>
<head>
<style>
   q {
      quotes: initial;
   }
</style>
</head>
<body>
   <p><q>Tutorialspoint CSS Quotes.</q></p>
</body>
</html>
```

## CSS 自动引号

将 `quotes` 属性设置为值 `auto`，该值会根据语言自动确定正确的引号 - 如以下示例所示：

```html
<html>
<head>
<style>
   q {
      quotes: auto;
   }
</style>
</head>
<body>
   <div lang="fr">
      <q>Tutorialpoint est un site de cours d'anglais.</q>
   </div>
   <hr />
   <div lang="ru">
      <q>Tutorialpoint — сайт курсов английского языка.</q>
   </div>
   <hr />
   <div lang="de">
      <q>Tutorialpoint is een Engelse cursuswebsite</q>
   </div>
   <hr />
   <div lang="en">
      <q>Tutorialpoint is an english course website.</q>
   </div>
</body>
</html>
```

## CSS 引用 :lang 伪类

您还可以使用 `:lang` 伪类根据元素内的语言属性 (`lang`) 定义不同的引号样式。

*   `:lang(en)` 规则定义具有英语语言属性的元素的样式。
*   `:lang(fr)` 规则定义具有法语属性的元素的样式。

### 例子

让我们看一个例子：

```html
<html>
<head>
<style>
   :lang(en) {
     quotes: "#" "#" "<<" ">>";
   }
   :lang(fr) {
     quotes: '\2039' '\203A';
   }
</style>
</head>
<body>
   <p><q lang="en">Tutorialspoint CSS <q lang="en">Quotes</q>.</q></p>
   <p>Tutorialspoint CSS <q lang="fr">Quotes</q>.</p>
</body>
</html>
```