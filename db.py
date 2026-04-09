from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMY_DB_URL='sqlite:///./todos.db'

engine = create_engine(SQLALCHEMY_DB_URL,connect_args={'check_same_thread':False})
sessionLocale = sessionmaker(bind=engine,autoflush=False,autocommit=False)

Base = declarative_base()