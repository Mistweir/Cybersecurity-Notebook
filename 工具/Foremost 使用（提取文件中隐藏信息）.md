# Foremost Master Windows版

## 简介

`foremost-master-windows版` 是一个CTF（Capture The Flag）竞赛中常用的工具，原为Kali Linux系统自带的工具之一。本仓库提供了该工具的Windows版本，用户无需安装，解压缩后即可直接使用。Foremost是一个强大的文件分离工具，能够帮助用户查看和提取文件中隐藏的信息。

## 使用方法

1. 

   - 打开解压缩后的`foremost-master`文件夹。
   - 进入`binary`文件夹。

2. - 打开命令提示符（cmd）。
   - 输入以下命令：

     ```shell
     foremost.exe -i 需要分离的文件路径
     ```
   - 注意：需要分离的文件必须与`foremost.exe`在同一文件夹下。

3. **查看结果**：

   - 执行命令后，会在`foremost.exe`同一文件夹下生成一个`output`文件夹，里面包含了分离出来的文件。

常用命令
（1）最简单的

    foremost 文件地址


文件地址获取方法：右键文件点击“复制文件地址”，或者按Ctrl+Shift+C



例如：

    foremost   "C:\Users\41299\Desktop\Sleeping_Beauty_3.png" 


输入命令后可以看到目录内多了个文件夹“output” ，这样就成功提取到隐藏文件了

 （2）可放入指定地址

    foremost -i 被提取文件地址 -o 提取后指定地址


例如：（将提取到的文件放入桌面上的output文件夹）

    foremost  -i  "C:\Users\41299\Desktop\Sleeping_Beauty_3.png"  -o   C:\Users\41299\Desktop\output"


注意： 不要把地址输错了

输入命令后桌面会多一个output文件夹， 这样就成功提取到隐藏文件了

四.扩展

    foremost [-v|-V|-h|-T|-Q|-q|-a|-w-d] [-t <type></type>] [-s <blocks></blocks>] [-k <size></size>] [-b <size></size>] [-c <file></file>] [-o <dir></dir>] [-i <file]

-V显示版权信息并退出
-t指定文件类型（如 -t jpeg,pdf ...）
-d开启间接块检测（适用于 UNIX 文件系统）
-i指定输入文件（默认是标准输入）
-a写入所有头部，不执行错误检测（处理损坏文件）
-w只写入审计文件，不将检测到的文件写入磁盘
-o设置输出目录（默认是 output）
-c设置要使用的配置文件（默认是 foremost.conf）
-q启用快速模式，搜索在 512 字节边界上进行
-Q启用安静模式，抑制输出消息
-v详细模式，将所有消息记录到屏幕
————————————————
版权声明：本文为CSDN博主「茫然前行」的原创文章，遵循CC 4.0 BY-SA版权协议，转载请附上原文出处链接及本声明。

---

希望这个工具能帮助你在CTF竞赛中取得更好的成绩！如果有任何问题，请随时联系我们。
