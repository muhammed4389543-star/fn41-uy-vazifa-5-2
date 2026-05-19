from sqlalchemy import Float, create_engine, String, Integer, delete, select, func, or_, and_, update
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
import json


class Base(DeclarativeBase):
    pass


engine = create_engine("sqlite:///cinema.db", echo=True)

class Cinemas(Base):
    __tablename__ = "cinemas"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(unique=True)
    genre: Mapped[str] = mapped_column(default="harror")
    release_year: Mapped[int] = mapped_column(Integer)
    duration: Mapped[int] = mapped_column(Integer)
    rating: Mapped[float] = mapped_column(Float)
    director: Mapped[str] = mapped_column(String)


Base.metadata.create_all(bind=engine)



# def load_initial_data():
#     with open("cinemas.json", "r") as f:
#         cinemas = json.load(f)

#     with Session(engine) as session:
#         cinemas_object = [
#             Cinemas(
#                 title=i['title'],
#                 genre=i['genre'],
#                 release_year=i['release_year'],
#                 duration=i['duration_min'],
#                 rating=i['rating'],
#                 director=i['director'],
#             ) for i in cinemas
#         ]
#         session.execute(delete(Cinemas))

#         session.add_all(cinemas_object)
#         session.commit()

# load_initial_data()



# 1. Barcha kinolarni chiqarib bering.
with Session(engine) as session:
    stmt = select(Cinemas)
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title)


# 2 Faqat genre = "Sci-Fi" bo‘lgan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.genre == 'Sci-Fi')
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.genre)


# 3. release_year > 2015 bo‘lgan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.release_year > 2015)
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.release_year)


# 4. rating >= 8.5 bo‘lgan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.rating >= 8.5)
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.rating)


# 5. duration > 150 bo‘lgan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.duration > 150)
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.duration)


# 6. Faqat director = "Christopher Nolan" bo‘lgan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.director == 'Christopher Nolan')
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.director)


# 7. genre = "Action" VA rating > 7.5 bo‘lgan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(and_(Cinemas.genre == 'Action', Cinemas.rating > 7.5))
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.genre, i.rating)


# 8. director = "James Cameron" YOKI director = "Christopher Nolan" bo‘lgan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(or_(Cinemas.director == 'James Cameron', Cinemas.director == 'Christopher Nolan'))
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.director)


# 9. genre IN ("Thriller", "Drama") bo‘lgan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.genre.in_(['Thriller', 'Drama']))
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.genre)


# 10. Nomida "man" so‘zi qatnashgan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.title.ilike('%man%'))
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title)


# 11. Nomi "r" harfi bilan tugaydigan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.title.endswith('r'))
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title)


# 12. Nomi "The" bilan boshlanadigan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.title.startswith('The'))
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title)


# 13. release_year BETWEEN 2010 AND 2020 bo‘lgan kinolarni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.release_year.between(2010, 2020))
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.release_year)


# 14. Kinolarni rating bo‘yicha kamayish tartibida chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).order_by(Cinemas.rating.desc())
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.rating)


# 15. Kinolarni release_year bo‘yicha o‘sish tartibida chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).order_by(Cinemas.release_year.asc())
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.release_year)


# 16. Eng uzun davomiylikka ega 3 ta kinoni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).order_by(Cinemas.duration.desc()).limit(3)
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.duration)


# 17. Dastlabki 4 ta kinoni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas).limit(4)
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title)


# 18. 2 ta kinoni tashlab, keyingi 5 tasini chiqaring (offset + limit).
with Session(engine) as session:
    stmt = select(Cinemas).offset(2).limit(5)
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title)


# 19. Jadvaldagi jami kinolar sonini aniqlang.
with Session(engine) as session:
    stmt = select(func.count(Cinemas.id))
    total = session.execute(stmt).scalar()
    print(total)


# 20. Eng yuqori ratingga ega kino ratingini aniqlang.
with Session(engine) as session:
    stmt = select(func.max(Cinemas.rating))
    max_rating = session.execute(stmt).scalar()
    print(max_rating)


# 21. Eng eski kino yilini aniqlang.
with Session(engine) as session:
    stmt = select(func.min(Cinemas.release_year))
    oldest_year = session.execute(stmt).scalar()
    print(oldest_year)


# 22. Kinolarning o‘rtacha rating qiymatini aniqlang.
with Session(engine) as session:
    stmt = select(func.avg(Cinemas.rating))
    avg_rating = session.execute(stmt).scalar()
    print(avg_rating)


# 23. Barcha kinolar davomiyligining (duration) jami yig‘indisini aniqlang.
with Session(engine) as session:
    stmt = select(func.sum(Cinemas.duration))
    total_duration = session.execute(stmt).scalar()
    print(total_duration)


# 24. genre bo‘yicha guruhlab, har bir janrda nechta kino borligini chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas.genre, func.count(Cinemas.id)).group_by(Cinemas.genre)
    result = session.execute(stmt).all()
    for genre, count in result:
        print(genre, count)


# 25. director bo‘yicha guruhlab, o‘rtacha ratingni chiqaring.
with Session(engine) as session:
    stmt = select(Cinemas.director, func.avg(Cinemas.rating)).group_by(Cinemas.director)
    result = session.execute(stmt).all()
    for director, avg_rating in result:
        print(director, avg_rating)


# 26. rating < 8.0 bo‘lgan kinolarni toping.
with Session(engine) as session:
    stmt = select(Cinemas).where(Cinemas.rating < 8.0)
    movies = session.execute(stmt).scalars().all()
    for i in movies:
        print(i.title, i.rating)


# 27. title = "Dune" bo‘lgan kinoning rating qiymatini 8.3 ga o‘zgartiring.
with Session(engine) as session:
    stmt = update(Cinemas).where(Cinemas.title == "Dune")
    res = session.execute(stmt).scalar_one_or_none()
    res.rating = 8.3
    session.commit()


# 28. director = "Christopher Nolan" bo‘lgan barcha kinolarning rating qiymatini 0.1 ga oshiring.
with Session(engine) as session:
    stmt = update(Cinemas).where(Cinemas.director == "Christopher Nolan")
    res = session.execute(stmt).scalar_one_or_none()
    res.rating += 0.1
    session.commit()


# 29. release_year < 2005 bo‘lgan barcha kinolarni o‘chirib tashlang.
with Session(engine) as session:
    stmt = delete(Cinemas).where(Cinemas.release_year < 2005)
    session.execute(stmt)
    session.commit()


# 30. genre = "Sci-Fi" bo‘lgan kinolarning davomiyligini 10 daqiqaga oshiring.
with Session(engine) as session:
    stmt = update(Cinemas).where(Cinemas.genre == "Sci-Fi")
    res = session.execute(stmt).scalar_one_or_none()
    res.duration += 10
    session.commit()