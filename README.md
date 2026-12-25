# 弹性实拍导演 · Kling Elastic Cinema

给 AI 一句创意，得到一份按时间分镜的中文视频提示词，可用于可灵 Kling 4.5。AI 根据题材选择时长、镜数、景别、运镜和声音。你也可以指定其中任何一项。

```text
$kling-elastic-cinema 拍证件照时，她突然想打喷嚏。
```

这支短片可以用 9 秒、5 个镜头讲完。镜头先对准标准证件照里的微笑，再贴近鼻尖的绒毛。快门抢在喷嚏之前响了，最后让照相亭鼓起来的帘子替她演完这个喷嚏。

换一句创意，拍法也会变。

```text
$kling-elastic-cinema 一颗雨滴里，整座城市慢慢醒来。
```

这次可以用 12 秒的连续微距镜头。让城市的倒影随着雨滴拉长、回弹，最后把焦点移到天边的日出。

[阅读两份完整分镜](examples/storyboards.md)

## 安装到 Codex

在已安装 Git 的电脑上运行以下命令，将技能放到当前用户的技能目录。

```sh
git clone https://github.com/linglong1986/kling-elastic-cinema.git "$HOME/.agents/skills/kling-elastic-cinema"
```

也可以[下载 ZIP](https://github.com/linglong1986/kling-elastic-cinema/archive/refs/heads/main.zip)，解压后将文件夹改名为 `kling-elastic-cinema`，放进 `~/.agents/skills/`。确认 `SKILL.md` 在该文件夹的第一层。只想在一个项目中使用时，改放在该项目的 `.agents/skills/` 下。

打开 Codex，在新对话中输入 `$kling-elastic-cinema` 并附上创意。如果没有发现技能，重启 Codex 后再试。

## 使用方式

- **只有创意**　直接写想看到的画面。AI 会补齐分镜所需的信息。
- **有明确要求**　在创意后加上“竖屏、8 秒、固定机位、没有对白”等条件。
- **有参考图**　上传图片并说明要保留的内容，例如人物外观、产品结构或首帧构图。
- **其他聊天助手**　将 [SKILL.md](SKILL.md) 中的正文作为指令，再发送创意。

将生成的分镜提示词复制到可灵，按所用入口的时长和素材要求设置。技能输出文本，视频渲染由可灵完成。

## 风格如何延续

用真实的材质与光线表现夸张的运动。让近处的物体和远处的主体在同一画面里形成尺度差，让镜头跟随现场的运动，再用形变、惯性、回弹和声音控制节奏。题材可以是喜剧、广告、静物、抒情场景或动作片。故事、人物和镜头顺序随创意重新设计。

摄影规则保存在 [SKILL.md](SKILL.md)，Codex 的展示名称和默认调用语保存在 [agents/openai.yaml](agents/openai.yaml)。示例仅供阅读，技能运行时无需加载。
