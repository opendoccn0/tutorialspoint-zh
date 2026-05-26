# Puppet - 资源抽象层

在 Puppet 中，资源抽象层 (RAL) 可以被视为整个基础设施和 Puppet 设置工作的核心概念化模型。在RAL中，每个字母都有其自己的重要含义，定义如下。

## 资源[R]

资源可以被视为用于对 Puppet 中的任何配置进行建模的所有资源。它们基本上是 Puppet 中默认存在的内置资源。它们可以被视为属于预定义资源类型的一组资源。它们类似于任何其他编程语言中的 OOP 概念，其中对象是类的实例。在 Puppet 中，其资源是资源类型的实例。

## 抽象[A]

抽象可以被视为一个关键特性，其中资源的定义独立于目标操作系统。换句话说，在编写任何清单文件时，用户无需担心目标机器或该特定机器上存在的操作系统。抽象而言，资源提供了有关 Puppet 代理上需要存在的内容的足够信息。

Puppet 将负责幕后发生的所有功能或魔法。无论资源和操作系统如何，Puppet 都会负责在目标机器上实现配置，其中用户无需担心 Puppet 在幕后如何执行。

抽象地说，Puppet 将资源与其实现分离。此平台特定配置来自提供商。我们可以使用多个子命令及其提供者。

## 层数[L]

人们可以根据资源集合定义一整套机器设置和配置，并且可以通过 Puppet 的 CLI 界面进行查看和管理。

## 用户资源类型示例

```
[root@puppetmaster ~]# puppet describe user --providers 
user 
==== 
Manage users.
This type is mostly built to manage systemusers, 
so it is lacking some features useful for managing normalusers. 
This resource type uses the prescribed native tools for 
creating groups and generally uses POSIX APIs for retrieving informationabout them.
It does not directly modify '/etc/passwd' or anything.

- `comment` 
   A description of the user.  Generally the user's full name.

- `ensure` 
   The basic state that the object should be in. 
   Valid values are 'present', 'absent', 'role'.

- `expiry` 
   The expiry date for this user. 
   Must be provided in a zero-padded YYYY-MM-DD format --- e.g. 2010-02-19\. 
   If you want to make sure the user account does never expire, 
   you can pass the special value 'absent'. 
   Valid values are 'absent'. 
   Values can match '/^\d{4}-\d{2}-\d{2}$/'. 
   Requires features manages_expiry.

- `forcelocal` 
   Forces the management of local accounts when accounts are also 
   being managed by some other NSS 
   Valid values are 'true', 'false', 'yes', 'no'. 
   Requires features libuser.

- `gid` 
   The user's primary group.  Can be specified numerically or by name. 
   This attribute is not supported on Windows systems; use the ‘groups’ 
   attribute instead. (On Windows, designating a primary group is only 
   meaningful for domain accounts, which Puppet does not currently manage.)

- `groups` 
   The groups to which the user belongs. The primary group should 
   not be listed, and groups should be identified by name rather than by 
   GID. Multiple groups should be specified as an array.

- `home` 
   The home directory of the user.  The directory must be created 
   separately and is not currently checked for existence.

- `ia_load_module`
   The name of the I&A module to use to manage this user. 
   Requires features manages_aix_lam.

- `iterations` 
   This is the number of iterations of a chained computation of the 
   password hash (http://en.wikipedia.org/wiki/PBKDF2).  
   This parameter is used in OS X. 
   This field is required for managing passwords on OS X >= 10.8\.

- `key_membership` 
   Whether specified key/value pairs should be considered the 
   `complete list` ('inclusive') or the `minimum list` ('minimum') of 
   the user's attributes. Defaults to 'minimum'. 
   Valid values are 'inclusive', 'minimum'.

- `keys` 
   Specify user attributes in an array of key = value pairs. 
   Requires features manages_solaris_rbac.

- `managehome` 
   Whether to manage the home directory when managing the user. 
   This will create the home directory when 'ensure => present', and 
   delete the home directory when ‘ensure => absent’. Defaults to ‘false’. 
   Valid values are ‘true’, ‘false’, ‘yes’, ‘no’.

- `membership` 
   Whether specified groups should be considered the `complete list` 
   (‘inclusive’) or the `minimum list` (‘minimum’) of groups to which 
   the user belongs. Defaults to ‘minimum’. 
   Valid values are ‘inclusive’, ‘minimum’.

- `name` 
   The user name. While naming limitations vary by operating system, 
   it is advisable to restrict names to the lowest common denominator.

- `password` 
   The user's password, in whatever encrypted format the local system requires. 
   * Most modern Unix-like systems use salted SHA1 password hashes. You can use 
      Puppet's built-in ‘sha1’ function to generate a hash from a password. 
   * Mac OS X 10.5 and 10.6 also use salted SHA1 hashes. 
   * Mac OS X 10.7 (Lion) uses salted SHA512 hashes. 
   The Puppet Labs [stdlib][] module contains a ‘str2saltedsha512’ 
   function which can generate password hashes for Lion. 
   * Mac OS X 10.8 and higher use salted SHA512 PBKDF2 hashes. 
   When managing passwords on these systems the salt and iterations properties 
   need to be specified as well as the password. 
   [stdlib]: https://github.com/puppetlabs/puppetlabs-stdlib/ 
   Be sure to enclose any value that includes a dollar sign ($) in single 
   quotes (') to avoid accidental variable interpolation. 
   Requires features manages_passwords.

- `password_max_age` 
   The maximum number of days a password may be used before it must be changed. 
Requires features manages_password_age.

- `password_min_age` 
   The minimum number of days a password must be used before it may be changed. 
Requires features manages_password_age.

- `profile_membership` 
   Whether specified roles should be treated as the `complete list` 
   (‘inclusive’) or the `minimum list` (‘minimum’) of roles 
   of which the user is a member. Defaults to ‘minimum’. 
   Valid values are ‘inclusive’, ‘minimum’.

- `profiles` 
   The profiles the user has.  Multiple profiles should be 
   specified as an array. 
Requires features manages_solaris_rbac.

- `project` 
   The name of the project associated with a user. 
   Requires features manages_solaris_rbac.

- `purge_ssh_keys` 
   Purge ssh keys authorized for the user 
   if they are not managed via ssh_authorized_keys. 
   When true, looks for keys in .ssh/authorized_keys in the user's home directory. 
   Possible values are true, false, or an array of 
   paths to file to search for authorized keys. 
   If a path starts with ~ or %h, this token is replaced with the user's home directory. 
   Valid values are ‘true’, ‘false’.

- `role_membership` 
   Whether specified roles should be considered the `complete list` 
   (‘inclusive’) or the `minimum list` (‘minimum’) of roles the user has. 
   Defaults to ‘minimum’. 
Valid values are ‘inclusive’, ‘minimum’.

- `roles` 
   The roles the user has.  Multiple roles should be 
   specified as an array. 
Requires features manages_solaris_rbac.

- `salt` 
   This is the 32 byte salt used to generate the PBKDF2 password used in 
   OS X. This field is required for managing passwords on OS X >= 10.8\. 
   Requires features manages_password_salt.

- `shell` 
   The user's login shell.  The shell must exist and be 
   executable. 
   This attribute cannot be managed on Windows systems. 
   Requires features manages_shell.

- `system` 
   Whether the user is a system user, according to the OS's criteria; 
   on most platforms, a UID less than or equal to 500 indicates a system 
   user. Defaults to ‘false’. 
   Valid values are ‘true’, ‘false’, ‘yes’, ‘no’.

- `uid` 
   The user ID; must be specified numerically. If no user ID is 
   specified when creating a new user, then one will be chosen 
   automatically. This will likely result in the same user having 
   different UIDs on different systems, which is not recommended. 
   This is especially noteworthy when managing the same user on both Darwin and 
   other platforms, since Puppet does UID generation on Darwin, but 
   the underlying tools do so on other platforms. 
   On Windows, this property is read-only and will return the user's 
   security identifier (SID).

Providers

### 用户管理提供者

#### `aix`
AIX 的用户管理。
*   必需的二进制文件：`/bin/chpasswd`、`/usr/bin/chuser`、`/usr/bin/mkuser`、`/usr/sbin/lsgroup`、`/usr/sbin/lsuser`、`/usr/sbin/rmuser`。
*   当 `operatingsystem` == `aix` 时为默认提供者。
*   支持的功能：`manages_aix_lam`、`manages_expiry`、`manages_homedir`、`manages_password_age`、`manages_passwords`、`manages_shell`。

#### `directoryservice`
OS X 上的用户管理。
*   必需的二进制文件：`/usr/bin/dscacheutil`、`/usr/bin/dscl`、`/usr/bin/dsimport`、`/usr/bin/plutil`、`/usr/bin/uuidgen`。
*   当 `operatingsystem` == `darwin` 时为默认提供者。
*   支持的功能：`manages_password_salt`、`manages_passwords`、`manages_shell`。

#### `hpuxuseradd`
HP-UX 的用户管理。此提供者使用 HP-UX 特殊的 `usermod` 二进制文件中未记录的 `-F` 开关，以解决其标准 `usermod` 无法在用户登录时进行更改的问题。
*   必需的二进制文件：`/usr/sam/lbin/useradd.sam`、`/usr/sam/lbin/userdel.sam`、`/usr/sam/lbin/usermod.sam`。
*   当 `operatingsystem` == `hp-ux` 时为默认提供者。
*   支持的功能：`allows_duplicates`、`manages_homedir`、`manages_passwords`。

#### `ldap`
通过 LDAP 进行用户管理。
此提供者要求您在 `puppet.conf` 中为所有 LDAP 相关设置（包括 `ldapbase`）设置有效值。
为了使您的客户端能够写入 LDAP，您几乎肯定需要为 `ldapuser` 和 `ldappassword` 设置值。
*   支持的功能：`manages_passwords`、`manages_shell`。

#### `pw`
在 FreeBSD 和 DragonFly BSD 上通过 `pw` 进行用户管理。
*   必需的二进制文件：`pw`。
*   当 `operatingsystem` == `freebsd, dragonfly` 时为默认提供者。
*   支持的功能：`allows_duplicates`、`manages_expiry`、`manages_homedir`、`manages_passwords`、`manages_shell`。

#### `user_role_add`
在 Solaris 上通过 `useradd` 和 `roleadd` 进行用户和角色管理。
*   必需的二进制文件：`passwd`、`roleadd`、`roledel`、`rolemod`、`useradd`、`userdel`、`usermod`。
*   当 `osfamily` == `solaris` 时为默认提供者。
*   支持的功能：`allows_duplicates`、`manages_homedir`、`manages_password_age`、`manages_passwords`、`manages_solaris_rbac`。

#### `useradd`
通过 `useradd` 及其类似工具进行用户管理。请注意，如果您希望管理用户密码，则需要安装 Ruby 的影子密码库（通常称为 `ruby-libshadow`）。
*   必需的二进制文件：`chage`、`luseradd`、`useradd`、`userdel`、`usermod`。
*   支持的功能：`allows_duplicates`、`libuser`、`manages_expiry`、`manages_homedir`、`manages_password_age`、`manages_passwords`、`manages_shell`、`system_users`。

#### `windows_adsi`
Windows 的本地用户管理。
*   当 `operatingsystem` == `windows` 时为默认提供者。
*   支持的功能：`manages_homedir`、`manages_passwords`。

### 测试资源

在 Puppet 中，测试一个资源直接意味着需要先申请自己想要使用的资源来配置目标节点，从而使机器的状态发生相应的变化。

为了进行测试，我们将在本地应用该资源。因为我们在上面使用 `user = vipin` 预定义了一个资源。应用资源的一种方法是通过 CLI。这可以通过将完整资源重写为单个命令然后将其传递给资源子命令来完成。

```
puppet resource user vipin ensure = present uid = '505' shell = '/bin/bash' home = '/home/vipin'
```

测试所应用的资源。

```
[root@puppetmaster ~]# cat /etc/passwd | grep "vipin"
vipin:x:505:501::/home/vipin:/bin/bash
```

上面的输出显示资源已应用于系统，并且我们创建了一个名为 Vipin 的新用户。建议您自行测试，因为上述所有代码都经过测试并且都是工作代码。