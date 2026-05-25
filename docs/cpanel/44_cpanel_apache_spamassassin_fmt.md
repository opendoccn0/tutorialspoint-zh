# cPanel - Apache Spamassassin

Apache Spamassassin 是一款集成到 cPanel 中的软件，有助于防止邮箱中收到垃圾邮件。它有助于防止您的邮箱被垃圾邮件淹没。启用 Apache Spamassassin 后，它会根据垃圾邮件分数对每封邮件进行评级。您可以根据垃圾邮件分数选择要自动删除的垃圾邮件。如果您选择垃圾邮件评分为 5 的自动垃圾邮件删除，则所有垃圾邮件评分为 5 或以上的电子邮件将被自动删除。

## 启用或禁用 Apache Spamassassin

要启用 Apache Spamassassin，请使用以下步骤 -

**步骤 1** - 单击 cPanel 主页电子邮件部分下的 `Apache Spamassassin` 链接。

![斯帕刺客](img/1fe278275a4021e0166b8cefe2e3d9ec.png)

**步骤 2** - 如果 `Apache Spamassassin` 当前被禁用，那么您可以通过单击启用 `Apache Spamassassin` 来启用它。如果已启用，您可以通过单击禁用 `Apache Spamassassin` 来禁用它。

![阿帕奇 Spamassassin](img/70d79b0123d0df38966024879957397c.png)

## 设置垃圾邮件自动删除

要设置垃圾邮件自动删除，请按照以下步骤操作 -

**步骤 1** - 在 `Apache Spamassassin` 界面中查找过滤器选项。

![过滤器自动删除](img/af1e9e8986d8c655a7fbfc70a1e4488a.png)

**步骤 2** - 从 1 到 10 之间的下拉列表中选择垃圾邮件分数。分数越低越严格，而分数越高越宽松。这意味着分数 1 将过滤许多电子邮件，并将删除您收到的大部分电子邮件，而分数 10 将允许更多电子邮件通过过滤器。

**步骤 3** - 单击自动删除垃圾邮件以根据您选择的分数启用自动垃圾邮件删除。

要禁用自动垃圾邮件删除，请单击禁用自动删除垃圾邮件。