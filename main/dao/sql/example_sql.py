create = {
    "sql": """
        CREATE TABLE `%(table_name)s`  (
          `id` int NOT NULL AUTO_INCREMENT,
          `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
          `age` tinyint NULL DEFAULT 0,
          PRIMARY KEY (`id`) USING BTREE
        ) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;
    """,
    "arg_size": 1,
    "args": {
        "table_name": "",
    }
}

# 插入记录
insert_example = {
    "sql": f"""
        INSERT INTO `%(table_name)s` (
            name,
            age
        ) VALUES (
            '%(name)s',
            %(age)s
        )
    """,
    "arg_size": 3,
    "args": {
        "table_name": "",
        "name": "",
        "age": "",
    }
}

# 根据名称查询记录
select_by_name = {
    "sql": f"""
        SELECT 
            id,
            name,
            age
        FROM 
            `%(table_name)s`
        WHERE 
            name = '%(name)s'
    """,
    "arg_size": 2,
    "args": {
        "table_name": "",
        "name": "",
    }
}

# 根据年龄查询记录
select_by_age = {
    "sql": f"""
        SELECT 
            id,
            name,
            age
        FROM 
            `%(table_name)s`
        WHERE 
            age = %(age)s
    """,
    "arg_size": 2,
    "args": {
        "table_name": "",
        "age": "",
    }
}

# 根据年龄范围查询记录
select_by_age_range = {
    "sql": f"""
        SELECT 
            id,
            name,
            age
        FROM 
            `%(table_name)s`
        WHERE 
            age >= %(min_age)s AND age <= %(max_age)s
    """,
    "arg_size": 3,
    "args": {
        "table_name": "",
        "min_age": "",
        "max_age": "",
    }
}

# 查询前100条记录
select_limit_100 = {
    "sql": f"""
        SELECT 
            id,
            name,
            age
        FROM 
            `%(table_name)s`
        LIMIT 
            0,100
    """,
    "arg_size": 1,
    "args": {
        "table_name": "",
    }
}

# 根据年龄查询前100条记录
select_limit_100_by_age = {
    "sql": f"""
        SELECT 
            id,
            name,
            age
        FROM 
            `%(table_name)s`
        WHERE 
            age = %(age)s
        LIMIT 
            0,100
    """,
    "arg_size": 2,
    "args": {
        "table_name": "",
        "age": "",
    }
}

# 查询所有记录
select_all = {
    "sql": f"""
        SELECT 
            id,
            name,
            age
        FROM 
            `%(table_name)s`
    """,
    "arg_size": 1,
    "args": {
        "table_name": "",
    }
}

# 根据ID更新记录
update_by_id = {
    "sql": f"""
        UPDATE 
            `%(table_name)s`
        SET
            name = '%(name)s',
            age = %(age)s
        WHERE
            id = %(id)s
    """,
    "arg_size": 4,
    "args": {
        "table_name": "",
        "name": "",
        "age": "",
        "id": "",
    }
}

# 根据ID更新名称
update_name_by_id = {
    "sql": f"""
        UPDATE 
            `%(table_name)s`
        SET
            name = '%(name)s'
        WHERE
            id = %(id)s
    """,
    "arg_size": 3,
    "args": {
        "table_name": "",
        "name": "",
        "id": "",
    }
}

# 根据ID更新年龄
update_age_by_id = {
    "sql": f"""
        UPDATE 
            `%(table_name)s`
        SET
            age = %(age)s
        WHERE
            id = %(id)s
    """,
    "arg_size": 3,
    "args": {
        "table_name": "",
        "age": "",
        "id": "",
    }
}

# 使用指定DAO更新记录
update_by_id_with_dao = {
    "sql": f"""
        UPDATE 
            `%(table_name)s`
        SET
            name = '%(name)s',
            age = %(age)s
        WHERE
            id = %(id)s
    """,
    "arg_size": 4,
    "args": {
        "table_name": "",
        "name": "",
        "age": "",
        "id": "",
    }
}

# 根据ID删除记录
delete_by_id = {
    "sql": f"""
        DELETE FROM 
            `%(table_name)s`
        WHERE 
            id = %(id)s
    """,
    "arg_size": 2,
    "args": {
        "table_name": "",
        "id": "",
    }
}

# 根据名称删除记录
delete_by_name = {
    "sql": f"""
        DELETE FROM 
            `%(table_name)s`
        WHERE 
            name = '%(name)s'
    """,
    "arg_size": 2,
    "args": {
        "table_name": "",
        "name": "",
    }
}

# 根据年龄删除记录
delete_by_age = {
    "sql": f"""
        DELETE FROM 
            `%(table_name)s`
        WHERE 
            age = %(age)s
    """,
    "arg_size": 2,
    "args": {
        "table_name": "",
        "age": "",
    }
}

# 统计总记录数
count_all = {
    "sql": f"""
        SELECT 
            COUNT(*) as total
        FROM 
            `%(table_name)s`
    """,
    "arg_size": 1,
    "args": {
        "table_name": "",
    }
}

# 按年龄分组统计
count_by_age = {
    "sql": f"""
        SELECT 
            age,
            COUNT(*) as count
        FROM 
            `%(table_name)s`
        GROUP BY 
            age
    """,
    "arg_size": 1,
    "args": {
        "table_name": "",
    }
}

# 查询平均年龄
avg_age = {
    "sql": f"""
        SELECT 
            AVG(age) as avg_age
        FROM 
            `%(table_name)s`
    """,
    "arg_size": 1,
    "args": {
        "table_name": "",
    }
}

# 按年龄排序查询
select_order_by_age = {
    "sql": f"""
        SELECT 
            id,
            name,
            age
        FROM 
            `%(table_name)s`
        ORDER BY 
            age ASC
    """,
    "arg_size": 1,
    "args": {
        "table_name": "",
    }
}

# 按名称排序查询
select_order_by_name = {
    "sql": f"""
        SELECT 
            id,
            name,
            age
        FROM 
            `%(table_name)s`
        ORDER BY 
            name ASC
    """,
    "arg_size": 1,
    "args": {
        "table_name": "",
    }
}