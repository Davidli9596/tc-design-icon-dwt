# 发布新版

1. 在技能源码中更新 `SKILL.md`、样例或更新脚本，递增 `VERSION`（格式为 MAJOR.MINOR.PATCH）。
2. 打包 `tc-design-iocn-dwt-<版本>.zip`。ZIP 内保留 `tc-design-iocn-dwt/` 顶层目录和内部路径，只打包技能文件。
3. 计算 ZIP 的 SHA-256，将版本和校验值写入 `release.json` 的 `version` 和 `sha256`。
4. 在 GitHub 的 `main` 同一次提交中发布 ZIP、清单和对应源码。仓库根目录中的 SVG 采用平铺结构，根目录 `SKILL.md` 的引用也应对应平铺路径。ZIP 内的引用应对应其内部结构。
5. 用低版本的独立安装目录运行 `python3 update.py`，确认安装成功，然后再运行一次，确认只检查版本。
