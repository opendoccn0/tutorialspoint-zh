# Apache IVY - 公共存储库

* * *

公共存储库是可使用互联网访问并具有第三方模块的存储库。默认情况下，m2 兼容模式下的 ibiblio 是公共存储库。它也称为 Maven 2 公共存储库。

## 覆盖ivysettings默认值

默认情况下，ivy 的配置位于 ivy.jar 中的 ivysettings.xml 中。

***ivy设置.xml***

```
<ivysettings>
   <settings defaultResolver="default"/>
   <include url="${ivy.default.settings.dir}/ivysettings-public.xml"/>
   <include url="${ivy.default.settings.dir}/ivysettings-shared.xml"/>
   <include url="${ivy.default.settings.dir}/ivysettings-local.xml"/>
   <include url="${ivy.default.settings.dir}/ivysettings-main-chain.xml"/>
   <include url="${ivy.default.settings.dir}/ivysettings-default-chain.xml"/>
</ivysettings>

```

要覆盖公共存储库设置，请更新 ivysettings-public.xml 的内容或在项目的设置文件夹中创建 ivysettings.xml。

***ivy设置.xml***

```
<ivysettings>
   <settings defaultResolver="default"/>
   <include url="http://customserver/ivy/ivysettings-public.xml"/>
   <include url="${ivy.default.settings.dir}/ivysettings-shared.xml"/>
   <include url="${ivy.default.settings.dir}/ivysettings-local.xml"/>
   <include url="${ivy.default.settings.dir}/ivysettings-main-chain.xml"/>
   <include url="${ivy.default.settings.dir}/ivysettings-default-chain.xml"/>
</ivysettings>

```

更新默认的ivysetting-public.xml内容。

***原始-ivysetting-public.xml***

```
<ivysettings>
   <resolvers>
      <ibiblio name="public" m2compatible="true"/>
   </resolvers>
</ivysettings>

```

***更新 - ivysetting-public.xml***

```
<ivysettings>
   <resolvers>
      <filesystem name="public">
         <ivy pattern="/path/to/my/public/rep/[organisation]/[module]/ivy-[revision].xml" />
         <artifact pattern="/path/to/my/public/rep/[organisation]/[module]/[artifact]-[revision].[ext]" />
      </filesystem>
   </resolvers>
</ivysettings>

```