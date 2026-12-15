# Short Drama Agent Harness

**没写过短剧，也能照着模板，从一句故事点子写出第一集。** 这是给中文短剧编剧和制作团队用的开源工作流。你可以自己写，也可以接入自己的 Agent 起草。把企划、分集大纲和正文分开审，确认哪一版才往下走，中途关掉终端也能接着做。

> 阿云以为妈妈又给自己安排相亲，转身想逃。这回要见家长的却是妈妈。

[读完这一场](starter/script.md) · [看十集怎么接](example/beats.json) · [看一场怎么改](example/rewrite.md) · [编剧手册](docs/workflow.md) · [打印审稿单](docs/review-card.md)

## 第一次写，先试一场

```text
# 第三副筷子
## 01 谁相亲
### 01-1 小餐馆｜夜 内
△ 阿云推开门，桌上多了一副筷子。
阿云（停在门口）：今晚还有谁来？
```

`01-1` 是第一集第一场。地点后写时间和内外景。`△` 写镜头看得到的事，括号给演员一个动作、语气或神情。这里用「停在门口」，因为她还没决定要不要进去。读到结尾，再看她什么时候肯坐下。

下载并解压仓库，在有 `drama.py` 的文件夹打开终端。需要 Python 3.10+，不装第三方包。Windows 若找不到 `python`，可换成 `py -3`。**下面两种离线练习都不用模型、网络或 API Key。** 需要新建的目录请用没用过的名字。

```sh
python -I -B -X utf8 drama.py check starter --rules starter/rules.json --strict --out review-first
```

看到「1 场 · 6 句对白」「结构错误 0 · 编辑提醒 0」，就打开 `review-first`：`outline.md` 是企划和分集，`script.md` 是正文，`review.md` 是检查结果。这里检查的是仓库里的虚构练习，不是现场生成新故事。

### 换成自己的点子

把 [starter](starter) 文件夹复制到仓库**上一级**，改名为 `my-story`。用文本编辑器逐个替换内容，保存为 UTF-8：

1. [brief.json](starter/brief.json)：先写一句话（`logline`），如「女儿想躲相亲，结果相亲的是妈妈」。接着填剧名、角色、地点、故事主线和拍摄限制。
2. [beats.json](starter/beats.json)：她想干什么（`want`）？发生了什么变化（`turn`）？停在哪一幕（`hook`）？下一集怎么接，或这场留下什么余味（`next`）？
3. [script.md](starter/script.md)：照上面五行写。剧名、集名、人物和地点要跟前两份文件对得上。检查请用**输入文件夹**，不要拿导出的审稿包反过来检查。

```sh
python -I -B -X utf8 drama.py check ../my-story --rules ../my-story/rules.json
```

试着把副本中的 `阿云（停在门口）：` 改成 `阿云：` 再检查。程序会指出集、场和行号。改回去，确认无误后，在命令末尾加 `--strict --out ../my-delivery` 导出。

想写更多集？调整副本中 `rules.json` 的集纲数和正文数，或用 `python -I -B -X utf8 drama.py init ../my-series` 创建十集集纲、前三集正文的空模板。[格式说明](docs/format.md) 列出了必填项与校验范围。每场人物表、VO / OS 专用排版和 Word 格式要按收稿方要求另做。

## 试试编剧团队怎么审稿

[《今天我穿白衬衫》](example/script.md) 里，新娘穿不进婚纱，姐姐付了两千块加急费。改衣师傅只松了三道暗扣，婚纱就合身了。等新娘坐下，姐姐才看见裙摆里绣着自己的名字。

```sh
python -I -B -X utf8 harness.py start demo-run --adapter fixture
python -I -B -X utf8 harness.py step demo-run
```

这里的 `fixture` 会按顺序拿出预写的三份材料。打开输出指定的 `demo-run/attempts/` 文件，按[审稿单](docs/review-card.md)逐项看：

| 阶段 | 程序查什么 | 你来判断 |
|---|---|---|
| 企划 | 角色、地点、主线、拍摄限制是否填了 | 谁付了钱？为什么现在非解决不可？ |
| 分集 | 集号、集数、完全重复的尾钩、相邻同类卡点 | 上集留下的问题，下集用哪个动作回答？ |
| 正文 | 集名、场号、△ 行、说话人、表演括号 | 动作能拍吗？人物说话能分清吗？道具接得上吗？ |

**每阶段读完，再批准当前版本。** 复制终端显示的 64 位 SHA256，替换下面的 `SHA256_FROM_STATUS`。中途离开可用 `python -I -B -X utf8 harness.py status demo-run` 找回当前进度和编号。

```sh
python -I -B -X utf8 harness.py approve demo-run --sha256 SHA256_FROM_STATUS
```

企划、分集通过后，各再执行一次 `python -I -B -X utf8 harness.py step demo-run`，读新稿并用**新的** SHA256 批准。正文通过后不用再执行 `step`，直接导出：

```sh
python -I -B -X utf8 harness.py export demo-run --out demo-delivery
```

预期：十集集纲、前三集正文、4 场、38 句对白。检查和批准只表示满足所选结构规则、操作者看过这一版，不能代替内容判断或保证过稿。

## 让自己的 Agent 起草

[配置可信外部命令](docs/agents.md)后，把点子写成 UTF-8 委托。比如：「一个场景，母女和一名男演员。女儿以为自己被安排相亲，最后她用妈妈问过的问题反问对方。用动作揭底，不加旁白。」

`command` 模式只把委托给企划阶段，分集用已批准企划，正文用已批准企划、要写的集纲及最多一集后续。改稿可以退回**当前阶段**，不必重做上游；重跑不保证只改某一句。外部程序可能联网、收费，请先用虚构素材。仓库不带模型、账号或生产数据库。

## 验证与参与

```sh
python -I -B -X utf8 -m unittest discover -s tests -v
```

在 Windows Python 3.14.7 验证。外部命令接口用本地模拟进程测试，未使用真实在线账号。

[贡献方式](CONTRIBUTING.md) · [安全边界](SECURITY.md) · [版本记录](CHANGELOG.md) · [许可](LICENSE)

Independent community project, not an official Hermes, DeepSeek, or OpenAI integration. Source code, script templates and fictional examples are licensed under Apache-2.0. This does not cover external services, models, brands or private production materials.
