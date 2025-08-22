from main.dao.mysql_dao import MysqlDao
from main.dao.sql import example_sql


class Config:
    mysql = {
        # 数据库名称
        "database": "t_example",
        # 示例表格
        "t_example": "t_example",
        # 数据库地址，必填
        "host": "127.0.0.1",
        # 用户名，必填
        "user": "root",
        # 密码，必填
        "password": "",
        # 运行端口，必填
        "port": 3306
    }
    dao: MysqlDao

    @staticmethod
    def init():
        Config.dao = MysqlDao(Config.mysql)
        Config.dao.create_table(example_sql.create, Config.mysql.get("t_example"))

    @staticmethod
    def close():
        Config.dao.close()
