# 将 IntelliSense 添加到映射文件

在本章中，我们将把`IntelliSense`添加到 NHibernate 映射文件（`*.hbm.xml`文件）中。正如您在映射域 `Student` 类时所观察到的，目前我们没有可用的 `IntelliSense`。拥有可用的`XML 模式`非常有用。因此，在本章中，您将了解如何在 Visual Studio 中为这些 NHibernate XML 文件添加 `IntelliSense`。

## 打开映射文件并访问架构设置

打开映射文件，您将看到主菜单中出现 `XML` 菜单选项。

![XML菜单](img/a665b94a777a89ce01b65552e5c4b844.png)

选择 `XML` → `Schemas…` 菜单选项，它将显示 `XML Schemas` 对话框。

![XML模式](img/bed858d8da6fd5ad2aa30d54dde98e9e.png)

## 添加 NHibernate 模式文件

选择对话框右上角的“添加...”按钮，这将打开文件对话框。现在转到`packages`文件夹，该文件夹位于项目的 `Solution` 文件夹中，您将看到项目中包含的不同包。

![包文件夹](img/a594a4e1e62c74d5919d84c08f26a3c1.png)

现在，双击`NHibernate.4.*`文件夹，您将看到两个模式（`*.xsd`）文件或定义 NHibernate 配置和映射的 XML 模式定义文件。

![Hibernate配置](img/d5b04ac98b8a280e2ed7da5690625569.png)

选择这两个模式文件并单击“打开”按钮。

![两个架构文件](img/50bd0768427a0ba38dddacea4b19a19a.png)

## 验证并使用 IntelliSense

您可以看到 NHibernate 模式已添加到 `XML` 模式对话框中。单击“确定”按钮。现在，让我们开始一个新的属性标签，您将看到我们在这里拥有完整的 `IntelliSense`。

![智能感知](img/9c4b1fb26f486ac57bba4b94106d6c7c.png)

现在，您可以使用 `IntelliSense`，这可以在对象关系映射过程中节省大量时间。