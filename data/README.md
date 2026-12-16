# 数据格式

每篇文章或资源对应 data/records/<内部键>.json。`review_id` 只是用于版本控制的稳定内部键；文件名与编号保持一致，更新已有论文时保留原编号。

## 论文主问题

每篇论文选择一项可检验的主张，写成英文 reading_note。question 指向这条主张在[问题目录](../docs/by-question.md)中的唯一位置。fit 关注新目标的拟合，transfer 关注适应后的泛化，retention 关注旧能力，agent 关注智能体行为，memory 关注序列读写。diagnostic 解释或预测后续学习能力，rule 讨论具体更新规则。

同一实验可能支持多个判断。主问题由导读所选的判断决定，方法和应用场景可多选。详细判据与边界案例见[贡献说明](../CONTRIBUTING.md)。解读和代码单列，不参与论文分组。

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

脚本会更新 README 的文献数量与分类链接、data/records.json、data/catalog.csv、docs/by-question.md、docs/index.md 和 references/plasticity.bib。提交时请一并包含。中文调研保留原始检索时间窗。
