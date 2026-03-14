from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import s




engine = create_engine(s.postgres)

localsession = sessionmaker(autoflush=False,autocommit=False,bind=engine)

base = declarative_base()