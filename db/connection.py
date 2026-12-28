# db/connection.py
from dbutils.pooled_db import PooledDB
import pymysql
from db.config import DBConfig

_pool = None


def _get_pool() -> PooledDB:
    """
    懒初始化连接池：避免应用启动时强制连库导致启动失败。
    """
    global _pool
    if _pool is None:
        _pool = PooledDB(
            creator=pymysql,
            maxconnections=10,          # 最大连接数
            mincached=0,                # 启动时不预创建连接，避免未连上 DB 就崩溃
            maxcached=5,                # 最大缓存连接数
            maxshared=0,                # 共享连接数（PyMySQL 不支持，设为0）
            blocking=True,              # 连接数满时是否等待
            host=DBConfig.HOST,
            port=DBConfig.PORT,
            user=DBConfig.USER,
            password=DBConfig.PASSWORD,
            database=DBConfig.DATABASE,
            charset=DBConfig.CHARSET,
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True,
        )
    return _pool

def get_db_connection():
    """从连接池获取连接"""
    return _get_pool().connection()