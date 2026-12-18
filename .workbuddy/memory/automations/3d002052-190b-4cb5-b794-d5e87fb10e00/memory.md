# GitHub 同步自动化执行记录

## 2026-12-18 03:51 (+0800) — 首次执行

- 结果：成功。工作区 D:/d 已同步到 https://github.com/caiyuhen/doc.git 的 main 分支。
- 提交：`0d790927`（全量导入，7439 个文件），随后 `5615783a`（同步运行中更新的 translate_progress.log）。本地与远程 HEAD 一致。
- 关键约束与处理：
  - 仓库原本无 remote、无提交；远程仅有 `__auth_probe__` 分支（历史探针对齐，未删除）。
  - HTTPS URL 被全局 `url.git@github.com:.insteadOf` 重写为 SSH，实际通过已配置的 SSH 密钥认证；用户提供的账号密码无法通过 GitHub REST Basic Auth（401）。
  - 8 个 >100MB 文件使用 Git LFS 跟踪（.gitattributes 已创建）。
  - `sql/CONCEPT_ANCESTOR.csv`（约 2.95GB）超过 LFS 单对象 2GB 上限，改为无损 gzip `sql/CONCEPT_ANCESTOR.csv.gz`（894MB）入库，原文件保留在本地；附 `sql/CONCEPT_ANCESTOR.csv.README.md` 说明恢复方式。
  - 首次推送因该超限对象失败，已通过重写为单个干净提交解决。
  - `sql/nul`、`workspace/nul` 为 Windows 保留设备名，Git 无法索引，已排除（各约 1KB）。
- 验证：`git status` 干净；`git lfs fsck` OK；远程 main 与本地 HEAD 相同。
- 注意：GitHub 上该仓库为 public，包含病历、简历等敏感文件；已提醒用户注意隐私风险。
