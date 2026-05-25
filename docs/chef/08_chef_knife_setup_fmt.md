# 厨师 - 刀具设置

---

`Knife` 是 `Chef` 的命令行工具，用于与 `Chef` 服务器交互。人们用它来上传食谱和管理 `Chef` 的其他方面。它提供了本地计算机上的 `chefDK`（Repo）和 `Chef` 服务器之间的接口。它有助于管理：

*   `Chef` 节点
*   食谱
*   食谱
*   环境
*   云资源
*   云配置
*   在 `Chef` 节点上的 `Chef` 客户端上安装

`Knife` 提供了一组命令来管理 `Chef` 基础设施。

## 引导命令

*   `Knife Bootstrap [SSH_USER@]FQDN（选项）`

## 客户端命令

*   `Knife client bulk delete 正则表达式（选项）`
*   `Knife client create CLIENTNAME（选项）`
*   `Knife client delete CLIENT（选项）`
*   `Knife client edit CLIENT（选项）`
*   用法：`C:/opscode/chef/bin/knife（选项）`
*   `Knife client key delete CLIENT KEYNAME（选项）`
*   `Knife client key edit CLIENT KEYNAME（选项）`
*   `Knife client key list CLIENT（选项）`
*   `Knife client key show CLIENT KEYNAME（选项）`
*   `knife client list（选项）`
*   `Knife client reindex CLIENT（选项）`
*   `knife client show CLIENT（选项）`

## 配置命令

*   `knife configure（选项）`
*   `Knife configure client directory`

## 食谱命令

*   `Knife cookbook bulk delete 正则表达式（选项）`
*   `knife cookbook create COOKBOOK（选项）`
*   `knife cookbook delete COOKBOOK 版本（选项）`
*   `knife cookbook download COOKBOOK [版本]（选项）`
*   `knife cookbook list（选项）`
*   `knife cookbook metadata COOKBOOK（选项）`
*   `knife cookbook metadata from file（选项）`
*   `knife cookbook show COOKBOOK [版本] [部分] [文件名]（选项）`
*   `knife cookbook test [COOKBOOKS...]（选项）`
*   `knife cookbook upload [COOKBOOKS...]（选项）`

## 食谱网站命令

*   `knife cookbook site download COOKBOOK [版本]（选项）`
*   `Knife Cookbook site install COOKBOOK [版本]（选项）`
*   `knife cookbook site list（选项）`
*   `knife cookbook site search 查询（选项）`
*   `knife cookbook site share COOKBOOK [类别]（选项）`
*   `knife cookbook site show COOKBOOK [版本]（选项）`
*   `Knife cookbook site unshare COOKBOOK`

## 数据包命令

*   `knife data bag create BAG [ITEM]（选项）`
*   `knife data bag delete BAG [ITEM]（选项）`
*   `knife data bag edit BAG ITEM（选项）`
*   `knife data bag from file BAG FILE|FOLDER [FILE|FOLDER..]（选项）`
*   `knife data bag list（选项）`
*   `knife data bag show BAG [ITEM]（选项）`

## 环境命令

*   `knife environment compare [ENVIRONMENT..]（选项）`
*   `knife environment create ENVIRONMENT（选项）`
*   `Knife environment delete ENVIRONMENT（选项）`
*   `knife environment edit ENVIRONMENT（选项）`
*   `knife environment from file FILE [FILE..]（选项）`
*   `knife environment list（选项）`
*   `knife environment show ENVIRONMENT（选项）`

## 执行命令

*   `Knife exec [脚本]（选项）`

## 帮助命令

*   `knife help [列表|主题]`

## 索引命令

*   `knife index rebuild（选项）`

## 节点命令

*   `Knife node bulk delete REGEX（选项）`
*   `Knife node create NODE（选项）`
*   `Knife node delete NODE（选项）`
*   `Knife node edit NODE（选项）`
*   `Knife node environment set NODE ENVIRONMENT`
*   `knife node from file FILE（选项）`
*   `knife node list（选项）`
*   `Knife node run_list add [NODE] [ENTRY[,ENTRY]]（选项）`
*   `Knife node run_list remove [NODE] [ENTRY[,ENTRY]]（选项）`
*   `Knife node run_list set NODE ENTRIES（选项）`
*   `knife node show NODE（选项）`

## OSC命令

*   `Knife osc_user create 用户（选项）`
*   `Knife osc_user delete 用户（选项）`
*   `Knife osc_user edit 用户（选项）`
*   `Knife osc_user list（选项）`
*   `Knife osc_user reindex 用户（选项）`
*   `Knife osc_user show 用户（选项）`

## 基于路径的命令

*   `knife delete [PATTERN1 ... PATTERNn]`
*   `knife deps PATTERN1 [PATTERNn]`
*   `knife diff 模式`
*   `knife download 图案`
*   `knife edit [PATTERN1 ... PATTERNn]`
*   `knife list [-dfR1p] [PATTERN1 ... PATTERNn]`
*   `knife show [PATTERN1 ... PATTERNn]`
*   `knife upload 图案`
*   `knife xargs [命令]`

## 原始命令

*   `knife raw REQUEST_PATH`

## 配方命令

*   `knife recipe list [图案]`

## 角色命令

*   `knife role bulk delete REGEX（选项）`
*   `knife role create ROLE（选项）`
*   `knife role delete ROLE（选项）`
*   `knife role edit ROLE（选项）`
*   `knife role env_run_list add [ROLE] [ENVIRONMENT] [ENTRY[,ENTRY]]（选项）`
*   `knife role env_run_list clear [角色] [环境]`
*   `knife role env_run_list remove [角色] [环境] [条目]`
*   `knife role env_run_list replace [ROLE] [ENVIRONMENT] [OLD_ENTRY] [NEW_ENTRY]`
*   `knife role env_run_list set [角色] [环境] [条目]`
*   `knife role from file FILE [FILE..]（选项）`
*   `knife role list（选项）`
*   `knife role run_list add [ROLE] [ENTRY[,ENTRY]]（选项）`
*   `knife role run_list clear [ROLE]`
*   `knife role run_list remove [ROLE] [ENTRY]`
*   `knife role run_list replace [ROLE] [OLD_ENTRY] [NEW_ENTRY]`
*   `knife role run_list set [ROLE] [ENTRIES]`
*   `knife role show ROLE（选项）`

## 服务命令

*   `knife serve（选项）`

## SSH 命令

*   `Knife ssh 查询命令（选项）`

## SSL 命令

*   `Knife ssl check [URL]（选项）`
*   `Knife ssl fetch [URL]（选项）`

## 状态命令

*   `knife status 查询（选项）`

## 标签命令

*   `knife tag create 节点 标签...`
*   `knife tag delete 节点 标签...`
*   `knife tag list 节点`

## 用户命令

*   `Knife user create USERNAME DISPLAY_NAME FIRST_NAME LAST_NAME 电子邮件 密码（选项）`
*   `Knife user delete USER（选项）`
*   `knife user edit USER（选项）`
*   `Knife user key create 用户（选项）`
*   `Knife user key delete USER KEYNAME（选项）`
*   `Knife user key edit USER KEYNAME（选项）`
*   `knife user key list USER（选项）`
*   `Knife user key show USER KEYNAME（选项）`
*   `knife user list（选项）`
*   `Knife user reindex USER（选项）`
*   `knife user show USER（选项）`

## 刀具设置

为了设置 `Knife`，需要移动到`.chef`目录并在 `Chef` 存储库中创建一个`Knife.rb`，它告诉 `Knife` 有关配置详细信息。这将有一些细节。

```
current_dir = File.dirname(__FILE__) 
log_level                :info 
log_location             STDOUT 
node_name                'node_name' 
client_key               "#{current_dir}/USER.pem" 
validation_client_name   'ORG_NAME-validator' 
validation_key           "#{current_dir}/ORGANIZATION-validator.pem" 
chef_server_url          'https://api.chef.io/organizations/ORG_NAME' 
cache_type               'BasicFile' 
cache_options( :path =>  "#{ENV['HOME']}/.chef/checksums" ) 
cookbook_path            ["#{current_dir}/../cookbooks"] 
```

在上面的代码中，我们使用托管的 `Chef` 服务器，它使用以下两个密钥。

```
validation_client_name   'ORG_NAME-validator' 
validation_key           "#{current_dir}/ORGANIZATION-validator.pem" 
```

在这里，`knife.rb`告诉`knife`要使用哪个组织以及在哪里可以找到私钥。它告诉 `Knife` 在哪里可以找到用户的私钥。

```
client_key               "#{current_dir}/USER.pem" 
```

下面的代码行告诉 `Knife` 我们正在使用托管服务器。

```
chef_server_url        'https://api.chef.io/organizations/ORG_NAME' 
```

使用 `Knife.rb` 文件，验证器 `Knife` 现在可以连接到您组织的托管 `Opscode`。