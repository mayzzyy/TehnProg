from sqlalchemy import Column, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()


#Category
class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    products = relationship(
        "Product",
        back_populates="category",
        cascade="all, delete-orphan",
    )


#Product
class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    category = relationship("Category", back_populates="products")


#Бд в памяти
dbEngine = create_engine("sqlite:///:memory:")
Base.metadata.create_all(dbEngine)

Session = sessionmaker(bind=dbEngine)
db = Session()

#Создание категорий
antiques = Category(name="Антиквариат")
jewelry = Category(name="Ювелирка")

firstLot = Product(name="Часы бентена", price=22022, category=antiques)
secondLot = Product(name="Будильник с песнями егора крида", price=67676, category=antiques)
thirdLot = Product(name="Подвеска с камянми", price=31999, category=jewelry)

db.add_all([antiques, jewelry, firstLot, secondLot, thirdLot])
db.commit()

#смотрим по категориям
selectedCategory = db.query(Category).filter_by(name="Антиквариат").first()
print(f"Лоты в категории '{selectedCategory.name}':")
for lot in selectedCategory.products:
    print(f" - {lot.name} (цена: {lot.price})")

#обновляем по категориям
secondLot.category = jewelry
db.commit()
print(f"\nУ лота '{secondLot.name}' обновлена категория на '{secondLot.category.name}'")

#удаляем категории
db.delete(antiques)
db.commit()
print("\nКатегория 'Антиквариат' и все её лоты удалены.")

print("Оставшиеся лоты в базе:")
for lot in db.query(Product).all():
    print(f" - {lot.name} (категория: {lot.category.name}, цена: {lot.price})")

db.close()
