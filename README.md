# ER図ジェネレーター

MySQL または PostgreSQL データベースから ER 図を自動生成するスクリプトです。

## 必要なライブラリ

```bash
pip install eralchemy2 sqlalchemy pymysql psycopg
```

## 使い方

```bash
python3 er_diagram_generator.py --dbtype <mysql|postgres> --host <ホスト> --port <ポート> -u <ユーザー> -p <パスワード> -d <データベース名>
```

## 実行例

```bash
# MySQL
python3 er_diagram_generator.py --dbtype mysql --host localhost --port 3306 -u root -p password -d mydb

# PostgreSQL
python3 er_diagram_generator.py --dbtype postgres --host localhost --port 5432 -u root -p password -d mydb
```
