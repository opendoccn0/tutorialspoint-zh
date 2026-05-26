# LESS - 将规则集传递给 Mixins

## 描述

Detached规则集包含属性、嵌套规则集、变量声明、mixins等规则集。它存储在一个变量中，并包含在另一个结构体中；规则集的所有属性都被复制到该结构中。

## 例子

以下示例展示了如何将规则集传递给 LESS 文件中的 mixin -

### 通过规则集.htm

```html
<!doctype html>
   <head>
      <link rel = "stylesheet" href = "style.css" type = "text/css" />
   </head>

   <body>
      <div class = "cont">
         <h2>Welcome to TutorialsPoint</h2>
         <p>The largest Tutorials Library on the web.</p>
      </div>
   </body>
</html>
```

接下来，创建`style.less`文件。

### 无风格

```less
@detached-ruleset: {
   .mixin() {
      font-family: "Comic Sans MS";
      background-color: #AA86EE;
   }
};

.cont {
   @detached-ruleset();
   .mixin();
}
```

您可以使用以下命令将`style.less`文件编译为`style.css` -

```bash
lessc style.less style.css
```

执行上述命令；它将使用以下代码自动创建`style.css`文件 -

### 样式.css

```css
.cont {
   font-family: "Comic Sans MS";
   background-color: #AA86EE;
}
```

## 输出

按照以下步骤查看上面的代码是如何工作的 -

*   将以上 html 代码保存在`passing_ruleset.htm`文件中。
*   在浏览器中打开此 HTML 文件，将显示以下输出。

![减少向 mixin 传递规则集](img/d29bd6a1481248098cc9e60d951f1732.png)

## 作用域界定

无论调用或定义规则集，分离规则集中的所有变量和混合都可用。否则，默认情况下调用者范围和定义范围都可用。当两个作用域包含相同的 mixin 或变量时，声明作用域优先。分离的规则集主体在声明范围中定义。将分离的规则集从一个变量复制到另一个变量后，它不会更改其范围。

下表列出了所有类型的范围 -

| 先生。 | 类型和描述 |
| --- | --- |
| 1 | [定义和调用者范围可见性](/less/definition_and_caller_scope_visibility.htm)变量和 mixins 在分离的规则集中定义。 |
| 2 | [引用不会修改分离的规则集范围](/less/referencing_wont_modify_detached_ruleset_scope.htm)仅提供引用，规则集不会访问任何新范围。 |
| 3 | [解锁将修改分离的规则集范围](/less/unlocking_will_modify_detached_ruleset_scope.htm)分离的规则集可以通过导入到范围来访问范围。 |