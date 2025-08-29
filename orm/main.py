from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker 

# ссылка на подключение к базе данных 
# driver://user:password@host:port/bd_name 
db_url = 'postgresql://user:1@127.0.0.1:5432/orm_db'

# подключение к бд
engine = create_engine(db_url)

# базовый класс для таблиц 
Base = declarative_base()

# создаем таблицу
class Product(Base):
    __tablename__ = 'product'

    id = Column(Integer, primary_key = True)
    title = Column(String)
    price = Column(Integer)
    def __repr__(self):
        return f'{self.id} -> {self.title} : {self.price}'

# записываем таблицу в бд
Base.metadata.create_all(bind=engine)

# создаем класс для сессий (один обьект от данного класса - одна сессия)
SessionLocal = sessionmaker(bind= engine)
# создаем связь
ssesion = SessionLocal()

# создаем продукт, обьект (запись в таблицу)
product1 = Product(title='Nike', price=300)

# добавляем запрос в сессию
ssesion.add(product1)

# отправляем набор запросов в бд 
ssesion.commit()

# получаем все записи из таблицы product
products = ssesion.query(Product).all()
# print(products)

products1 = ssesion.query(Product).filter(Product.id > 2).all()
# print(products1)

# получили продукт по id 2 (старая версия)
products2 = ssesion.query(Product).get(2)

# новая версия
products2 = ssesion.get(Product, 2)
print(products2)

# изменение товара
products2.price = 1000
products2.commit()

# удаление записи
ssesion.delete(products2)
ssesion.commit()


# вопросы:
# что такое host? 
