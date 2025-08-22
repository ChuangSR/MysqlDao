import pymysql

class MysqlDao:
    check = {
        "sql": f"""
                select 
                    TABLE_NAME 
                from 
                    INFORMATION_SCHEMA.TABLES 
                where 
                    TABLE_SCHEMA="%(database)s" and TABLE_NAME="%(table_name)s"
                """,
        "arg_size": 2,
        "args": {
            "database": "",
            "table_name": "",
        }
    }

    def __init__(self, config_mysql):
        # 创建数据库链接
        self.connect = pymysql.connect(host=config_mysql.get("host")
                                       , user=config_mysql.get("user")
                                       , passwd=config_mysql.get("password")
                                       , port=config_mysql.get("port")
                                       , charset='utf8mb4')
        self.cursor = self.connect.cursor()

        self.database = config_mysql.get("database")

        # 爬虫总数据库的处理
        self._create_database(self.database)
        self._change_database(self.database)

    def create_table(self, create, table_name):
        args = create.get("args")
        args["table_name"] = table_name

        check = self.check
        args = check.get("args")
        args["database"] = self.database
        args["table_name"] = table_name
        self.execute(create, check=check, expect=False)

    def _arg_check(self, sql_code: dict):
        arg_size = sql_code.get("arg_size", -1)
        if arg_size < 0:
            print("sql中设置的arg_size参数异常，必须存在并且大于等于0")
            return False
        args = sql_code.get("args", {})
        if arg_size != len(args):
            print(f"语句：{sql_code.get('sql', '')}\n参数：{args}\n参数个数异常,预期的个数为：{arg_size}！")
            return False
        for i in args.keys():
            if args[i] == "":
                print(f"异常，参数{i}的值为默认值")
                return False
        return True

    def _sql_code_clear(self, sql_code: dict):
        args = sql_code.get("args", {})
        for i in args.keys():
            args[i] = ""

    def select(self, sql_code: dict):
        result = None
        if self._arg_check(sql_code):
            self.cursor.execute(self._replace(sql_code))
            result = self.cursor.fetchall()
        self._sql_code_clear(sql_code)
        return result

    # 用于执行insert，update，delete语句
    # 需要一个效验语句（用于效验是否存在）
    # 此处的expect可以理解为对于效验的期望
    # 一般在insert时期望为False
    # update和delete的期望为True
    def execute(self, sql_code: dict, check: dict = None, expect: bool = True):
        result = 0
        status = not check or bool(self.select(check)) == expect
        if status:
            temp = self._replace(sql_code)
            try:
                result = self.cursor.execute(temp)
                self.connect.commit()
            except Exception as e:
                print(e)
                print(temp)
        self._sql_code_clear(sql_code)
        return result

    def _create_database(self, database):
        self.cursor.execute("CREATE DATABASE IF NOT EXISTS %s" % database)

    def _change_database(self, database):
        self.cursor.execute("use %s" % database)

    def _replace(self, sql_code):
        args = sql_code.get("args", {})
        sql = sql_code.get("sql")
        for i in args.keys():
            sql = sql.replace(f"%({i})s", str(args[i]))
        return sql

    def close(self):
        self.cursor.close()
        self.connect.close()
