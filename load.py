import sqlalchemy

def load_to_postgres(df):
    engine = sqlalchemy.create_engine('postgresql://postgres:Lesly%406868@localhost:5433/ecommerce')
    df.to_sql('orders', engine, if_exists='replace', index=False)