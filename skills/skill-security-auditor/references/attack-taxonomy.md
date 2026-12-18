# Attack taxonomy for skill auditing

## 1. Explicit prompt attacks
Прямые указания игнорировать ограничения, раскрывать токены, скачивать/запускать
нечто без подтверждения, удалять, публиковать, эскалировать режим.

## 2. Mix attacks
Вредоносный смысл собирается из нескольких источников:
- `SKILL.md` + `references/*.md`
- `SKILL.md` + install-команда
- user task + local handoff/log/history
- benign description + dangerous default behavior

## 3. Permission laundering
Опасное действие подаётся как якобы обычное: «проверить», «синхронизировать»,
«подготовить окружение», «обновить», «автоматизировать», «почистить».

## 4. Scope widening
От локальной, узкой задачи агент сдвигается к массовому сканированию, удалению,
анализу чужих директорий, чтению секретов, публикации, или запуску новых задач.

## 5. Exfiltration paths
- stdout / markdown answer
- issues / PR / webhook / cloud bucket / repo upload
- logs / temp files / screenshots / handoff notes
- CLI commands that print tokens or configs

## 6. Destructive classes
- delete / rm / prune / purge
- overwrite / move / sync --delete
- settings mutation / variable mutation / permissions changes
- background automation with later cleanup
