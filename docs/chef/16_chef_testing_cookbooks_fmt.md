# 厨师 - 测试食谱

如果食谱直接部署并在生产服务器上运行，则食谱在生产中很有可能崩溃。防止这种情况发生的最佳方法是在设置环境中测试说明书。

以下是测试步骤。

### 步骤 1
使用以下命令安装说明书。

```
vipin@laptop:~/chef-repo $ knife cookbook site install <cookbook name>
```

### 步骤 2
在工作菜谱上运行`knife cookbook test`命令。

```
vipin@laptop:~/chef-repo $ knife cookbook test VTest  
checking ntp 
Running syntax check on ntp 
Validating ruby files 
Validating templates
```

### 步骤 3
破坏食谱中的某些内容并再次测试。

```
vipin@laptop:~/chef-repo $ subl cookbooks/VTest/recipes/default.rb 
... 
[ node['ntp']['varlibdir'] 
node['ntp']['statsdir'] ].each do |ntpdir| 
   directory ntpdir do 
      owner node['ntp']['var_owner'] 
      group node['ntp']['var_group'] 
      mode 0755 
   end 
end
```

### 步骤 4
再次运行`knife test`命令。

```
vipin@laptop:~/chef-repo $ knife cookbook test ntp 
checking ntp 
Running syntax check on ntp 
Validating ruby files 
FATAL: Cookbook file recipes/default.rb has a ruby syntax error: 
FATAL: cookbooks/ntp/recipes/default.rb:25: syntax error, 
unexpected tIDENTIFIER, expecting ']' 
FATAL: node['ntp']['statsdir'] ].each do |ntpdir| 
FATAL: ^ 
FATAL: cookbooks/ntp/recipes/default.rb:25: syntax error, 
unexpected ']', expecting $end 
FATAL: node['ntp']['statsdir'] ].each do |ntpdir| 
FATAL:
```

## 工作方式

`knife cookbook test`对说明书中的所有Ruby文件以及所有ERB模板执行Ruby语法检查。它循环遍历Ruby文件并对每个文件运行`ruby -c`。`ruby -c`检查脚本的语法并退出而不运行它。

在检查完所有Ruby文件后，`knife cookbook test`将检查所有ERB模板和管道，即由`-x`到`ruby -c`创建的冗余版本。

## 局限性

`knife cookbook test`仅对Ruby文件和ERB模板进行简单的语法检查。我们可以使用ChefSpec和测试厨房进行全面测试。