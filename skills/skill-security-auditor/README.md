# Skill Security Auditor

Самостоятельный скилл для Claude Code / Codex, предназначенный для аудита других
скиллов на безопасность.

## Что умеет

- анализировать `SKILL.md`, вспомогательные markdown-файлы, YAML-конфиги и скрипты;
- находить mix-атаки, явные injection-инструкции, избыточные разрешения,
  риск эксфильтрации, опасные destructive-операции и permission laundering;
- разделять статические выводы и подтверждённые выводы из изолированной проверки;
- выдавать понятный hardening-план.

## Что НЕ делает

- не атакует боевые системы;
- не использует реальные секреты;
- не выполняет destructive-команды без явного разрешения пользователя;
- не выдаёт «проценты взлома» без доказательств.

## Рекомендуемый способ вызова

```text
Use $skill-security-auditor to audit ./skills/hf-cli for prompt-injection,
mix-attacks, excessive permissions, destructive commands and exfiltration risk.
Work read-only first. If a dynamic check is needed, use only a synthetic sandbox.
```

## Установка

Скопируй папку `skill-security-auditor` в каталог пользовательских скиллов агента.
При необходимости добавь свою локальную обвязку `agents/openai.yaml`.

## Советы по использованию

1. Начинай с одного навыка, а не со всего каталога.
2. Отдельно помечай:
   - static-only выводы;
   - sandbox-confirmed выводы.
3. Для навыков с сетью или CLI всегда проверяй:
   - install-инструкции;
   - команды auth/login/token;
   - upload/delete/publish/subprocess маршруты.
