# 发布新版

递增技能内的 VERSION。制作包含 tc-design-iocn-dwt/ 顶层目录的 ZIP，保留 SKILL.md、VERSION、update.py 和 assets/ 下的 SVG。计算 ZIP 的 SHA-256，把 version 和 sha256 写入 release-v2.json，与同名版本 ZIP、VERSION 和根目录技能说明一同提交到 main。

release.json 固定指向 1.1.1 过渡包，供旧客户端切换到新版清单。后续版本只更新 release-v2.json。空状态 SVG 随 ZIP 交付，仓库根目录中已有的小图标样例仍可直接预览。发布后从旧版安装目录运行更新，检查版本和素材。
