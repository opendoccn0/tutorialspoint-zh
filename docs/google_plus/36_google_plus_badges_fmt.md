# Google+ - 徽章

***

Google+平台是一个与其他社交网络平台集成的高效平台。Google+ 允许与所有其他平台（例如 YouTube、Twitter 等）进行交互。我们可以在 Google+ 帐户上提供我们网站/页面的按钮，人们可以使用它轻松导航到该页面。这会为我们的网站/页面带来更多流量。如果有google认证的需求，我们可以开发自己的徽章、+1按钮、关注按钮。

## 添加徽章

Google+ 徽章类似于 FB 的“点赞”按钮或 Twitter 上的“推文”按钮。让其他人知道我们在 Google+ 上是个好主意。它可以帮助客户通过单击我们页面上提供的徽章直接喜欢或关注我们。

来自其他平台的人们也可以通过单击徽章与我们或我们的页面联系。添加徽章表明该页面已通过验证。徽章会产生更多的追随者。确保徽章具有吸引力并适合我们的业务。

有 3 种不同类型的徽章 -

*   Google+ 个人资料徽章
*   Google+ 信息页徽章
*   Google+ 社区徽章

![不同种类的徽章](img/a3e19f6bc9523807842559054b556cbe.png)

## Google+ 个人资料徽章

Google+ 个人资料徽章可供人们直接关注我们的个人资料，这有助于访问者直接与我们联系。它为人们提供了直接将我们添加到他们的圈子中的选项。

![个人资料徽章](img/8a445491c22c4d31ec0d3eb17b3f58e2.png)

以下是向我们的网站呈现个人资料徽章的代码。

```html
<script src="https://apis.google.com/js/platform.js" async defer></script> 
<g:person href="https://plus.google.com/{profileId}" datarel="author"></g:person>
```

## Google+ 信息页徽章

Google+ 页面徽章供人们关注我们的页面，这与访问者直接与我们互动的个人资料页面不同。

![页面徽章](img/ae28f769e47c82d594042622a66cc7ec.png)

以下是向我们的网站呈现页面徽章的代码。

```html
<script src="https://apis.google.com/js/platform.js" async defer></script> 
<g:page href="https://plus.google.com/{pageId}"></g:page>
```

## Google+ 社区徽章

Google+ 社区徽章可供人们直接预览其社区。它可以帮助人们找到他们的社区并参与他们感兴趣的话题。

![社区徽章](img/1f64a6e1923c2a47ac125c1579b183df.png)

以下是向我们的网站呈现社区徽章的代码。

```html
<script src="https://apis.google.com/js/platform.js" async defer></script> 
<g:community href="https://plus.google.com/communities/{communityId}"></g:community>
```