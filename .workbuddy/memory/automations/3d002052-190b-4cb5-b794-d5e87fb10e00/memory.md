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

## 2026-12-19 02:30 (+0800) — 增量同步

- 结果：成功。提交 `908d2222`（14 个文件，+489/-67），已推送 main；本地与远程 HEAD 一致（ahead/behind 0/0），工作区干净。
- 变更内容：翻译脚本与日志（sql 下 6 个新增 .py/.bat/.log、2 个修改日志、1 个空文件）及 .workbuddy 记忆文件。
- 无冲突、无遗漏；敏感信息扫描通过；`git lfs fsck` OK。
- 认证沿用已配置的 SSH 密钥（全局 insteadOf 将 HTTPS 重写为 SSH）。GitHub 自 2021 起不再接受账号密码进行 Git 推送，用户提供的密码未使用、未写入配置。
- 3.1GB 的 `sql/CONCEPT_ANCESTOR.csv` 仍按既定方案忽略，以 LFS 托管的 gzip 版本替代；`sql/nul`、`workspace/nul` 同样保持忽略。

## 2026-12-20 02:31 (+0800) — 增量同步

- 结果：成功。提交 `ca07a237`（16 个文件，+709/-88），已推送 main；本地/远程/远程追踪 HEAD 三者一致（ahead/behind 0/0），工作区干净（status 0 行）。
- 变更内容：翻译脚本与日志（sql 下多个 __check*/check_* 脚本修改、translate_progress.log 等日志更新、5 个新增进度日志、3 个 temp 检查脚本）及 sql__db_check_final.py。
- 备注：translate_progress_nohup.log 由后台进程持续写入，暂存后发生变更，已重新 add 再提交以捕获一致快照。
- 无冲突、无遗漏；待提交文件凭据扫描通过（未发现密码）；`git lfs fsck` OK；跟踪文件总数 7459。
- 认证沿用 SSH 密钥（全局 insteadOf 将 HTTPS 重写为 SSH，ssh -T 验证 caiyuhen 通过）；用户提供的密码未使用、未写入任何文件（GitHub 自 2021 起不接受账号密码推送）。
- 3.1GB CSV 与两个 nul 文件按既定方案继续忽略；仓库为 public，仍含简历/病历等敏感文件，隐私风险已多次提醒。

## 2026-12-21 02:30 (+0800) — 增量同步

- 结果：成功。共 3 次提交：`72cc38db`（13 文件，+528/-137，翻译脚本/日志 + 记忆文件）、`7c012a53`（2 个后台日志 +3 行）、`c01cd196`（1 个后台日志 +1 行）；均已推送 main。
- 最终状态：本地/远程 HEAD 同为 `c01cd196`，ahead/behind 0/0，工作区干净（status 0 行），跟踪文件 7464，LFS fsck OK。
- 变更内容：翻译脚本（__quick_check_translate.py 重写、__tmp_check_* 新增、D＞dsqlcheck_progress.py）、多个翻译进度/概念日志、sql/.workbuddy 记忆文件、新增 0 字节 omop_schema.sqlite。
- 备注：翻译后台进程持续写入 3 个日志文件，暂存后又更新，分两次补提交捕获一致快照后工作区最终干净。
- 无冲突、无遗漏；新增文件凭据扫描通过（未发现密码）；认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过），用户提供的密码未使用、未写入任何文件。
- 3.1GB CONCEPT_ANCESTOR.csv 与两个 nul 文件继续忽略；仓库 public 含敏感文件，隐私风险已多次提醒。

## 2026-12-22 02:30 (+0800) — 增量同步

- 结果：成功。提交 `ec2aeb9e`（18 文件，+516/-10），已推送 main；本地/追踪/远程 HEAD 三者一致（ec2aeb9e，ahead/behind 0/0），工作区干净（status 0 行）。
- 变更内容：翻译脚本（check_final_status.py、db_check_temp.py、xxx_check_db.py 新增）、多个翻译进度/概念日志（translate_progress/translate_guardian 等）、2 个记忆文件、2 个 0 字节 db 文件；删除 2 个残留 Office 锁文件。
- 新增问题与处理：新出现的 Office 锁文件 `~$R+NLP_电子病历结构化方案.docx`（1024B，被打开文档占用导致 git "short read"）无法索引，已在 .git/info/exclude 增加 `~$*` 规则排除所有 Office 临时锁文件；跟踪中的 2 个旧 `~$` 锁文件删除正常提交。
- 无凭据泄露（暂存内容扫描通过）；无遗漏冲突；`git lfs fsck` OK；跟踪文件 7470。
- 认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过），用户提供的密码未使用、未写入任何文件。3.1GB CSV 与两个 nul 继续忽略；仓库 public 含敏感文件，隐私风险已多次提醒。

## 2026-12-22 09:58 (+0800) — 增量同步

- 结果：成功。提交 `239d923c`（4 文件，+123），已推送 main；本地/追踪/远程 HEAD 三者一致（239d923c，ahead/behind 0/0），工作区干净（status 0 行）。
- 变更内容：新增翻译脚本 `sql/D：dsql__check_progress_temp.py`（21 行）、translate_progress.log 与 translate_progress_nohup.log 各 +47 行、本自动化记忆文件 +8 行。
- 认证沿用 SSH 密钥（全局 insteadOf 重写 HTTPS→SSH，ssh -T 验证 caiyuhen 通过）；用户提供的账号密码未使用、未写入任何文件（GitHub 自 2021 起不接受账号密码推送）。
- 无冲突、无遗漏；新增内容凭据扫描通过（未发现密码）；`git lfs fsck` OK。3.1GB CONCEPT_ANCESTOR.csv 与两个 nul 文件继续忽略；仓库 public 含简历/病历等敏感文件，隐私风险已多次提醒。

## 2026-12-22 10:40 (+0800) — 增量同步

- 结果：成功。提交 `44abadee`（2 文件，+2），已推送 main；本地/追踪/远程 HEAD 三者一致（44abadee，ahead/behind 0/0），工作区干净（status 0 行）。
- 变更内容：仅两个翻译进度日志各 +1 行（translate_progress.log、translate_progress_nohup.log，10:10:01 进度 53,500/5,486,735）。
- 全盘 >2GB 扫描（耗时约 6.5 分钟）确认唯一超限文件为 `sql/CONCEPT_ANCESTOR.csv`（约 3.1GB），继续按既定方案忽略、以 LFS gzip 版本替代，符合用户「不上传 >2GB 文件」要求；LFS 跟踪 8 个文件，跟踪文件总数 7471。
- 无冲突、无遗漏；凭据扫描通过（未发现密码）；`git lfs fsck` OK。认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过）；用户提供密码未使用、未写入任何文件（GitHub 自 2021 起不接受账号密码推送）。
- 仓库 public 含简历/病历等敏感文件，隐私风险已多次提醒。

## 2026-12-22 14:30 (+0800) — 增量同步

- 结果：成功。提交 `7fca2996`（3 文件，+15/-1），已推送 main；本地/追踪/远程 HEAD 三者一致，ahead/behind 0/0，工作区干净（status 0 行），跟踪文件 7470。
- 变更内容：`sql/Ddsqltranslate_bg_new.log` 报错信息更新、`sql/translate_progress.log` 新增 14 行（13:01 重启翻译，14:25 进度 4,500/5,480,885）；工作区中被删除的 0 字节 `医保知识库.zip` 同步为删除。
- 全盘 >1GB 元数据扫描确认仅 `sql/CONCEPT_ANCESTOR.csv`（3.1GB）与 `sql/CONCEPT_RELATIONSHIP.csv`（1.94GB，LFS 跟踪）两个大文件；仅前者 >2GB，按既定方案忽略并以 LFS gzip 版本替代。
- 无冲突、无遗漏；凭据扫描通过；`git lfs fsck` OK。提供的 PAT 经 API 验证有效（200），实际推送沿用 SSH 密钥（全局 insteadOf 重写，ssh -T 验证 caiyuhen 通过），密码未使用、未写入任何文件。
- 远程状态：public，分支 `__auth_probe__`（默认）与 `main`（7fca2996）；默认分支仍为历史探针分支；敏感文件隐私风险已多次提醒。

## 2026-12-23 02:30 (+0800) — 增量同步

- 结果：成功。提交 `dacf4664`（8 文件，+197/-4），已推送 main；本地/追踪/远程 HEAD 三者一致（dacf4664，ahead/behind 0/0），工作区干净（status 0 行）。
- 变更内容：新增 3 个翻译检查脚本（sql/__check_translate_final.py、__final_check.py、check_status_temp.py）及 0 字节 sql/omop_cdm_cdm_54.db；修改 2 个检查脚本、translate_progress.log（+70 行）、sql/.workbuddy 自动化记忆文件。
- 全盘 >1GB 扫描确认仅 `sql/CONCEPT_ANCESTOR.csv`（3.10GB）与 LFS 跟踪的 `sql/CONCEPT_RELATIONSHIP.csv`（1.94GB）；仅前者 >2GB，按既定方案忽略并以 LFS gzip 替代，符合「不上传 >2GB 文件」要求。
- 无冲突、无遗漏；凭据扫描通过（仅本地 postgres 默认密码，无 PAT/GitHub 密码）；`git lfs fsck` OK；跟踪文件 7474，LFS 8 个。
- 认证沿用 SSH 密钥（全局 insteadOf 重写，ssh -T 验证 caiyuhen 通过），提供的 PAT 经 API 验证有效但未写入任何文件；账号密码未使用（GitHub 自 2021 起不接受密码推送）。
- 远程状态：public，默认分支仍为 `__auth_probe__`（已与 main 同为 dacf4664）；仓库含简历/病历等敏感文件，隐私风险持续提醒。

## 2026-12-24 02:30 (+0800) — 增量同步

- 结果：成功。提交 `b5a29e29`（10 文件，+416/-40），已推送 main；本地/追踪/远程 HEAD 三者一致（b5a29e29，ahead/behind 0/0），工作区干净（status 0 行）。
- 变更内容：新增 4 个进度检查脚本（sql/__quick_check_progress.py、check_progress_sqlite.py、quick_translate_check.py、sql__check_real_progress.py）、修改 sql/check_progress.py、多个翻译进度/概念日志（translate_progress.log +206 行、translate_progress_new.log、Ddsqltranslate_* 日志）及 sql/.workbuddy 自动化记忆文件。
- 全盘 >1GB 扫描确认仅 `sql/CONCEPT_ANCESTOR.csv`（2.885GB）与 LFS 跟踪的 `sql/CONCEPT_RELATIONSHIP.csv`（1.811GB）；仅前者 >2GB，按既定方案忽略并以 LFS gzip 版本替代，符合「不上传 >2GB 文件」要求。
- 无冲突、无遗漏；凭据扫描通过（仅本地 postgres 默认密码，无 PAT/GitHub 密码）；`git lfs fsck` OK；跟踪文件 7479，LFS 8 个。
- 认证沿用 SSH 密钥（全局 insteadOf 重写，ssh -T 验证 caiyuhen 通过）；提供的 PAT 经 API 验证有效（admin 权限）但未写入任何文件；账号密码未使用（GitHub 自 2021 起不接受密码推送）。
- 远程状态：public，默认分支仍为 `__auth_probe__`（55bd62ed，落后于 main），main 为 b5a29e29；仓库含简历/病历等敏感文件，隐私风险持续提醒。

## 2026-12-25 02:30 (+0800) — 增量同步

- 结果：成功。2 次提交：`adcd6d63`（20 文件，+1442/-205）、`491821fc`（1 文件，+1，补捕获后台翻译进程持续写入的进度日志）；均已推送 main。
- 最终状态：本地/追踪/远程 HEAD 三者一致（491821fc，ahead/behind 0/0），工作区干净（status 0 行），跟踪文件 7492，LFS 8 个，`git lfs fsck` OK。
- 变更内容：新增 `workBubddy_workspace/报价/科研三件套报价/` 完整目录（3 个 `.ref/spec.mjs`、6 个报价 xlsx、1 个记忆 md）、3 个翻译检查脚本（sql/check_progress_cs.cs、sql/check_translate.py、sql__temp_check_progress.py）、修改 sql/quick_check.py、query_progress_temp.py 及多个翻译进度日志、sql/.workbuddy 记忆文件。
- 全盘扫描 8369 个文件，唯一 >2GB 为 `sql/CONCEPT_ANCESTOR.csv`（2.885GB），继续按既定方案忽略并以 LFS gzip 版本替代；`sql/nul`、`workspace/nul`、`~$*` 保持排除。
- 无冲突、无遗漏；凭据扫描通过（未发现 PAT/GitHub 密码）；认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过），提供的 PAT 经 API 验证有效（200，admin）但未写入任何配置，账号密码未使用。
- 远程状态：public，默认分支仍为 `__auth_probe__`（55bd62ed），main 为 491821fc；仓库含简历/病历等敏感文件，隐私风险持续提醒。

## 2026-12-26 02:30 (+0800) — 增量同步

- 结果：成功。提交 `182a3e67`（24 文件，+502/-1718），已推送 main；本地/追踪/远程 HEAD 三者一致，ahead/behind 0/0，工作区干净（status 0 行），跟踪文件 7506，LFS 8 个，`git lfs fsck` OK。
- 变更内容：翻译脚本（query_progress.py、start_translate.bat、temp_check_progress.py 修改；新增 Ctempcheck.py、__temp_check_translate.py、check_correct_progress.py、check_process.ps1）、多个翻译进度/概念日志（translate_progress.log 大幅重写 1635 行变动，及 20261225 系列日志）、2 个 sql/.workbuddy 记忆文件。
- 全盘扫描 8383 个文件，唯一 >2GB 为 `sql/CONCEPT_ANCESTOR.csv`（2.885GB），按既定方案忽略并以 LFS gzip 替代；`sql/nul`、`workspace/nul`、`~$*` 继续排除。
- 无冲突、无遗漏；凭据扫描通过（仅本地 postgres 默认密码，无 PAT/GitHub 密码）；认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过），提供的 PAT 经 API 验证有效（200，admin）但未写入任何配置，账号密码未使用。
- 远程状态：public，默认分支仍为 `__auth_probe__`（55bd62ed），main 为 182a3e67；仓库含简历/病历等敏感文件，隐私风险持续提醒。

## 2026-12-27 02:30 (+0800) — 增量同步

- 结果：成功。2 次提交：`a1fbd351`（9 文件，+85/-143）、`b74a4a01`（1 文件，补捕获后台翻译进程持续写入的进度日志）；均已推送 main；本地/追踪/远程 HEAD 三者一致（b74a4a01，ahead/behind 0/0），工作区干净（status 0 行），跟踪文件 7510，LFS 8 个，`git lfs fsck` OK。
- 变更内容：新增 4 个翻译检查脚本（sql/analyze_log.py、check_actual_progress.py、check_quality.py、sql/r/temp_check_db.py）、修改 sql/quick_check_progress.py、sql/Ddsqltranslate_progress.log、sql/translate_progress.log 及 2 个 .workbuddy 记忆文件（sql 下自动化记忆文件大幅精简）。
- 全盘 >1GB 扫描确认仅 `sql/CONCEPT_ANCESTOR.csv`（3,097,260,518 B ≈ 2.88 GiB）与 LFS 跟踪的 `sql/CONCEPT_RELATIONSHIP.csv`（1,944,818,258 B）；仅前者 >2GB，按既定方案忽略并以 LFS gzip 版本替代，符合「不上传 >2GB 文件」要求。
- 无冲突、无遗漏；凭据扫描通过（仅本地 postgres 默认密码，无 PAT/GitHub 密码）；认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过），提供的 PAT 经 API 验证有效（200）但未写入任何配置，账号密码未使用。
- 远程状态：public，默认分支仍为 `__auth_probe__`（55bd62ed），main 为 b74a4a01；仓库含简历/病历等敏感文件，隐私风险持续提醒。

## 2026-12-28 02:30 (+0800) — 增量同步

- 结果：成功。提交 `0f79d226`（13 文件，+119/-31），已推送 main；本地/追踪/远程 HEAD 三者一致（0f79d226，ahead/behind 0/0），工作区干净（status 0 行），跟踪文件 7517，LFS 8 个，`git lfs fsck` OK。
- 变更内容：新增 4 个翻译检查/启动脚本（sql/__temp_progress_check.py、dsql_progress_check.py、start_translate_now.py）及 3 个 20261228 启动日志；修改 6 个文件（sql/.workbuddy 自动化记忆、sql/Ddsqltranslate_concepts_bg.log、__quick_check.py、check_progress_check.py、check_progress_db.py、translate_progress.log）。
- 全盘扫描 8394 个文件，唯一 >2GB 为 `sql/CONCEPT_ANCESTOR.csv`（2.885 GiB），按既定方案忽略并以 LFS gzip 版本替代；`sql/CONCEPT_RELATIONSHIP.csv`（1.811 GiB，LFS 跟踪）未超限；`sql/nul`、`workspace/nul`、`~$*` 继续排除。
- 无冲突、无遗漏；凭据扫描通过（未发现 PAT/GitHub 密码）；认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过），提供的 PAT 经 API 验证有效（200）但未写入任何配置，账号密码未使用。
- 远程状态：public，默认分支仍为 `__auth_probe__`（55bd62ed），main 为 0f79d226；仓库含简历/病历等敏感文件，隐私风险持续提醒。

## 2026-12-29 02:30 (+0800) — 增量同步

- 结果：成功。提交 `fa920dcf`（17 文件，+591/-7），已推送 main；本地/追踪/远程 HEAD 三者一致，ahead/behind 0/0，工作区干净（status 0 行），跟踪文件 7530，LFS 8 个，`git lfs fsck` OK。
- 变更内容：新增 4 个翻译/数据库检查脚本（sql/__check_final_status.py、check_psycopg.py、db_query_check.py、find_psql.py）及 2 个翻译日志（translate_daemon.log、translate_started.log）；修改 3 个翻译进度日志与 sql/.workbuddy 自动化记忆；新增 `workBubddy_workspace/医保/` 功能模块与工期排期资料（.sheet-materials、.workbuddy 记忆、.功能模块与工期排期.ref/spec.mjs、功能模块与工期排期.xlsx）。
- 全盘扫描 8407 个文件，唯一 >2GB 为 `sql/CONCEPT_ANCESTOR.csv`（2.885 GiB），按既定方案忽略并以 LFS gzip 版本替代；`sql/CONCEPT_RELATIONSHIP.csv`（1.811 GiB，LFS 跟踪）未超限；`sql/nul`、`workspace/nul`、`~$*` 继续排除。
- 无冲突、无遗漏；凭据扫描通过（仅本地 postgres 默认密码，无 PAT/GitHub 密码）；认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过），提供的 PAT 经 API 验证有效（200）但未写入任何配置，账号密码未使用。
- 远程状态：public，默认分支仍为 `__auth_probe__`（55bd62ed），main 为 fa920dcf；仓库含简历/病历等敏感文件，隐私风险持续提醒。

## 2026-12-30 09:40 (+0800) — 增量同步

- 结果：成功。提交 `465c3a47`（10 文件，+1002/-14），已推送 main；本地/追踪/远程 HEAD 三者一致（465c3a47，ahead/behind 0/0），工作区干净（status 0 行），跟踪文件 7537，LFS 8 个，`git lfs fsck` OK。
- 变更内容：新增 5 个翻译守护进程脚本/日志（`sql/check_sqlite_progress.py`、`translate_daemon_20261229.log`、`translate_daemon_start.err.log`、`translate_daemon_start.log`、`translate_daemon_status.py`、`translate_daemon_status.log`）及 `sql/start_script.tmp`；修改 `sql/test_db.py`、`sql/translate_daemon.log`、`sql/translate_progress.log`。
- 说明：`git status` 初始显示 79 个 Office 文件为 M，经 `git update-index --refresh` 确认仅为 stat/mtime 缓存脏，内容未变化，无需提交。
- 全盘扫描 8414 个文件，唯一 >2GB 为 `sql/CONCEPT_ANCESTOR.csv`（2.885 GiB），继续按既定方案忽略并以 LFS gzip 版本替代；`sql/CONCEPT_RELATIONSHIP.csv`（1.811 GiB，LFS 跟踪）未超限；`sql/nul`、`workspace/nul`、`~$*` 继续排除。
- 无冲突、无遗漏；凭据扫描通过（未发现 PAT/GitHub 密码）；认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过），提供的 PAT 经 API 验证有效（200）但未写入任何配置，账号密码未使用。
- 远程状态：public，默认分支仍为 `__auth_probe__`（55bd62ed），main 为 465c3a47；仓库含简历/病历等敏感文件，隐私风险持续提醒。

## 2026-12-31 02:30 (+0800) — 增量同步

- 结果：成功。提交 `4b1e0683`（8 文件，+130/-26），已推送 main；本地/追踪/远程 HEAD 三者一致（4b1e0683，ahead/behind 0/0），工作区干净（status 0 行），跟踪文件 7538，LFS 8 个，`git lfs fsck` OK。
- 变更内容：修改 sql 下自动化记忆、翻译/数据库检查脚本与 4 个翻译日志；新增 `sql__temp_progress_check.py`。
- 全盘扫描确认唯一达到 2GB 门槛的文件为 `sql/CONCEPT_ANCESTOR.csv`（3,097,260,518 B，约 2.885 GiB），继续按既定规则忽略并以 LFS gzip 版本替代；`sql/nul`、`workspace/nul`、`~$*` 保持排除。
- 无冲突、无遗漏；暂存内容凭据扫描通过（仅本地 postgres 默认密码，无 GitHub 密码/PAT/私钥）。认证沿用 SSH 密钥（`ssh -T` 验证 caiyuhen 成功），用户提供的账号密码与 PAT 未写入任何文件。
- 远程状态：public，默认分支仍为历史探针分支 `__auth_probe__`（55bd62ed），实际内容分支 main 为 4b1e0683；仓库含简历/病历等敏感文件，隐私风险持续提醒。
- 补充同步：发现 874 个被忽略的 `sql/dsqltemp_venv/` 文件（约 10.94 MiB），为满足“全部内容”要求已强制纳入，提交 `3e168c30` 并推送。最终本地/追踪/远程 HEAD 同为 `3e168c30`，ahead/behind 0/0，工作区干净；跟踪文件 8413，未跟踪 0，仅剩 3 个既定排除项（>2GB CSV 与两个 nul），LFS fsck OK。

## 2027-01-01 02:30 (+0800) — 增量同步

- 结果：成功。提交 `32a10558`（66 文件，+9860/-88），已推送 main；本地/追踪/远程 HEAD 三者一致（32a10558，ahead/behind 0/0），工作区干净，未跟踪文件 0，跟踪文件 8471，LFS 8 个，`git lfs fsck` OK。
- 变更内容：新增翻译/数据库检查脚本 9 个、翻译日志 4 个、医保目录 `.pdf_read/20261231_pay_report/`（含 10.1MB report.pdf、content.md、structure.json 等 8 个文件）、医保记忆与 2 个 HTML 原型；修改 8 个文件（翻译脚本、进度日志、sql/.workbuddy 自动化记忆）。
- 全盘扫描 8474 个文件，唯一 >2GB 为 `sql/CONCEPT_ANCESTOR.csv`（3,097,260,518 B，2.885 GiB），继续按既定方案忽略并以 LFS gzip 版本替代；`sql/nul`、`workspace/nul`、`~$*` 保持排除。
- 为满足“全部内容”要求，另强制纳入 `sql/venv/` 下被 venv/.gitignore 忽略的 34 个 psycopg2 包文件（约 6.9 MiB）。
- 无冲突、无遗漏；暂存内容凭据扫描通过（未发现 PAT/GitHub 密码/私钥）；认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过），提供的 PAT 经 API 验证有效（200）但未写入任何配置，账号密码未使用。
- 远程状态：public，默认分支仍为 `__auth_probe__`（55bd62ed），实际内容分支 main 为 32a10558；仓库含简历/病历等敏感文件，隐私风险持续提醒。

## 2027-01-02 02:30 (+0800) — 增量同步

- 结果：成功。共 3 次提交：`f028a4d7`（12 文件，+296/-125，工作区变更）、`f6b634c9`（2 文件，同步记忆文件）、`3d03a389`（1 文件，补捕获后台翻译进程持续写入的进度日志）；均已推送 main。最终本地/追踪/远程 HEAD 三者一致（3d03a389，ahead/behind 0/0），工作区干净，未跟踪 0，跟踪文件 8476，LFS 8 个，`git lfs fsck` OK。
- 变更内容：新增 3 个翻译查询脚本/日志（`sql/Ddsqltemp_query.py`、`sql/Ddsqltranslate_concepts.log.20270101_070000.log`、`sql/temp_query.py`）；修改 5 个翻译/数据库检查脚本（`sql/__check_db.py`、`__db_check.py`、`check_progress.py` 等）、5 个翻译日志及 `sql/.workbuddy` 自动化记忆文件。
- 起始 HEAD 为 `0862cc96`（较上次记忆记录的 32a10558 多出 2 次手动/补捕获提交，均已推送）。
- 全盘扫描 8477 个文件，唯一 >2GB 为 `sql/CONCEPT_ANCESTOR.csv`（3,097,260,518 B，2.885 GiB），继续按既定方案忽略并以 LFS gzip 版本替代；`sql/CONCEPT_RELATIONSHIP.csv`（1.811 GiB，LFS 跟踪）未超限；`sql/nul`、`workspace/nul`、`~$*` 保持排除，忽略文件仅 3 个。
- 无冲突、无遗漏；暂存内容凭据扫描通过（未发现 PAT/GitHub 密码/私钥）；认证沿用 SSH 密钥（insteadOf 重写，ssh -T 验证 caiyuhen 通过），提供的 PAT 经 API 验证有效（200）但未写入任何配置，账号密码未使用。
- 远程状态：public，默认分支仍为 `__auth_probe__`（55bd62ed），实际内容分支 main 为 f028a4d7；仓库含简历/病历等敏感文件，隐私风险持续提醒。
