#!/usr/bin/env python
import os
import re

# Language translations
TRANSLATIONS = {
    'fr': {
        'Login': 'Connexion',
        'Register': 'S\'inscrire',
        'Todo App': 'Application Todo',
        'Select Language': 'Sélectionner la langue',
        'English': 'Anglais',
        'Español': 'Espagnol',
        'Português': 'Portugais',
        'Français': 'Français',
        'Deutsch': 'Allemand',
        'Italiano': 'Italien',
        'Nederlands': 'Néerlandais',
        'Русский': 'Russe',
        '日本語': 'Japonais',
        '中文': 'Chinois',
        'Welcome': 'Bienvenue',
        'Logout': 'Déconnexion',
        'Filter by Category': 'Filtrer par catégorie',
        'All': 'Tous',
        'Add new category...': 'Ajouter une nouvelle catégorie...',
        'Add Category': 'Ajouter une catégorie',
        'Add a new todo...': 'Ajouter un nouveau todo...',
        'No Category': 'Aucune catégorie',
        'Add': 'Ajouter',
        'Add new category. ..': 'Ajouter une nouvelle catégorie. ..',
        'Add a new todo. ..': 'Ajouter un nouveau todo. ..',
        'No todos yet. Add one above!': 'Aucun todo pour l\'instant. Ajoutez-en un ci-dessus !',
        'Edit': 'Modifier',
        'Delete': 'Supprimer',
        'Save': 'Enregistrer',
        'Cancel': 'Annuler'
    },
    'de': {
        'Login': 'Anmeldung',
        'Register': 'Registrieren',
        'Todo App': 'Todo App',
        'Select Language': 'Sprache auswählen',
        'English': 'Englisch',
        'Español': 'Spanisch',
        'Português': 'Portugiesisch',
        'Français': 'Französisch',
        'Deutsch': 'Deutsch',
        'Italiano': 'Italienisch',
        'Nederlands': 'Niederländisch',
        'Русский': 'Russisch',
        '日本語': 'Japanisch',
        '中文': 'Chinesisch',
        'Welcome': 'Willkommen',
        'Logout': 'Abmeldung',
        'Filter by Category': 'Nach Kategorie filtern',
        'All': 'Alle',
        'Add new category...': 'Neue Kategorie hinzufügen...',
        'Add Category': 'Kategorie hinzufügen',
        'Add a new todo...': 'Neues Todo hinzufügen...',
        'No Category': 'Keine Kategorie',
        'Add': 'Hinzufügen',
        'Add new category. ..': 'Neue Kategorie hinzufügen. ..',
        'Add a new todo. ..': 'Neues Todo hinzufügen. ..',
        'No todos yet. Add one above!': 'Noch keine Todos. Fügen Sie eines oben hinzu!',
        'Edit': 'Bearbeiten',
        'Delete': 'Löschen',
        'Save': 'Speichern',
        'Cancel': 'Abbrechen'
    },
    'it': {
        'Login': 'Accesso',
        'Register': 'Registrati',
        'Todo App': 'App Todo',
        'Select Language': 'Seleziona lingua',
        'English': 'Inglese',
        'Español': 'Spagnolo',
        'Português': 'Portoghese',
        'Français': 'Francese',
        'Deutsch': 'Tedesco',
        'Italiano': 'Italiano',
        'Nederlands': 'Olandese',
        'Русский': 'Russo',
        '日本語': 'Giapponese',
        '中文': 'Cinese',
        'Welcome': 'Benvenuto',
        'Logout': 'Disconnetti',
        'Filter by Category': 'Filtra per categoria',
        'All': 'Tutti',
        'Add new category...': 'Aggiungi nuova categoria...',
        'Add Category': 'Aggiungi categoria',
        'Add a new todo...': 'Aggiungi un nuovo todo...',
        'No Category': 'Nessuna categoria',
        'Add': 'Aggiungi',
        'Add new category. ..': 'Aggiungi nuova categoria. ..',
        'Add a new todo. ..': 'Aggiungi un nuovo todo. ..',
        'No todos yet. Add one above!': 'Nessun todo ancora. Aggiungine uno sopra!',
        'Edit': 'Modifica',
        'Delete': 'Elimina',
        'Save': 'Salva',
        'Cancel': 'Annulla'
    },
    'nl': {
        'Login': 'Inloggen',
        'Register': 'Registreren',
        'Todo App': 'Todo App',
        'Select Language': 'Taal selecteren',
        'English': 'Engels',
        'Español': 'Spaans',
        'Português': 'Portugees',
        'Français': 'Frans',
        'Deutsch': 'Duits',
        'Italiano': 'Italiaans',
        'Nederlands': 'Nederlands',
        'Русский': 'Russisch',
        '日本語': 'Japans',
        '中文': 'Chinees',
        'Welcome': 'Welkom',
        'Logout': 'Uitloggen',
        'Filter by Category': 'Filteren op categorie',
        'All': 'Alles',
        'Add new category...': 'Nieuwe categorie toevoegen...',
        'Add Category': 'Categorie toevoegen',
        'Add a new todo...': 'Nieuw todo toevoegen...',
        'No Category': 'Geen categorie',
        'Add': 'Toevoegen',
        'Add new category. ..': 'Nieuwe categorie toevoegen. ..',
        'Add a new todo. ..': 'Nieuw todo toevoegen. ..',
        'No todos yet. Add one above!': 'Nog geen todos. Voeg er een boven toe!',
        'Edit': 'Bewerken',
        'Delete': 'Verwijderen',
        'Save': 'Opslaan',
        'Cancel': 'Annuleren'
    },
    'ru': {
        'Login': 'Войти',
        'Register': 'Зарегистрироваться',
        'Todo App': 'Todo Приложение',
        'Select Language': 'Выбрать язык',
        'English': 'Английский',
        'Español': 'Испанский',
        'Português': 'Португальский',
        'Français': 'Французский',
        'Deutsch': 'Немецкий',
        'Italiano': 'Итальянский',
        'Nederlands': 'Голландский',
        'Русский': 'Русский',
        '日本語': 'Японский',
        '中文': 'Китайский',
        'Welcome': 'Добро пожаловать',
        'Logout': 'Выйти',
        'Filter by Category': 'Фильтр по категории',
        'All': 'Все',
        'Add new category...': 'Добавить новую категорию...',
        'Add Category': 'Добавить категорию',
        'Add a new todo...': 'Добавить новое задание...',
        'No Category': 'Без категории',
        'Add': 'Добавить',
        'Add new category. ..': 'Добавить новую категорию. ..',
        'Add a new todo. ..': 'Добавить новое задание. ..',
        'No todos yet. Add one above!': 'Заданий пока нет. Добавьте одно выше!',
        'Edit': 'Редактировать',
        'Delete': 'Удалить',
        'Save': 'Сохранить',
        'Cancel': 'Отмена'
    },
    'ja': {
        'Login': 'ログイン',
        'Register': '登録',
        'Todo App': 'Todo アプリ',
        'Select Language': '言語を選択',
        'English': '英語',
        'Español': 'スペイン語',
        'Português': 'ポルトガル語',
        'Français': 'フランス語',
        'Deutsch': 'ドイツ語',
        'Italiano': 'イタリア語',
        'Nederlands': 'オランダ語',
        'Русский': 'ロシア語',
        '日本語': '日本語',
        '中文': '中国語',
        'Welcome': 'ようこそ',
        'Logout': 'ログアウト',
        'Filter by Category': 'カテゴリでフィルター',
        'All': 'すべて',
        'Add new category...': '新しいカテゴリを追加...',
        'Add Category': 'カテゴリを追加',
        'Add a new todo...': '新しいTodoを追加...',
        'No Category': 'カテゴリなし',
        'Add': '追加',
        'Add new category. ..': '新しいカテゴリを追加. ..',
        'Add a new todo. ..': '新しいTodoを追加. ..',
        'No todos yet. Add one above!': 'まだTodoがありません。上に追加してください！',
        'Edit': '編集',
        'Delete': '削除',
        'Save': '保存',
        'Cancel': 'キャンセル'
    },
    'zh': {
        'Login': '登录',
        'Register': '注册',
        'Todo App': '代办应用',
        'Select Language': '选择语言',
        'English': '英语',
        'Español': '西班牙语',
        'Português': '葡萄牙语',
        'Français': '法语',
        'Deutsch': '德语',
        'Italiano': '意大利语',
        'Nederlands': '荷兰语',
        'Русский': '俄语',
        '日本語': '日语',
        '中文': '中文',
        'Welcome': '欢迎',
        'Logout': '登出',
        'Filter by Category': '按类别筛选',
        'All': '所有',
        'Add new category...': '添加新类别...',
        'Add Category': '添加类别',
        'Add a new todo...': '添加新代办...',
        'No Category': '无类别',
        'Add': '添加',
        'Add new category. ..': '添加新类别. ..',
        'Add a new todo. ..': '添加新代办. ..',
        'No todos yet. Add one above!': '还没有代办。请在上面添加一个！',
        'Edit': '编辑',
        'Delete': '删除',
        'Save': '保存',
        'Cancel': '取消'
    }
}

def update_po_file(lang_code):
    po_file = f'locale/{lang_code}/LC_MESSAGES/django.po'
    if not os.path.exists(po_file):
        print(f"PO file not found: {po_file}")
        return

    with open(po_file, 'r', encoding='utf-8') as f:
        content = f.read()

    translations = TRANSLATIONS[lang_code]

    # Replace msgstr "" with actual translations
    for msgid, msgstr in translations.items():
        # Escape special characters in msgstr
        escaped_msgstr = msgstr.replace('\\', '\\\\').replace('"', '\\"')

        # Find and replace the pattern
        pattern = rf'msgid "{re.escape(msgid)}"\s+msgstr ""'
        replacement = f'msgid "{msgid}"\nmsgstr "{escaped_msgstr}"'
        content = re.sub(pattern, replacement, content)

    with open(po_file, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Updated {lang_code}.po")

if __name__ == '__main__':
    for lang in ['fr', 'de', 'it', 'nl', 'ru', 'ja', 'zh']:
        update_po_file(lang)
    print("All translations updated!")