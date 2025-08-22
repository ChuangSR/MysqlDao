from main.conf import Config
from main.dao.sql import example_sql

# 示例数据项类（可以根据需要定义）
class ExampleItem:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
    
    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age
        }

class ExampleExecutor:
    @staticmethod
    def insert_example_exec(item: ExampleItem):
        """
        插入示例记录
        """
        insert = example_sql.insert_example
        args = insert.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["name"] = item.name
        args["age"] = item.age

        # 检查是否已存在相同名称的记录
        check = example_sql.select_by_name
        check_args = check.get("args")
        check_args["table_name"] = Config.mysql.get("t_example")
        check_args["name"] = item.name
        return Config.dao.execute(insert, check=check, expect=False)

    @staticmethod
    def select_by_name_exec(name: str):
        """
        根据名称查询记录
        """
        select = example_sql.select_by_name
        args = select.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["name"] = name
        return Config.dao.select(select)

    @staticmethod
    def select_by_age_exec(age: int):
        """
        根据年龄查询记录
        """
        select = example_sql.select_by_age
        args = select.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["age"] = age
        return Config.dao.select(select)

    @staticmethod
    def select_by_age_range_exec(min_age: int, max_age: int):
        """
        根据年龄范围查询记录
        """
        select = example_sql.select_by_age_range
        args = select.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["min_age"] = min_age
        args["max_age"] = max_age
        return Config.dao.select(select)

    @staticmethod
    def select_limit_100_exec():
        """
        查询前100条记录
        """
        select = example_sql.select_limit_100
        args = select.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        return Config.dao.select(select)

    @staticmethod
    def select_limit_100_by_age_exec(age: int):
        """
        根据年龄查询前100条记录
        """
        select = example_sql.select_limit_100_by_age
        args = select.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["age"] = age
        return Config.dao.select(select)

    @staticmethod
    def select_all_exec():
        """
        查询所有记录
        """
        select = example_sql.select_all
        args = select.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        return Config.dao.select(select)

    @staticmethod
    def update_by_id_exec(id: int, name: str, age: int):
        """
        根据ID更新记录
        """
        update = example_sql.update_by_id
        args = update.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["id"] = id
        args["name"] = name
        args["age"] = age
        return Config.dao.execute(update)

    @staticmethod
    def update_name_by_id_exec(id: int, name: str):
        """
        根据ID更新名称
        """
        update = example_sql.update_name_by_id
        args = update.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["id"] = id
        args["name"] = name
        return Config.dao.execute(update)

    @staticmethod
    def update_age_by_id_exec(id: int, age: int):
        """
        根据ID更新年龄
        """
        update = example_sql.update_age_by_id
        args = update.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["id"] = id
        args["age"] = age
        return Config.dao.execute(update)

    @staticmethod
    def update_by_id_with_dao_exec(dao, id: int, name: str, age: int):
        """
        使用指定DAO更新记录
        """
        update = example_sql.update_by_id_with_dao
        args = update.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["id"] = id
        args["name"] = name
        args["age"] = age
        return dao.execute(update)

    @staticmethod
    def delete_by_id_exec(id: int):
        """
        根据ID删除记录
        """
        delete = example_sql.delete_by_id
        args = delete.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["id"] = id
        return Config.dao.execute(delete)

    @staticmethod
    def delete_by_name_exec(name: str):
        """
        根据名称删除记录
        """
        delete = example_sql.delete_by_name
        args = delete.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["name"] = name
        return Config.dao.execute(delete)

    @staticmethod
    def delete_by_age_exec(age: int):
        """
        根据年龄删除记录
        """
        delete = example_sql.delete_by_age
        args = delete.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        args["age"] = age
        return Config.dao.execute(delete)

    @staticmethod
    def count_all_exec():
        """
        统计总记录数
        """
        count = example_sql.count_all
        args = count.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        return Config.dao.select(count)

    @staticmethod
    def count_by_age_exec():
        """
        按年龄分组统计
        """
        count = example_sql.count_by_age
        args = count.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        return Config.dao.select(count)

    @staticmethod
    def avg_age_exec():
        """
        查询平均年龄
        """
        avg = example_sql.avg_age
        args = avg.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        return Config.dao.select(avg)

    @staticmethod
    def select_order_by_age_exec():
        """
        按年龄排序查询
        """
        select = example_sql.select_order_by_age
        args = select.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        return Config.dao.select(select)

    @staticmethod
    def select_order_by_name_exec():
        """
        按名称排序查询
        """
        select = example_sql.select_order_by_name
        args = select.get("args")
        args["table_name"] = Config.mysql.get("t_example")
        return Config.dao.select(select) 