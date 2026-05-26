# RequireJS - jQuery

* * *

RequireJS 使用 jQuery 作为另一个依赖项，并以小写形式注册为命名模块`jquery`，默认情况下，在使用 AMD/RequireJS 时还使用全局函数`$`和`jQuery`来注册自身。

## 加载 jQuery

```
require(['jquery'], function($) {
   //code here
}
```

您可以加载多个自定义库以及 jQuery，如下所示 -

```
require(['custom_library_path','jquery'], function(load_library,$) {
   //related code of $ and load_library
});
```

下表显示了 jQuery 与 RequireJS 的结合使用来指定它们的依赖关系。

| 先生。 | 类型和描述 |
| --- | --- |
| 1 | [使用垫片配置](/requirejs/jquery_shim_config.htm)`jQuery` 使用 shim 配置来定义 `jQuery` 插件的依赖项。 |
| 2 | [从 CDN 加载 jQuery](/requirejs/jquery_from_cdn.htm)`jQuery` 使用 CDN 来定义 `jQuery` 插件的依赖关系。 |