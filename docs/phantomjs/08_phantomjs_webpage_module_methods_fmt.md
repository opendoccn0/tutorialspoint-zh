# PhantomJS - 网页模块方法

网页模块具有`Cookie`、框架、页面导航、重新加载、渲染和上传文件的方法。

以下是网页上可用的方法。

| 序列号 | 方法与说明 |
| :--- | :--- |
| 1 | [`addCookie()`](/phantomjs/phantomjs_addcookie_method.htm) 方法将cookie 添加到指定的页面。 |
| 2 | [`childFramesCount()`](http://phantomjs.org) 根据[http://phantomjs.org](http://phantomjs.org)，此方法已被弃用。 |
| 3 | [`childFramesName()`](http://phantomjs.org) 根据[http://phantomjs.org](http://phantomjs.org)，此方法已被弃用。 |
| 4 | [`clearCookies()`](/phantomjs/phantomjs_clearcookies_method.htm) 将删除指定页面的所有 cookie。 |
| 5 | [`close()`](/phantomjs/phantomjs_close_method.htm) 该方法用于关闭页面并释放所使用的内存。一旦调用`close()`，任何网页方法或属性都将不起作用。 |
| 6 | [`currentFrameName()`](http://phantomjs.org) 根据[http://phantomjs.org](http://phantomjs.org)，此方法已被弃用。 |
| 7 | [`deleteCookie()`](/phantomjs/phantomjs_deletecookie_method.htm) 这将删除一个 cookie，其名称与给定页面 URL 的现有 cookie 列表相匹配。 |
| 8 | [`evaluateAsync()`](/phantomjs/phantomjs_evaluateaync_method.htm) 在页面内异步评估给定函数，而不会阻止当前执行。该函数有助于异步执行某些脚本。 |
| 9 | [`evaluateJavaScript()`](/phantomjs/phantomjs_evaluatejavascript_method.htm) `EvaluateJavaScript` 有助于执行作为字符串传递给它的函数。请注意，传递的字符串只能是一个函数。 |
| 10 | [`evaluate()`](/phantomjs/phantomjs_evaluate_method.htm) `Evaluate` 将执行传递给它的函数。如果函数包含控制台消息，则它不会直接显示在终端中。要显示任何控制台消息，您需要使用 `onConsoleMessage` 幻像回调。 |
| 11 | [`getPage()`](/phantomjs/phantomjs_getpage_method.htm) 这将为您提供与 `getPage()` 中传递的窗口名称相匹配的子页面。 |
| 12 | [`goBack()`](/phantomjs/phantomjs_goback_method.htm) 如果导航未锁定，它会提供导航历史记录中的上一页。 |
| 13 | [`goForward()`](/phantomjs/phantomjs_goforward_method.htm) 如果导航未锁定，它会给出导航历史记录中的下一页。 |
| 14 | [`go()`](/phantomjs/phantomjs_go_method.htm) 此方法允许您浏览页面。 |
| 15 | [`includeJs()`](/phantomjs/phantomjs_includejs_method.htm) `IncludeJs` 在页面上执行外部JS文件，并在完成时执行回调函数。 |
| 16 | [`injectJs()`](/phantomjs/phantomjs_injectjs_method.htm) `InjectJs` 将指定文件中的外部脚本包含到页面中。如果该文件在当前目录中不可用，则它使用 `libraryPath` 对该文件进行额外搜索。如果文件被注入则返回 `true`，否则返回 `false`。 |
| 17 | [`openUrl()`](/phantomjs/phantomjs_openurl_method.htm) `OpenUrl` 打开一个网页。与PhantomJS的`open()`方法类似。`OpenUrl` 还有一些额外的参数，分别是 `httpConf`、`settings` 和回调函数。 |
| 18 | [`open()`](/phantomjs/phantomjs_open_webpage_method.htm) `Open` 用于打开网页。 |
| 19 | [`release()`](/phantomjs/phantomjs_release_method.htm) `Release` 将释放页面的内存堆使用量。调用`release()`后不要使用页面实例方法。此方法类似于 `close()` 方法，但不推荐使用它。而是使用 `wpage.close()`。 |
| 20 | [`reload()`](/phantomjs/phantomjs_reload_method.htm) `Reload` 用于重新加载当前使用的页面。 |
| 21 | [`renderBase64()`](/phantomjs/phantomjs_renderbase64_method.htm) 此方法获取屏幕捕获并将图像作为 base64 字符串给出。`RenderBase64` 支持 PNG、JPEG 和 JPG 等格式。目前还不支持gif。您可以使用 `clipRect` 属性来定义图像捕获的部分。 |
| 22 | [`renderBuffer()`](/phantomjs/phantomjs_renderbuffer_method.htm) `RenderBuffer` 将网页的捕获保存到图像缓冲区中，该图像缓冲区可以直接发送到服务器。支持的格式有 PNG、GIF 和 JPEG。 |
| 23 | [`render()`](/phantomjs/phantomjs_render_method.htm) `Render` 有助于获取图像缓冲区并按照指定的格式保存它。 |
| 24 | [`sendEvent()`](/phantomjs/phantomjs_sendevent_method.htm) 它用于向网页发送事件。它们不是 dom 事件。这些事件中的每一个都会根据用户交互发送到网页。 |
| 25 | [`setContent()`](/phantomjs/phantomjs_setcontent_method.htm) `setContent` 会将指定 url 的页面内容更改为指定的内容。 |
| 26 | [`stop()`](/phantomjs/phantomjs_stop_method.htm) 它有助于停止加载页面。 |
| 27 | [`switchToChildFrame()`](/phantomjs/phantomjs_switchtofocusedframe_method.htm) 不推荐使用 `switchToFrame()`； |
| 28 | [`switchToFocusedFrame()`](/phantomjs/phantomjs_switchtofocusedframe_method.htm) 它选择焦点所在的框架。 |
| 29 | [`switchToFrame()`](/phantomjs/phantomjs_switchtoframe_method.htm) 选择具有指定名称且是当前帧的子帧的帧。 |
| 30 | [`switchToMainFrame()`](/phantomjs/phantomjs_switchtomainframe_method.htm) 选择主机，即根窗口。 |
| 31 | [`switchToParentFrame()`](/phantomjs/phantomjs_switchtoparentframe_method.htm) 它采用当前子框架的父框架。 |
| 32 | [`uploadFile()`](/phantomjs/phantomjs_uploadfile_method.htm) 此方法用于处理使用 html 中的表单完成的文件上传。PhantomJS 没有直接的方法可以使用表单来实现，同样可以使用 `uploadFile` 方法来实现。它使用 html 标签选择器来确定文件位置和复制的目的地。 |