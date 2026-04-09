from db import Base
from sqlalchemy import Integer,Column,String,Boolean

class TODO(Base):

    __tablename__="todos"
    id = Column(Integer,primary_key=True,index=True,autoincrement="auto")
    title = Column(String)
    desc = Column(String)
    priority = Column(Integer)
    is_complete = Column(Boolean,default=False) 