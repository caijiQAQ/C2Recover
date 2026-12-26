# C2Recover

从经典 Construct 2 的 HTML5 导出重建可编辑的 `.caproj` 目录工程和 `.capx` 单文件工程。可使用 Windows 图形界面、命令行批量处理，或在 Codex 中使用 [c2-project-recovery Skill](skills/c2-project-recovery/SKILL.md)。

## 从源码运行

需要 Python 3.10 或更高版本和 Pillow。图形界面还需要 Tk。以下 PowerShell 命令从仓库根目录执行。

~~~powershell
python -m pip install -r requirements.txt
python -X utf8 src/main.py
~~~

选择导出目录后，先点“仅分析”检查缺图、引用表和扩展依赖，再点“开始恢复”。请保留原导出中的图片、音频、数据文件以及对应的 `objrefs.js` 或 `c2runtime.js`。每次导出都有自己的引用表。

## 命令行

~~~powershell
python -X utf8 src/main.py ./www --inspect -o ./results
python -X utf8 src/main.py ./www ./OtherGame.zip --zip -o ./results
python -X utf8 src/main.py --help
~~~

把示例路径替换成自己的目录、`data.js`、`data.json`、导出 ZIP 或 ZIP 格式的 `.nw` 文件。每个输入使用独立的时间目录。打开 `恢复报告.txt` 查看结果，自动化流程可读取 `report.json`。`--zip` 另生成包含目录工程和报告的分享包，Skill 和程序不随工程打包。

| 选项 | 用途 |
| --- | --- |
| `--reference` | 用同源 CAPROJ 或 CAPX 按 SID 补充名称 |
| `--refs` | 指定同一次导出的引用表 |
| `--addons`、`--mapping` | 补充扩展定义或手工映射，详见 [Mapping.md](Mapping.md) |
| `--no-guards` | 保留原始 Function.Param 表达式，关闭默认的缺参保护 |

## Codex Skill

将 [skills/c2-project-recovery](skills/c2-project-recovery) 整个目录复制到本机的 Codex 技能目录，默认路径为 `~/.codex/skills/c2-project-recovery`。已安装同名版本时请先核对本地改动。Skill 带有独立脚本和参考文档，恢复脚本使用上面的 Python 依赖。

示例请求

> 用 $c2-project-recovery 分析 ./www，恢复可编辑工程，核对事件与资源并生成 CAPX。

## 测试与 Windows 构建

~~~powershell
python -B -X utf8 -m unittest discover -s tests -v
python -m pip install pyinstaller
.\build.ps1
~~~

构建成功后，仓库根目录会生成 `C2Recover.exe`。可将一个或多个导出拖到程序图标上。更多操作见 [使用说明](使用说明.txt)。

## 恢复范围

原始名称、注释、禁用事件和动态引用可能在导出时丢失。内置映射仅描述组件接口，第三方扩展需要另行安装。结构校验通过后，仍需用匹配版本的 Construct 2 预览输入、音频、回调等关键路径。请只处理你有权恢复的项目。
