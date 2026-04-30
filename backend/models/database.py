"""Database models and connection setup using SQLAlchemy."""
import os
from sqlalchemy import create_engine, Column, Integer, String, Float, Date, Text, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()


class Movie(Base):
    __tablename__ = "movies"
    movie_id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    genre = Column(String, nullable=False)
    release_date = Column(String, nullable=False)
    budget = Column(Float)
    revenue = Column(Float)
    rating = Column(Float)
    status = Column(String)


class Viewer(Base):
    __tablename__ = "viewers"
    viewer_id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer)
    gender = Column(String)
    city = Column(String)
    subscription_tier = Column(String)
    signup_date = Column(String)


class WatchActivity(Base):
    __tablename__ = "watch_activity"
    activity_id = Column(Integer, primary_key=True)
    viewer_id = Column(Integer)
    movie_id = Column(Integer)
    watch_date = Column(String)
    watch_duration_min = Column(Integer)
    completed = Column(Integer)
    device = Column(String)


class Review(Base):
    __tablename__ = "reviews"
    review_id = Column(Integer, primary_key=True)
    viewer_id = Column(Integer)
    movie_id = Column(Integer)
    rating = Column(Integer)
    review_text = Column(Text)
    review_date = Column(String)


class MarketingSpend(Base):
    __tablename__ = "marketing_spend"
    campaign_id = Column(Integer, primary_key=True)
    movie_id = Column(Integer)
    channel = Column(String)
    spend = Column(Float)
    impressions = Column(Integer)
    clicks = Column(Integer)
    conversions = Column(Integer)
    month = Column(String)


class RegionalPerformance(Base):
    __tablename__ = "regional_performance"
    region_id = Column(Integer, primary_key=True)
    city = Column(String)
    movie_id = Column(Integer)
    views = Column(Integer)
    revenue = Column(Float)
    month = Column(String)


def get_engine(db_url: str = "sqlite:///./data/entertainment.db"):
    """Create SQLAlchemy engine."""
    return create_engine(db_url, echo=False)


def get_session(engine):
    """Create a new session."""
    Session = sessionmaker(bind=engine)
    return Session()


def init_db(engine):
    """Create all tables."""
    Base.metadata.create_all(engine)
