# 发布新版

递增技能内的 VERSION，制作 tc-design-icon-dwt-<版本>.zip。ZIP 内保留 tc-design-icon-dwt/ 顶层目录和 SKILL.md、VERSION、update.py、assets/ 下的 SVG。

计算 ZIP 的 SHA-256，将 version 和 sha256 写入 release-v3.json，与新 ZIP、VERSION 和对应源码一起提交到 main。仓库根目录的已有小图标样例采用平铺结构，根目录 SKILL.md 的引用对应平铺文件；空状态 SVG 随 ZIP 交付。

旧拼写 tc-design-iocn-dwt 的客户端依赖 release.json 或 release-v2.json，保留旧清单和对应 ZIP。release-v2.json 固定到 1.3.1 迁移包。旧用户使用技能时，旧入口自动安装新版并继续代理调用；后续发布只更新 release-v3.json。
