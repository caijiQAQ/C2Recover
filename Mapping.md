# C2 Recover 的映射文件

## 引用表

引用表是某一次导出的专属下标表。相同插件在不同导出中的顺序可能不同。首先使用游戏目录里的 objrefs.js 或 c2runtime.js。可通过高级选项「指定引用表」或命令行 --refs 传入同一导出的引用表文件。JSON 示例见下方。

~~~json
[
  "Text",
  "System.cnds.OnLayoutStart",
  "Text.acts.SetText",
  "System.exps.uppercase"
]
~~~

正常分析可生成 references.json。若引用表缺失，references-needed.json 会列出每个下标的类别、首次使用位置和使用次数。保留原下标，在 refs 数组内补齐有依据的成员名后，可以直接把整个文件作为输入。一个项目的引用表不应跨游戏复用。若对象索引与插件、行为、条件或动作的类型不一致，先核对引用表。

## 插件、行为和效果

优先选择可信的现有扩展目录、.c2addon 或效果 XML。程序静态读取声明，跳过运行时代码。组件中用循环、变量或复杂表达式动态生成的声明可能需要手工描述。在高级选项中选择「扩展映射 JSON」或用 --mapping 指定。下列示例说明结构，数字仅用于示例。

~~~json
{
  "plugins": {
    "MyLabel": {
      "name": "My Label",
      "author": "Local",
      "version": "1.0",
      "type": "world",
      "props": [[2, "Text"], [5, "Initial visibility", ["Visible", "Invisible"]]],
      "cnds": {"IsReady": [0, "Is ready", []]},
      "acts": {"SetText": [1, "Set text", [[0, "Text"]]]},
      "exps": ["Text"]
    }
  },
  "behaviors": {},
  "effects": {"examplefx": {"name": "Example", "author": "Local", "params": ["Amount"]}}
}
~~~

- 键是组件的真实 ID。cnds 和 acts 按运行时脚本名映射到编辑器 ID、界面名称、参数列表。按导出顺序列出参数，每项是编辑器参数 ID 和名称。参数 ID 可能不连续。
- props 按属性面板顺序排列。0 为整数，1 为小数，2 为文本，3 为颜色，4 为字体，5 为选项，7 为分组。链接属性不消耗数据，分组只写空标签。
- behaviors 采用与 plugins 一样的声明格式。effects 的 params 数组按编辑器中的参数名称及顺序填写。
- 新映射与已有条目按 ID 合并，条件和动作可以按名称增补，其余数组整体替换。手动映射优先于扩展目录和内置定义。
- system 和 common 可分别填写 cnds、acts 字典，键是脚本名，值是已经核实的负数编辑器 ID，或与插件相同的完整三元组。可参考源码 src/events.py。只在确认对应版本的真实编号时填写。
- 映射文件只描述组件接口。它无法代替插件的运行时代码和编辑器实现。工具不会将输入扩展自动安装到 C2，也不会把本机组件目录复制进分享包。

## 源码与回归测试

Windows 可直接使用独立 EXE。若使用源码，在源码目录下准备 Python 3.10 或以上与 Pillow 9.1 或以上版本。GUI 还需要 Tk。Python 入口在 src/main.py。

~~~powershell
python -B -X utf8 src/main.py ./www --inspect
python -B -X utf8 src/main.py ./www --zip --output ./results
python -B -X utf8 -m unittest discover -s tests -v
~~~

构建 EXE 需要支持当前 Python 的 PyInstaller。在 Windows 运行 build.ps1。src/catalog.json 已随源码提供，普通运行和构建都不需要本机 SDK。tests/examples.py 会在指定的空目录里生成小型测试输入，只包含还原所需的简化数据。它们不能作为独立游戏运行。
