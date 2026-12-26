---
name: c2-project-recovery
description: 从本地 Construct 2（C2）HTML5 导出、www/data.js、c2runtime.js 或残存的 CAPX/CAPROJ 恢复可编辑工程。用于重建事件与资源、补齐缺失的插件与行为、生成配套扩展包、定位预览参数错误并核验 C2 工程。仅有 Construct 3 文件或普通网页调试时不适用。
---

# 恢复 Construct 2 工程

先确定交付目标。用户只需要打包时，优先使用其最后编辑的工程，核对同名备份、临时构建与主工程之间的实际差异。恢复脚本可能会覆盖编辑器中另存的内容。把重建结果放在新目录，确认差异后再更新用户指定的副本。

## 选择入口

- 已有 `.caproj`、`.capx` 或包含工程的 ZIP 时，从下方的 `check` 开始。只修复证据明确的缺失项，保留用户新增的事件、变量和资源。
- 只有 HTML5 导出时，先运行随附的 `c2_recover.py --inspect`。核对每份导出自己的引用表、对象、布局、缺图和插件清单。分析通过后使用同一脚本生成工程，再比较并预览。支持文件夹、data.js、data.json、ZIP 和 ZIP 格式的 .nw。
- 搜索当前工作区已有的转换器、匹配版本的 C2 示例 CAPX、SDK 元数据和备份。核对其适配条件和输出路径。仅在源文件与适配版本一致时运行项目专用脚本。若输入是另一版本，先依据其加载代码更新映射。
- 缺少第三方组件时，保留同次导出的 `c2runtime.js` 和依赖文件。默认静态核对可识别的插件、行为和效果，正式恢复时单独输出 `-Addons.zip`。用户已有匹配版本时用 `--addons` 读取组件目录、.c2addon、edittime.js、扩展 ZIP 或效果 XML。读取定义不会安装组件。可用 ID、覆盖顺序和缺项诊断见 [映射文件](references/mapping.md)。超出支持范围时依照 [格式说明](references/format.md) 核对导出结构和接口，避免把单个项目的引用下标或资源写入通用脚本。
- 遇到打开失败、对话卡住、音频 404 或函数越界时，阅读 [预览与回归](references/preview.md)。把有意修正的行为与原始数据中已存在的问题分开记录。

## 使用随附工具

以下命令把 `$S` 解析为本技能目录，示例中的路径替换为任务中的实际路径。使用 Python 3.10 或以上版本。检查脚本仅需标准库，恢复脚本还需要 Pillow 9.1 或以上版本。

```powershell
$S = Join-Path $(if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME '.codex' }) 'skills/c2-project-recovery'
$check = Join-Path $S 'scripts/c2_check.py'
$recover = Join-Path $S 'scripts/c2_recover.py'
python -B -X utf8 $recover './www' --inspect --output './stage'
python -B -X utf8 $recover './www' --zip --output './stage'
python -X utf8 $check inspect './www'
python -X utf8 $check check './stage/Game/Game.caproj' --source './www/data.js'
python -X utf8 $check pack './stage/Game/Game.caproj' './stage/Game.capx' --source './www/data.js'
python -X utf8 $check check './stage/Delivery.zip' --source './www/data.js'
```

- `c2_recover.py` 每次新建时间目录，打印实际路径。用该目录替换示例中的占位路径。读取恢复报告，检查未解析的引用、推断名称、另装组件与保护过的函数。需要严格保留表达式时用 `--no-guards`。`--reference` 可指定同源工程补齐名称，`--refs` 可指定同一导出的引用表。若有多份输入，可在同一命令传入多个路径，逐份核验。
- 检查 `report.json` 中的 `addon_pack.missing` 和 `addon_pack.archive`。工程通过校验时仍可能有需另装的组件。仅分析或指定 `--no-addon-pack` 时不写扩展包。只在本机处理可信的第三方运行代码，不要直接执行输入脚本或覆盖用户已安装的插件。
- `c2_check.py inspect` 适用于经典 C2 JSON 数组。引用表无法识别时会显示索引。缺失图片会列在 `missing_images`，查看该字段后再决定能否继续。
- `check` 接收工程文件、仅一个主工程的目录、CAPX 或包含一个主工程的 ZIP。它检查结构、引用、变量、动画和压缩包，`review` 给出待核对线索。它不运行游戏，也不会检出所有动态回调或插件差异。
- `--source` 适合核对重建稿。它比对布局实例初值、事件变量的名称、类型、作用域、初值和标记，以及各类事件标识。对照 `source_events` 和 `project_events` 的统计，检查 `additional_sids`、`moved_events` 和 `disabled_actions` 的具体位置。标识匹配无法证明执行顺序、表达式和插件行为相同。用户已修改布局或旧工程缺少标识时，先做无源检查。
- `pack` 从已恢复的工程生成新的 CAPX，保留主工程引用的文件并回读校验。它不执行导出到工程的转换。对特殊插件另查运行时动态引用和未登记的旁置文件，保留源副本。

## 交付标准

1. 确认恢复稿可解析，记录对象、布局、事件表、动作、资源、变量和值的匹配情况。缺少的第三方组件按 ID 列出。可以生成名称映射表标明 SID 匹配、图片推断与索引占位。
2. 有扩展包时核验 manifest.json 的文件清单和 SHA-256，对照实际使用的动作、条件、参数顺序和选项范围。可将扩展包作为 --addons 重新恢复到空目录，逐成员对比 CAPX。能安全使用编辑器时用独立副本验证打开和预览，至少走一次包含输入、音效或回调的关键路径。仅完成静态校验或模拟时，明确说明验证范围。
3. CAPX 根目录直接放 `.caproj`。面向用户的 ZIP 可包含工程目录、所需的本地扩展和简短打开说明。按用户偏好选择工程目录或 CAPX，避免把两份相同素材重复装进 ZIP。排除编辑器、许可证、用户配置、缓存、备份、技能和无关脚本。
4. 重新解压 ZIP 到空目录，对照文件清单及内容，确认路径大小写、非 ASCII 名称和相对引用。给出可点击的文件路径、打开入口、依赖、已验证范围以及无法从导出物推回的部分。
