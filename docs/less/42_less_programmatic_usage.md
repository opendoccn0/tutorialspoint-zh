# LESS - 程序化使用

* * *

LESS 中编程使用的要点是 less.render 函数。该函数在 LESS 中使用以下格式 -

```
less.render(input_data, options)
.then(function(output) {
   //code here
},

function(error) {
});

```

该函数也可以用以下方式编写 -

```
less.render(css, options, function(error, output) {})

```

options是一个可选参数，当您未指定回调时，它返回一个承诺；*当***您**指定回调时，它返回一个**承诺。**您可以通过将文件读入字符串来显示该文件并设置主文件的文件名字段。

sourceMap选项允许设置*sourcemap*选项，例如*sourceMapURL* *、**sourceMapBasepath*、*sourceMapRootpath*、*outputSourceFiles*和sourceMapFileInline 。这里需要考虑的一点是，*sourceMap*选项对于 less.js 不可用。

 ***您可以通过添加侦听器来访问日志，如下格式所示 -

```
less.logger.addListener({
   debug: function(message) {
   },

   info: function(message) {
   },

   warn: function(message) {
   },

   error: function(message) {
   }
});

```

上面定义的函数是可选的。如果显示错误，则会将错误传递给*less.render*中存在的**回调**或**Promise**。***