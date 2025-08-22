from main.conf import Config
from main.dao.execute.example_exec import ExampleExecutor


def main():
    Config.init()
    results = ExampleExecutor.select_all_exec()
    for result in results:
        print(result)
    Config.close()