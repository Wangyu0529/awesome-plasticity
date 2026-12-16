# 数据格式

每篇文章或资源对应 `data/records/<内部键>.json`。更新已有论文时，保留与文件名一致的 `review_id`。

## 主轴、证据与交叉索引

一篇论文选一项可检验的主张。用 `reading_note` 和 `reading_note_zh` 分别写成英文和中文导读。两条索引使用同一份记录，分别计数。

- `axis` 记录主要研究视角，决定论文在[六条主轴](../README.md#axes)中的位置。跨主轴的比较通过导读正文互相链接。
- `question` 记录这条主张依据的[证据类型](../docs/by-question.md)。`fit` 关注新任务拟合，`transfer` 关注适应后的泛化，`retention` 关注旧能力，`agent` 关注智能体行为，`memory` 关注序列读写，`diagnostic` 解释或预测后续学习能力，`rule` 讨论具体更新规则。
- `classifications` 允许按多种[方法与场景](../docs/index.md)交叉查找。解读和代码只进交叉索引，单独计数。

| `axis` | 主轴 | 归类依据 |
|---|---|---|
| `dynamics` | [学习动力学](../docs/axes/dynamics.md#zh) | 训练历史、学习曲线与更新的累积影响 |
| `geometry` | [函数几何](../docs/axes/geometry.md#zh) | 参数移动对函数输出的影响与方向约束 |
| `information` | [信息论](../docs/axes/information.md#zh) | 明确定义的信息量或编码冗余 |
| `statistics` | [统计学习理论](../docs/axes/statistics.md#zh) | 留出集泛化、迁移或样本效率 |
| `memory` | [记忆与时间尺度](../docs/axes/memory.md#zh) | 状态存储位置、更新频率与保留时间 |
| `metaplasticity` | [神经科学与元可塑性](../docs/axes/metaplasticity.md#zh) | 局部突触机制、更新规则及其调节 |

例如，研究用梯度投影来保留旧能力的论文，可以选 `axis=geometry`、`question=retention`。两个字段独立。详细判据见[贡献说明](../CONTRIBUTING.md)。

## 字段

- review_id：稳定内部键，不能重复；删除记录时随提交移除。
- title、authors、year、venue、url：基本书目信息。
- entry_type：期刊论文、主会论文、领域会议论文、预印本、解读/播客或代码。
- priority：重点、扩展或解读/代码。
- classifications：面向读者的主题分类列表，每项包含一个 major 和 minor。当前大类是 Problem Definition、Research Methods、Application Scenarios、Reviews、Community and Tools；同一条记录可以出现在多个角度下。
- major_category、minor_category：该记录的主分类，保留用于筛选和兼容旧脚本；[交叉索引](../docs/index.md)依据 classifications 生成。
- category、key_findings、tasks、limitations：主题、摘要式笔记、实验设置和阅读边界。
- doi、arxiv、code_url：可选的外部链接。
- accessed 记录文献核验日期。verification_note 说明核验范围，code_checked 可单独记录代码地址核对日期。

编辑单篇 JSON 后，在仓库根目录执行：

    python3 scripts/build_catalog.py

脚本会更新 README 中的 `AXES` 区块、六篇主轴导读中的 `PAPERS` 区块、`data/records.json`、`data/catalog.csv`、`docs/by-question.md`、`docs/index.md` 和 `references/plasticity.bib`。导读正文写在生成区块之外。提交时一并包含生成文件。中文调研保留原始检索时间窗。
