# Kibana - 使用 Kibana 创建报告

使用 `Kibana UI` 中的`共享按钮`可以轻松创建报告。

`Kibana` 中的报告有以下两种形式 -

*   `固定链接`
*   `CSV 报告`

## 报告为固定链接

执行`可视化`时，您可以共享相同的内容，如下所示 -

![报告固定链接](img/d3a4c3727c7303c919196a480fd953e1.png)

使用`共享按钮`以`嵌入代码`或`永久链接`的形式与其他人共享`可视化效果`。

如果是`嵌入代码`，您将获得以下选项 -

![嵌入代码](img/7c47800ce115b5fa4e7b7aba17613788.png)

您可以为`快照`或`保存的对象`生成 `iframe` 代码作为`短 url` 或`长 url`。`快照`不会提供最近的数据，用户将能够看到共享链接时保存的数据。稍后所做的任何更改都不会反映出来。

如果是`已保存的对象`，您将获得对该`可视化`所做的最新更改。

`长 url` 的`快照` `IFrame` 代码 -

```
<iframe src="http://localhost:5601/app/kibana#/visualize/edit/87af
cb60-165f-11e9-aaf1-3524d1f04792?embed=true&_g=()&_a=(filters:!(),linked:!f,query:(language:lucene,query:''),
uiState:(),vis:(aggs:!((enabled:!t,id:'1',params:(field:Area),schema:metric,type:max),(enabled:!t,id:'2',p
arams:(field:Country.keyword,missingBucket:!f,missingBucketLabel:Missing,order:desc,orderBy:'1',otherBucket:!
f,otherBucketLabel:Other,size:10),schema:segment,type:terms)),params:(addLegend:!t,addTimeMarker:!f,addToo
ltip:!t,categoryAxes:!((id:CategoryAxis-1,labels:(show:!t,truncate:100),position:bottom,scale:(type:linear),
show:!t,style:(),title:(),type:category)),grid:(categoryLines:!f,style:(color:%23eee)),legendPosition:right,
seriesParams:!((data:(id:'1',label:'Max+Area'),drawLi
nesBetweenPoints:!t,mode:stacked,show:true,showCircles:!t,type:histogram,valueAxis:ValueAxis-1)),times:!(),
type:histogram,valueAxes:!((id:ValueAxis-1,labels:(filter:!f,rotate:0,show:!t,truncate:100),name:LeftAxis-1,
position:left,scale:(mode:normal,type:linear),show:!t,style:(),title:(text:'Max+Area'),type:value))),title:
'countrywise_maxarea+',type:histogram))" height="600" width="800"></iframe>

```

`短网址`的`快照` `Iframe` 代码 -

```
<iframe src="http://localhost:5601/goto/f0a6c852daedcb6b4fa74cce8c2ff6c4?embed=true" height="600" width="800"><iframe>

```

作为`快照`和拍摄网址。

使用`短网址` -

```
http://localhost:5601/goto/f0a6c852daedcb6b4fa74cce8c2ff6c4

```

关闭`短网址`后，链接如下所示 -

```
http://localhost:5601/app/kibana#/visualize/edit/87afcb60-165f-11e9-aaf1-3524d1f04792?_g=()&_a=(filters:!(
),linked:!f,query:(language:lucene,query:''),uiState:(),vis:(aggs:!((enabled:!t,id:'1',params:(field:Area),
schema:metric,type:max),(enabled:!t,id:'2',params:(field:Country.keyword,missingBucket:!f,missingBucketLabel:
Missing,order:desc,orderBy:'1',otherBucket:!f,otherBucketLabel:Other,size:10),schema:segment,type:terms)),
params:(addLegend:!t,addTimeMarker:!f,addTooltip:!t,categoryAxes:!((id:CategoryAxis-1,labels:(show:!t,trun
cate:100),position:bottom,scale:(type:linear),show:!t,style:(),title:(),type:category)),grid:(categoryLine
s:!f,style:(color:%23eee)),legendPosition:right,seriesParams:!((data:(id:'1',label:'Max%20Area'),drawLines
BetweenPoints:!t,mode:stacked,show:true,showCircles:!t,type:histogram,valueAxis:ValueAxis-1)),times:!(),
type:histogram,valueAxes:!((id:ValueAxis-1,labels:(filter:!f,rotate:0,show:!t,truncate:100),name:LeftAxis-1,
position:left,scale:(mode:normal,type:linear),show:!t,style:(),title:(text:'Max%20Area'),type:value))),title:'countrywise_maxarea%20',type:histogram))

```

当您在浏览器中点击上述链接时，您将获得与上图相同的`可视化效果`。上述链接是本地托管的，因此在本地环境之外使用时将不起作用。

## CSV 报告

您可以在 `Kibana` 中获取 `CSV 报告`，其中有数据，主要位于“`发现`”选项卡中。

转到“`发现`”选项卡并获取您想要其数据的任何`索引`。这里我们采用了*`索引：countriesdata-26.12.2018*`。这是`索引`显示的数据 -

![CSV 报告](img/3081dbf53efa6d7453bb140124e5a496.png)

您可以从上面的数据创建`表格数据`，如下所示 -

![CSV 表格数据](img/30b66bec33fb8a0cacd356c6ea07dfde.png)

我们从`可用字段`中选择了字段，并且之前看到的数据被转换为`表格格式`。

您可以在 `CSV 报告`中获取上述数据，如下所示 -

![显示 CSV 报告](img/65214192c22ad3cc97c402bcd25afc80.png)

`共享按钮`具有 `CSV 报告`和`永久链接`的选项。您可以单击 `CSV 报告`并下载该报告。

请注意，要获取保存数据所需的 `CSV 报告`。

![CSV 保存搜索](img/503dd2c754305ede841383accebab703.png)

确认保存并单击`共享按钮`和 `CSV 报告`。您将得到以下显示 -

![CSV显示](img/06f8fa3eb63605646db4a505ad2a2dc8.png)

单击“生成 `CSV`”以获取报告。完成后，它将指示您进入`管理选项卡`。

转到`管理选项卡` → `报告`

![管理选项卡](img/fe4b958046fb7902d419a13980a7afa3.png)

它显示`报告名称`、`创建时间`、`状态`和`操作`。您可以单击上面突出显示的`下载按钮`并获取 `csv` 报告。

我们刚刚下载的 `CSV` 文件如下所示 -

![下载的 CSV 文件](img/aa570329e724a701c48cba5833afdc19.png)