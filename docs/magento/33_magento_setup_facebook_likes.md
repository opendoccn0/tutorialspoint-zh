# Magento - 设置 Facebook 点赞

* * *

Facebook、Twitter 和 Google Plus 等社交网络已成为推广网上商店的强大工具。Facebook 提供“赞”按钮，允许用户在网络上分享产品内容。

以下步骤向您展示如何为您的 Magento 产品添加 Facebook **Like**按钮 -

**步骤 1** - 转到 Facebook 的开发者网站[https://developers.facebook.com/docs/plugins/like-button](https://developers.facebook.com/docs/plugins/like-button)并单击**“获取代码”**按钮。

![Magento 设置 Facebook 点赞](img/f8801309d478a07107b3b8624cd53482.png)

**步骤 2** - 当您单击**“获取代码”**按钮时，将出现一个窗口，如下图所示。

![Magento 设置 Facebook 点赞](img/39d301b9bbcbf5eed0e4863495ba5018.png)

**步骤 3** -在 Magento 中打开文件 ie */app/design/frontend/base/default/template/productalert/product/view.phtml并在第 50 行粘贴以下代码。*

```
<div class = "fb-like" data-href = "https://developers.facebook.com/docs/plugins/" 
   data-layout = "standard" data-action = "like" data-show-faces = "true" 
   data-share = "true">
</div>

```

**步骤 4** - 转到**系统**菜单，然后单击**缓存管理**以刷新缓存。

![Magento 设置 Facebook 点赞](img/9a42fa173a4b9bb6aca21307a898e737.png)

**步骤 5** - 在**“缓存存储管理”**部分下，从“缓存类型”列中选择需要刷新缓存的项目。从右上角的**“操作”**字段中选择**“刷新”选项，然后单击****“提交”**按钮刷新缓存。

****![Magento 设置](img/be52324e1cdc441c837d6ec98670c401.png)

**步骤 6** - 刷新缓存后，从管理面板注销并重新登录。刷新您的产品视图页面即可看到 Facebook 点赞按钮。****