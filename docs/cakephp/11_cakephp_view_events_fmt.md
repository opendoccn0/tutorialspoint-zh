# CakePHP - 查看活动

我们可以将多个回调/事件与“查看事件”一起使用。这些事件有助于在某事发生之前或发生之后执行多项任务。以下是可与 CakePHP 一起使用的回调列表：

| 序号 | 活动功能及说明 |
| :--- | :--- |
| 1 | `Helper::beforeRender(事件$event, $viewFile)`：`beforeRender`方法在控制器的`beforeRender`方法之后、控制器渲染`view`和`layout`之前调用。它接收正在渲染的文件作为参数。 |
| 2 | `Helper::beforeRenderFile(事件$event, $viewFile)`：在渲染每个视图文件之前调用此方法。这包括`元素`、`视图`、`父视图`和`布局`。 |
| 3 | `Helper::afterRenderFile(事件$event, $viewFile, $content)`：每个视图文件渲染后都会调用此方法。这包括`元素`、`视图`、`父视图`和`布局`。回调可以修改并返回`$content`以更改呈现的内容在浏览器中的显示方式。 |
| 4 | `Helper::afterRender(事件$event, $viewFile)`：该方法在视图渲染之后、布局渲染开始之前调用。 |
| 5 | `Helper::beforeLayout(事件$event, $layoutFile)`：该方法在布局渲染开始之前调用。它接收布局文件名作为参数。 |
| 6 | `Helper::afterLayout(事件$event, $layoutFile)`：该方法在布局渲染完成后调用。它接收布局文件名作为参数。 |