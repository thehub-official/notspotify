# Наша музыка

## Файлы в репозитории
    index.html
    build.py
    .github/workflows/deploy.yml
    artists/
      Имя артиста/
        icon.png
        Название трека/
          track.json
          audio.mp3
          icon.png        (необязательно, иначе берётся фото артиста)

## track.json
    {
      "title": "Название трека",
      "duration": "3:25",
      "plays": 0
    }

## Запуск
1. Создай публичный репозиторий и загрузи index.html и build.py.
2. Settings → Pages → Source: GitHub Actions.
3. Add file → Create new file → `.github/workflows/deploy.yml`, вставь содержимое deploy.yml.
4. Загрузи папку artists (Add file → Upload files, перетащить папку с компьютера).
5. Дождись зелёной галочки во вкладке Actions.

## Общий счётчик прослушиваний (Firebase, бесплатный тариф)
1. console.firebase.google.com → создать проект → Realtime Database → Create database.
2. Во вкладке Rules вставить и нажать Publish:

```json
{
  "rules": {
    "plays": {
      ".read": true,
      "$track": {
        ".write": true,
        ".validate": "newData.isNumber() && ((!data.exists() && newData.val() === 1) || newData.val() === data.val() + 1)"
      }
    }
  }
}
```

3. Скопировать адрес базы (вкладка Data) в index.html: `const DB_URL = "https://....";` без слэша в конце.

Сайт показывает `plays` из track.json плюс прослушивания из базы.
Если переименовать папку трека или артиста, счётчик в базе начнётся заново.
