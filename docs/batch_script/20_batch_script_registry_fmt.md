# 批处理脚本 - 注册表

注册表是 Windows 系统上的关键元素之一。它包含有关操作系统各个方面的大量信息。几乎所有安装在 Windows 系统上的应用程序都以某种形式与注册表进行交互。

注册表包含两个基本元素：键和值。`注册表项`是类似于文件夹的容器对象。`注册表值`是类似于文件的非容器对象。键可以包含值或更多键。键的引用类似于 Windows 路径名的语法，使用反斜杠来指示层次结构的级别。

本章介绍各种功能，例如查询值、添加、删除和编辑注册表中的值。

| 序列号 | 注册表类型和描述 |
| --- | --- |
| 1 | [从注册表中读取](/batch_script/batch_script_reading_registry.htm)从注册表中读取数据是通过 `REG QUERY` 命令完成的。 |
| 2 | [添加到注册表](/batch_script/batch_script_adding_registry.htm)添加到注册表是通过 `REG ADD` 命令完成的。 |
| 3 | [从注册表中删除](/batch_script/batch_script_deleting_registry.htm)从注册表中删除是通过 `REG DEL` 命令完成的。 |
| 4 | [复制注册表项](/batch_script/batch_script_copying_registry_keys.htm)从注册表复制是通过 `REG COPY` 命令完成的。 |
| 5 | [比较注册表项](/batch_script/batch_script_comparing_registry_keys.htm)比较注册表项是通过 `REG COMPARE` 命令完成的。 |