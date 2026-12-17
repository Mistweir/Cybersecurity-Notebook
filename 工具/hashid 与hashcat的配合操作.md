**hashid 与 hashcat 的配合操作（哈希正则匹配和字典比对）**



**hashid 可以根据字符串长度和字符集做正则匹配，推断出哈希的可能性。**

    python hashid.py -m 哈希值

-m    //意思是 hashcat mode ，说明其对应的 Hashcat 模式数字，在回显中显示；



**在分析出可能性后，进入 hashcat ：**

    echo 哈希值>hashes.txt                           //把哈希放进 hashes.txt

    hashcat.exe -m 0 -a 0 hashes.txt example.dict        //用示例字典跑 MD5      

    hashcat.exe -m 0 hashes.txt --show                 //查看结果

-m 0    // MD5 模式（数字表示对应的 hashcat mode ）

-a 0    // 字典模式



如果没结果：换用更大的字典

    hashcat.exe -m 0 -a 0 hashes.txt 路径










