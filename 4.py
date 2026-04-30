from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship

from data.db_session import SqlAlchemyBase, global_init, create_session


# Определяем модели
class Types(SqlAlchemyBase):
    __tablename__ = 'Types'
    id = Column(Integer, primary_key=True)
    type = Column(String(50))

    objects = relationship("Objects", back_populates="type")


class Config(SqlAlchemyBase):
    __tablename__ = 'Config'
    id = Column(Integer, primary_key=True)
    configuration = Column(String(50))

    objects = relationship("Objects", back_populates="config")


class Objects(SqlAlchemyBase):
    __tablename__ = 'Objects'
    id = Column(Integer, primary_key=True)
    object = Column(String(50))
    type_id = Column(Integer, ForeignKey('Types.id'))
    measure = Column(Integer)
    config_id = Column(Integer, ForeignKey('Config.id'))

    type = relationship("Types", back_populates="objects")
    config = relationship("Config", back_populates="objects")


def main():
    # Чтение входных данных
    db_filename = input().strip()
    car_class = input().strip()
    configuration = input().strip()

    # Подключение к базе данных
    global_init(db_filename)
    session = create_session()

    # Выполнение запроса
    results = session.query(Objects.object).distinct().all()

    result = session.query(Objects.object) \
        .distinct() \
        .join(Types, Objects.type_id == Types.id) \
        .join(Config, Objects.config_id == Config.id) \
        .filter(Types.type == car_class) \
        .filter(Config.configuration == configuration) \
        .order_by(Objects.measure.desc(), Objects.object) \
        .all()


    # Вывод результатов
    for row in results:
        print(row[0])

    session.close()


if __name__ == "__main__":
    main()