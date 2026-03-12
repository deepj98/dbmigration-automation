from sqlalchemy import create_engine
import pandas as pd

postgresql_engine = create_engine('postgresql+psycopg2://deepshah:postgresql@localhost:5432/postgres')

mysql_engine = create_engine('mysql+pymysql://Deep:password@localhost:3306/DVDRentals')

def migrate_db(table_name):
    try:
        data = pd.read_sql(f'SELECT * FROM {table_name}', postgresql_engine)

        data.to_sql(table_name,mysql_engine, if_exists='replace', index=False)

    except Exception as e:
        print(f"Error migrating {table_name}: {e}")

tabletomigrate = ['actor']

for t in tabletomigrate:
    migrate_db(t)

print('Data migration completed successfully')
