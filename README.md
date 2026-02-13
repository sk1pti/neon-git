# neon-git ✨

Colorful git log with neon effects in your terminal.

## Install | Установка

```bash
pip install neon-git
```

## Usage | Использование

```bash
# Show neon git log
neon-git

# Short version
neon-git --oneline

# Last 10 commits
neon-git -10

# Show graph
neon-git --graph
```

## Options | Опции

| Option | Описание |
|--------|----------|
| `-n, --count` | Number of commits |
| `--oneline` | One line format |
| `--graph` | Show branch graph |
| `--author` | Filter by author |
| `--since` | Since date |

## Example | Пример

```
✨ neon-git ✨
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

● ◆ feat: add user authentication (2024-01-15)
│ 
● ◆ fix: resolve login bug (2024-01-14)
│ 
● ◆ docs: update README (2024-01-13)
│ 
● ◆ feat: implement API endpoints (2024-01-12)
│ 
● ◆ chore: update dependencies (2024-01-11)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Colors | Цвета

- Green: additions
- Red: deletions
- Cyan: branches
- Magenta: tags
- Yellow: commits

## License | Лицензия

MIT
